import os
import json


class TACGenerator:
    """
    Gerador de TAC (Three-Address Code) 

    A AST esperada está no formato:

        {
            "kind": "PROGRAM" | "BLOCK" | "NUM" | "BINOP" | "RELOP" |
                    "MEMLOAD" | "MEMSTORE" | "RES" | "RESCMD" |
                    "IF" | "WHILE" | ...,
            "type": "int" | "real" | "bool" | "unit",
            "value": <literal ou operador, opcional>,
            "children": [ ... ]
        }

        t0 = 2
        t1 = 3
        t2 = t0 + t1
        OUTPUT t2
        MEMSTORE t3
        IF t4 GOTO L0
        GOTO L1
        LABEL L0:
        ...
    """

    def __init__(self):
        # Contador de temporários (t0, t1, t2, ...)
        self.temp_counter = 0
        # Contador de rótulos (L0, L1, L2, ...)
        self.label_counter = 0
        # Lista de instruções TAC geradas
        self.instructions = []

    # Utilitários

    def new_temp(self) -> str:
        """Cria e retorna o nome de um novo temporário."""
        name = f"t{self.temp_counter}"
        self.temp_counter += 1
        return name

    def new_label(self) -> str:
        """Cria e retorna o nome de um novo rótulo."""
        name = f"L{self.label_counter}"
        self.label_counter += 1
        return name


    # Geração recursiva de TAC a partir da AST

    def generate_from_ast(self, ast_node):
        """
        Gera TAC recursivamente a partir de um nó da AST atribuída.

        Retorna o temporário que contém o valor computado (quando houver),
        ou None para nós que representam apenas comandos (IF, WHILE, RES, etc).
        """
        if ast_node is None:
            return None

        # Bloco como lista de nós
        if isinstance(ast_node, list):
            last_temp = None
            for child in ast_node:
                last_temp = self.generate_from_ast(child)
            return last_temp

        # Nó inválido / não dicionário
        if not isinstance(ast_node, dict):
            return None

        kind = ast_node.get("kind")
        node_type = ast_node.get("type")  # tipo semântico (int, real, bool, unit)
        children = ast_node.get("children", [])

        # PROGRAM / BLOCK → apenas sequenciar os filhos

        if kind in ("PROGRAM", "BLOCK"):
            last_temp = None
            for child in children:
                last_temp = self.generate_from_ast(child)
            return last_temp


        # Literais numéricos / booleanos

        if kind == "NUM":
            temp = self.new_temp()
            self.instructions.append(f"{temp} = {ast_node.get('value')}")
            return temp


        # Operações relacionais (>, <, ==, etc.)

        if kind == "RELOP":
            # Espera exatamente dois filhos: esquerda e direita
            left = self.generate_from_ast(children[0])
            right = self.generate_from_ast(children[1])
            op = ast_node.get("value")  # por exemplo ">", "<", "=="
            temp = self.new_temp()
            self.instructions.append(f"{temp} = {left} {op} {right}")
            return temp


        # Operações binárias aritméticas (+, -, *, |, /, %, ^)

        if kind == "BINOP":
            left = self.generate_from_ast(children[0])
            right = self.generate_from_ast(children[1])
            op = ast_node.get("value")  # "+", "-", "*", "|", "/", "%", "^"
            temp = self.new_temp()
            self.instructions.append(f"{temp} = {left} {op} {right}")
            return temp


        # MEMLOAD → carrega da memória atual

        if kind == "MEMLOAD":
            temp = self.new_temp()
            # Formato compatível com assembly_generator (dest = MEMLOAD)
            self.instructions.append(f"{temp} = MEMLOAD")
            return temp


        # MEMSTORE → expr -> MEM

        if kind == "MEMSTORE":
            # Em nossa AST, o primeiro filho é a expressão cujo valor será
            # armazena na memória.
            expr_node = children[0] if children else None
            value_temp = self.generate_from_ast(expr_node)
            # Formato compatível com assembly_generator:
            #   MEMSTORE tX
            self.instructions.append(f"MEMSTORE {value_temp}")
            return None

 
        # RES / RESCMD → comando de saída

        if kind in ("RES", "RESCMD"):
            # Em geral há um filho que representa a expressão a ser impressa
            if children:
                value_temp = self.generate_from_ast(children[0])
                # OUTPUT temp (interpretado pelo assembly_generator como saída)
                self.instructions.append(f"OUTPUT {value_temp}")
            return None


        # IF cond THEN bloco1 ELSE bloco2
        # children[0] = condição
        # children[1] = bloco then
        # children[2] = bloco else (opcional)

        if kind == "IF":
            cond_node = children[0] if len(children) > 0 else None
            then_block_node = children[1] if len(children) > 1 else {"children": []}
            else_block_node = children[2] if len(children) > 2 else {"children": []}

            cond_temp = self.generate_from_ast(cond_node)
            label_true = self.new_label()
            label_false = self.new_label()
            label_end = self.new_label()

            # Se cond for verdadeira → vai para label_true
            self.instructions.append(f"IF {cond_temp} GOTO {label_true}")
            # Senão → pula para label_false
            self.instructions.append(f"GOTO {label_false}")

            # Bloco THEN
            self.instructions.append(f"LABEL {label_true}:")
            for stmt in then_block_node.get("children", []):
                self.generate_from_ast(stmt)
            self.instructions.append(f"GOTO {label_end}")

            # Bloco ELSE
            self.instructions.append(f"LABEL {label_false}:")
            for stmt in else_block_node.get("children", []):
                self.generate_from_ast(stmt)
            self.instructions.append(f"GOTO {label_end}")

            # Fim do IF
            self.instructions.append(f"LABEL {label_end}:")
            return None


        # WHILE cond DO body
        # children[0] = condição
        # children[1] = bloco do corpo

        if kind == "WHILE":
            cond_node = children[0] if len(children) > 0 else None
            body_block_node = children[1] if len(children) > 1 else {"children": []}

            label_start = self.new_label()
            label_body = self.new_label()
            label_end = self.new_label()

            # Início do laço
            self.instructions.append(f"LABEL {label_start}:")
            cond_temp = self.generate_from_ast(cond_node)
            self.instructions.append(f"IF {cond_temp} GOTO {label_body}")
            self.instructions.append(f"GOTO {label_end}")

            # Corpo do laço
            self.instructions.append(f"LABEL {label_body}:")
            for stmt in body_block_node.get("children", []):
                self.generate_from_ast(stmt)
            # Volta para reavaliar a condição
            self.instructions.append(f"GOTO {label_start}")

            # Fim do laço
            self.instructions.append(f"LABEL {label_end}:")
            return None


        # Caso não reconhecido → apenas desce para os filhos
        # (garante que nada da AST fique totalmente ignorado)

        last_temp = None
        for child in children:
            last_temp = self.generate_from_ast(child)
        return last_temp


    # Salvamento em arquivo

    def save_tac(self, output_path: str = "out/tac_original.txt"):
        """
        Salva as instruções TAC em um arquivo texto.
        """
        if not self.instructions:
            # Garante que pelo menos haja algo para debug
            self.instructions.append("; [AVISO] Nenhuma instrução TAC gerada.")

        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            for instr in self.instructions:
                f.write(instr + "\n")



# Execução direta (opcional) para testar a Fase 4 isoladamente:
#   python -m src.tac_generator

if __name__ == "__main__":
    ast_path = "out/ast_atribuida.json"
    if os.path.exists(ast_path):
        with open(ast_path, "r", encoding="utf-8") as f:
            ast = json.load(f)
        gen = TACGenerator()
        if isinstance(ast, list):
            for node in ast:
                gen.generate_from_ast(node)
        else:
            gen.generate_from_ast(ast)
        gen.save_tac()
        print("[OK] TAC original salvo em:", "out/tac_original.txt")
    else:
        print("[ERRO] Arquivo AST não encontrado:", ast_path)
