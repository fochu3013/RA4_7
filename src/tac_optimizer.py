class TACOptimizer:
    """
    Otimizador de TAC (Three-Address Code).

    Implementa otimizações locais simples:
    - Constant folding: avalia expressões com apenas constantes.
    - Propagação de constantes: substitui tN por valores constantes em usos.
    - Remoção de código morto: elimina atribuições a temporários nunca usados.
    """
    def __init__(self):
        self.optimized = []

    def _is_number(self, s: str) -> bool:
        try:
            float(s)
            return True
        except ValueError:
            return False

    def _eval_const_expr(self, a: str, op: str, b: str):
        """Avalia expressão binária simples com constantes numéricas."""
        if not (self._is_number(a) and self._is_number(b)):
            return None
        a_val = float(a)
        b_val = float(b)
        if op == '+':
            res = a_val + b_val
        elif op == '-':
            res = a_val - b_val
        elif op == '*':
            res = a_val * b_val
        elif op == '/':
            # divisão por zero não é tratada como constante
            if b_val == 0:
                return None
            res = a_val / b_val
        elif op == '%':
            if b_val == 0:
                return None
            res = a_val % b_val
        else:
            return None

        # Se for inteiro exato, imprime como int; senão como float
        if res.is_integer():
            return str(int(res))
        return str(res)

    def optimize(self, tac_lines):
        # Remove linhas em branco
        lines = [ln.strip() for ln in tac_lines if ln.strip()]

        # Constant folding + coleta de constantes simples

        consts = {}   # mapeia tN -> valor constante (string)
        folded_lines = []
        for line in lines:
            if '=' in line:
                lhs, rhs = line.split('=', 1)
                lhs = lhs.strip()
                rhs = rhs.strip()
                rhs_tokens = rhs.split()

                new_rhs = rhs
                const_val = None

                if len(rhs_tokens) == 1 and self._is_number(rhs_tokens[0]):
                    # Atribuição direta de constante: t0 = 42
                    const_val = rhs_tokens[0]
                elif len(rhs_tokens) == 3:
                    a, op, b = rhs_tokens
                    val = self._eval_const_expr(a, op, b)
                    if val is not None:
                        const_val = val

                if const_val is not None and lhs.startswith('t') and lhs[1:].isdigit():
                    # Atualiza mapeamento e linha dobrada
                    consts[lhs] = const_val
                    new_rhs = const_val

                folded_lines.append(f"{lhs} = {new_rhs}")
            else:
                # Linhas sem '=' permanecem como estão nessa fase
                folded_lines.append(line)

        #Propagação de constantes em usos (sem substituir o lhs)

        def replace_token(tok: str) -> str:
            # Só substitui se for exatamente um temporário que conhecemos
            if tok in consts:
                return consts[tok]
            return tok

        propagated = []
        for line in folded_lines:
            tokens = line.replace(',', ' , ').split()
            if not tokens:
                continue

            if '=' in tokens:
                # Não mexe no lado esquerdo da atribuição
                eq_idx = tokens.index('=')
                lhs_tokens = tokens[:eq_idx]
                rhs_tokens = tokens[eq_idx + 1:]
                rhs_tokens = [replace_token(t) for t in rhs_tokens]
                tokens = lhs_tokens + ['='] + rhs_tokens
            else:
                # Linhas de uso (OUTPUT, IF, MEMSTORE, etc.)
                tokens = [replace_token(t) for t in tokens]

            new_line = ' '.join(tokens).replace(' ,', ',')
            propagated.append(new_line)


        # Remoção de código morto (atribuições a tN nunca usados)

        used_temps = set()
        for line in propagated:
            tokens = line.replace(',', ' ').split()
            if not tokens:
                continue
            if '=' in tokens:
                eq_idx = tokens.index('=')
                rhs_tokens = tokens[eq_idx + 1:]
            else:
                rhs_tokens = tokens
            for tok in rhs_tokens:
                if tok.startswith('t') and tok[1:].isdigit():
                    used_temps.add(tok)

        cleaned = []
        for line in propagated:
            tokens = line.replace(',', ' ').split()
            if not tokens:
                continue
            if '=' in tokens:
                # Verifica se é atribuição a tN não usado
                lhs = tokens[0]
                if lhs.startswith('t') and lhs[1:].isdigit() and lhs not in used_temps:
                    # Código morto: podemos remover
                    continue
            cleaned.append(line)

        self.optimized = cleaned

    def save(self, output_path="out/tac_otimizado.txt"):
        import os
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as f:
            for line in self.optimized:
                f.write(line + "\n")


if __name__ == "__main__":
    import os
    tac_path = "out/tac_original.txt"
    if os.path.exists(tac_path):
        with open(tac_path, "r", encoding="utf-8") as f:
            tac_lines = f.read().splitlines()
        optimizer = TACOptimizer()
        optimizer.optimize(tac_lines)
        optimizer.save()
        print(" TAC otimizado salvo em:", "out/tac_otimizado.txt")
    else:
        print(" Arquivo TAC original não encontrado:", tac_path)
