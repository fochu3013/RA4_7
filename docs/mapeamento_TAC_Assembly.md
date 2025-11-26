# Mapeamento TAC → Assembly AVR – Fase 4

Esta fase realiza a tradução do código intermediário (TAC) para Assembly AVR
para o microcontrolador ATmega328p (Arduino Uno).

## 1. Temporários TACmas

Temporários do tipo `t0`, `t1`, `t2`, ... são mapeados para registradores de uso geral
entre `R16` e `R31`. O gerador percorre o TAC e, sempre que um temporário novo aparece,
é associado a um registrador livre.

## 2. Operações Aritméticas

Exemplos de mapeamento:

- `t2 = t0 + t1`

  ```asm
  MOV R18, R16    ; R18 ← t0
  ADD R18, R17    ; R18 ← R18 + t1
  ```

- `t2 = t0 - t1`

  ```asm
  MOV R18, R16
  SUB R18, R17
  ```

- `t2 = t0 * t1`

  ```asm
  MUL R16, R17    ; resultado em R0:R1
  MOV R18, R0     ; aqui usamos somente o byte menos significativo
  ```

Divisão e resto (`/` e `%`) são apenas comentados no gerador, pois exigem rotinas
mais elaboradas ou suporte adicional.

## 3. Controle de Fluxo

- `LABEL Lx:` em TAC vira um rótulo no Assembly:

  ```asm
  Lx:
  ```

- `GOTO Lx` vira um salto incondicional:

  ```asm
  RJMP Lx
  ```

- `IF t0 GOTO Lx` é tratado comparando `t0` com `1` (verdadeiro) e saltando se igual:

  ```asm
  CPI R16, 1
  BREQ Lx
  ```

## 4. LOAD / STORE de Memória

Este gerador usa o registrador de ponteiro `X` como base para operações
de memória:

- `t0 = MEMLOAD`

  ```asm
  LD R16, X
  ```

- `MEMSTORE t0`

  ```asm
  ST X, R16
  ```

