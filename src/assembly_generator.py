import re

class AssemblyGenerator:
    """
    Gerador de Assembly AVR (ATmega328p / Arduino Uno) a partir de TAC.

    Convenção de registradores:
    - R16–R21: temporários
    - R22–R23: auxiliares (divisão, etc.)
    - R24–R25: reservados
    - R26–R27 (X): ponteiro de memória
    - R28–R31: reservados / sistema
    """

    TEMP_REGS = ["R16", "R17", "R18", "R19", "R20", "R21"]
    SCRATCH1 = "R22"
    SCRATCH2 = "R23"

    def __init__(self):
        self.instructions = []
        self.var_registers = {}
        self.reg_index = 0
        self.label_counter = 0


    # Registradores temporários

    def new_register(self):
        reg = self.TEMP_REGS[self.reg_index % len(self.TEMP_REGS)]
        self.reg_index += 1
        return reg

    def get_reg_for_var(self, var):
        if var not in self.var_registers:
            self.var_registers[var] = self.new_register()
        return self.var_registers[var]


    # Literais (ponto fixo leve)

    def parse_number(self, text):
        value = float(text)
        if value < 1.0:
            scaled = int(value * 256.0 + 0.5)
            return max(0, min(255, scaled))
        else:
            return int(value + 0.5) & 0xFF

    def load_immediate(self, value):
        reg = self.new_register()
        self.emit(f"LDI {reg}, {value & 0xFF}")
        return reg

    def get_operand_reg(self, token):
        token = token.strip()
        if re.match(r"^t\d+$", token):
            return self.get_reg_for_var(token)
        else:
            val = self.parse_number(token)
            return self.load_immediate(val)


    # Emissão AVR

    def emit(self, line):
        self.instructions.append(line)

    def emit_header(self):
        self.emit("; ----------------------------------------")
        self.emit("; Assembly AVR gerado a partir de TAC")
        self.emit("; ----------------------------------------\n")
        self.emit(".global main")
        self.emit(".text\n")
        self.emit("main:\n")
        self.emit("LDI R26, 0")
        self.emit("LDI R27, 0\n")

    def emit_footer(self):
        self.instructions.append("\nend:")
        self.instructions.append("    rjmp end\n")

    # Operações básicas
    def gen_assign_const(self, dest, literal):
        reg = self.get_reg_for_var(dest)
        val = self.parse_number(literal)
        self.emit(f"LDI {reg}, {val}")

    def gen_memload(self, dest):
        reg = self.get_reg_for_var(dest)
        self.emit(f"LD {reg}, X")

    def gen_memstore_var(self, src):
        reg = self.get_reg_for_var(src)
        self.emit(f"ST X, {reg}")

    def gen_memstore_literal(self, lit):
        val = self.parse_number(lit)
        reg = self.load_immediate(val)
        self.emit(f"ST X, {reg}")

    def gen_add(self, dest, a, b):
        rd = self.get_reg_for_var(dest)
        ra = self.get_operand_reg(a)
        rb = self.get_operand_reg(b)
        self.emit(f"MOV {rd}, {ra}")
        self.emit(f"ADD {rd}, {rb}")

    def gen_sub(self, dest, a, b):
        rd = self.get_reg_for_var(dest)
        ra = self.get_operand_reg(a)
        rb = self.get_operand_reg(b)
        self.emit(f"MOV {rd}, {ra}")
        self.emit(f"SUB {rd}, {rb}")

    def gen_mul(self, dest, a, b):
        rd = self.get_reg_for_var(dest)
        ra = self.get_operand_reg(a)
        rb = self.get_operand_reg(b)
        self.emit(f"MUL {ra}, {rb}")
        self.emit(f"MOV {rd}, R0")
        self.emit("CLR R1")

    def gen_div_const(self, dest, a, divisor):
        rd = self.get_reg_for_var(dest)
        ra = self.get_operand_reg(a)

        if re.match(r"^t\d+$", divisor):
            div_reg = self.get_reg_for_var(divisor)
            self.emit(f"MOV {self.SCRATCH2}, {div_reg}")
        else:
            dv = int(float(divisor) + 0.5) & 0xFF
            self.emit(f"LDI {self.SCRATCH2}, {dv}")

        self.emit(f"MOV {self.SCRATCH1}, {ra}")
        self.emit(f"CLR {rd}")

        label = self.label_counter
        self.label_counter += 1

        loop = f"DIV_LOOP_{label}"
        end = f"DIV_END_{label}"

        self.emit(f"{loop}:")
        self.emit(f"CP {self.SCRATCH1}, {self.SCRATCH2}")
        self.emit(f"BRLO {end}")
        self.emit(f"SUB {self.SCRATCH1}, {self.SCRATCH2}")
        self.emit(f"INC {rd}")
        self.emit(f"RJMP {loop}")
        self.emit(f"{end}:")

    def gen_output(self, var):
        reg = self.get_operand_reg(var)
        self.emit(f"; OUTPUT {var}")
        self.emit(f"OUT 0x20, {reg}")


    # Parser de TAC

    def generate_from_tac(self, lines):
        self.emit_header()

        expr_regex = re.compile(
            r"^(t\d+|\d+(\.\d+)?)\s*([\+\-\*\|])\s*(t\d+|\d+(\.\d+)?)$"
        )

        for raw in lines:
            line = raw.strip()
            if not line:
                continue

            # MEMSTORE
            if line.startswith("MEMSTORE"):
                _, arg = line.split()
                if re.match(r"^t\d+$", arg):
                    self.gen_memstore_var(arg)
                else:
                    self.gen_memstore_literal(arg)
                continue

            # OUTPUT
            if line.startswith("OUTPUT"):
                _, v = line.split()
                self.gen_output(v)
                continue

            # Atribuição
            if "=" in line:
                dest, expr = line.split("=", 1)
                dest = dest.strip()
                expr = expr.strip()

                # tX = MEMLOAD
                if expr == "MEMLOAD":
                    self.gen_memload(dest)
                    continue

                # tX = literal
                if re.match(r"^[0-9]+\.[0-9]+$", expr) or re.match(r"^\d+$", expr):
                    self.gen_assign_const(dest, expr)
                    continue

                # tX = a OP b
                m = expr_regex.match(expr)
                if m:
                    left = m.group(1)
                    op = m.group(3)
                    right = m.group(4)

                    if op == "+":
                        self.gen_add(dest, left, right)
                    elif op == "-":
                        self.gen_sub(dest, left, right)
                    elif op == "*":
                        self.gen_mul(dest, left, right)
                    elif op == "|":
                        self.gen_div_const(dest, left, right)
                    continue

                self.emit(f"; [WARN] Expressão não reconhecida: {line}")
                continue

            self.emit(f"; [WARN] TAC inválido: {line}")

        self.emit_footer()

    def save(self, path="out/assembly.s"):
        with open(path, "w") as f:
         f.write("\n".join(self.instructions))


