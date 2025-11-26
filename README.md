🧾 1. Identificação

Disciplina: Linguagens Formais e Compiladores
Professor: Frank Alcântara
Entrega: Fase 4 – Geração de Código
Grupo: 7
Nome do Grupo no Canvas: grupo 7
Data: 25/11/2025

Integrantes do Grupo

Nome Completo 1 – Gabriel Fischer Domakoski

🧠 2. Visão Geral do Projeto

Este trabalho apresenta a implementação completa das Fases 1, 2, 3 e 4 do compilador desenvolvido ao longo da disciplina. O compilador lê expressões em notação pós-fixa (RPN) e produz:

Tokens

Árvore Sintática (AST)

AST Atribuída (com análise semântica)

TAC (Três Endereços) — original

TAC otimizado

Assembly AVR (ATmega328P / Arduino Uno)

HEX final para upload

Com isso, o compilador percorre todo o pipeline clássico utilizado em compiladores reais.

🧩 3. Fases Implementadas

A seguir descrevemos cada fase, conforme requisitos das páginas oficiais do professor:

🔹 Fase 1 – Análise Léxica


Implementamos analisador léxico simples capaz de reconhecer:

números

operadores

comandos especiais

marcadores de memória (MEMLOAD / MEMSTORE)

Resultados documentados em docs/arvore_ultima_execucao.md.

🔹 Fase 2 – Análise Sintática (AST)


Construção da árvore sintática a partir dos tokens.

A estrutura é serializada para inspeção.

Cada execução gera documento automático explicando a AST.

🔹 Fase 3 – Análise Semântica e Atribuição de Atributos


Inclui:

verificação de tipos

gramática de atributos implementada em sem_attributes.py

validação semântica via SemAnalyzer

geração da AST atribuída, salva em:

out/ast_atribuida.json

docs/arvore_atribuida.md

Também gera, quando aplicável:

docs/erros_semanticos.md

docs/julgamento_de_tipos.md

🔹 Fase 4 – Geração de Código


A fase central deste relatório.

A implementação realiza:

✔ Geração de TAC (Three-Address Code)

Arquivo: out/tac_original.txt
Com suporte a:

operações aritméticas básicas

loads/stores de memória

OUTPUT

atribuições

✔ Otimização de TAC

Arquivo: out/tac_otimizado.txt
Aplicamos:

constant folding

propagação de constantes

dead code elimination

simplificação de saltos

remoção de MOV redundante

✔ Geração de Assembly AVR (GNU Assembly – avr-gcc)

Arquivo: out/assembly.s

Convenção de registradores adotada (conforme recomendação do professor):

R16–R21: temporários

R22–R23: auxiliares

R24–R25: valores de retorno / parâmetros

R26–R27 (X): ponteiro de dados

R30–R31 (Z): reservados / sistema

✔ Header e Footer padrão AVR

Emitidos automaticamente:

.global main
.text

main:
    LDI R26, 0
    LDI R27, 0
    ; código …

end:
    rjmp end

✔ Geração Automática do HEX Final

Arquivo: out/program.hex

O main.py chama diretamente:

avr-gcc → monta/gera ELF

avr-objcopy → converte ELF → HEX

O pipeline completo é disparado com um único comando.

🧪 4. Casos de Teste Implementados

Os três programas abaixo foram gerados, otimizados e compilados até HEX:

✔ Fatorial (tests/fatorial.txt)
✔ Fibonacci (tests/fibonacci.txt)
✔ Série de Taylor (tests/taylor.txt)

Cada execução produz um program.hex, que pode ser renomeado:

python -m src.main tests/fatorial.txt
ren out\program.hex fatorial.hex

python -m src.main tests/fibonacci.txt
ren out\program.hex fibonacci.hex

python -m src.main tests/taylor.txt
ren out\program.hex taylor.hex

📁 5. Estrutura do Repositório
RA4/
├─ src/                  # Implementação completa do compilador
│   ├─ main.py
│   ├─ sem_analyzer.py
│   ├─ sem_attributes.py
│   ├─ tac_generator.py
│   ├─ tac_optimizer.py
│   ├─ assembly_generator.py
│   └─ api_wrappers.py
│
├─ tests/                # Casos de teste fornecidos pelo grupo
│   ├─ fatorial.txt
│   ├─ fibonacci.txt
│   └─ taylor.txt
│
├─ out/                  # Resultados automáticos de cada execução
│   ├─ tac_original.txt
│   ├─ tac_otimizado.txt
│   ├─ assembly.s
│   ├─ program.elf
│   └─ program.hex
│
└─ docs/                 # Documentação de cada execução
    ├─ arvore_ultima_execucao.md
    ├─ arvore_atribuida.md
    ├─ gramatica_atributos.md
    ├─ julgamento_de_tipos.md
    └─ erros_semanticos.md

▶️ 6. Como Executar

No diretório raiz:

python -m src.main tests/fatorial.txt


Substitua o último arquivo por qualquer entrada desejada.

📌 7. Considerações Finais

O projeto cumpre integralmente os requisitos das Fases 1 a 4, com documentação completa, otimizações implementadas, geração de assembly compatível com o processador ATmega328P e produção automática de arquivo HEX funcional para testes no Arduino Uno.

O compilador está modularizado, permitindo extensão futura (nova gramática, novos operadores, modos de otimização, integração com simuladores AVR, etc).

