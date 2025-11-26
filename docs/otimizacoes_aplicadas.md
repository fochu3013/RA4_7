# Otimizações Aplicadas no TAC – Fase 4

Esta etapa implementa um otimizador simples de TAC (Three-Address Code) com as seguintes transformações:

## 1. Constant Folding (Simplificação de Expressões Constantes)

Sempre que uma instrução TAC tiver somente operandos constantes em uma expressão aritmética, calcula em tempo de compilação.

Exemplo:

- Antes:
  `t0 = 3 + 5`

- Depois:
  `t0 = 8`

## 2. Constant Propagation (Propagação de Constantes)

Quando um temporário recebe um valor constante, esse valor é propagado para usos posteriores do temporário, sempre que possível.

Exemplo:

- Antes:
  `t0 = 8`  
  `t1 = t0 + 2`

- Depois (após propagação):
  `t0 = 8`  
  `t1 = 8 + 2`

## 3. Dead Code Elimination (Remoção de Código Morto)

Instruções TAC que definem temporários que nunca são usados em nenhuma outra instrução são removidas.

## 4. Jump Simplification (Simplificação de Saltos)

Casos em que um `GOTO Lx` é imediatamente seguido por `LABEL Lx:` são simplificados, evitando saltos redundantes.

Essas otimizações deixam o TAC mais enxuto e facilitam a geração de Assembly na sequência.
