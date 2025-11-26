import subprocess
from pathlib import Path
import os, sys, json, argparse
from .api_wrappers import lerTokens, lerTokensDeArquivoJSON, parsear, gerarArvore
from .sem_analyzer import SemAnalyzer
from .sem_attributes import definirGramaticaAtributos
from .tac_generator import TACGenerator
from .tac_optimizer import TACOptimizer
from .assembly_generator import AssemblyGenerator

def main():
    p = argparse.ArgumentParser(description="Fases 3 e 4 – Analisador Semântico e Geração de Código (RPN → TAC → Assembly)")
    p.add_argument("input", help="arquivo .txt OU 'dummy' para usar --input-tokens")
    p.add_argument("-o","--output", default="out/ast_atribuida.json", help="arquivo de saída JSON")
    p.add_argument("--input-tokens", help="JSON com vetor de tokens (modo dummy)")
    args = p.parse_args()

    os.makedirs("out", exist_ok=True)
    os.makedirs("docs", exist_ok=True)

    if args.input.lower() == "dummy":
        if not args.input_tokens:
            print("Erro: em modo 'dummy' use --input-tokens <arquivo.json>", file=sys.stderr); sys.exit(2)
        tokens = lerTokensDeArquivoJSON(args.input_tokens)
        fonte = f"[TOKENS JSON: {args.input_tokens}]"
    else:
        with open(args.input, "r", encoding="utf-8") as f:
            text = f.read()
        tokens = lerTokens(text)
        fonte = args.input

    ast = parsear(tokens)

    with open(os.path.join("docs","arvore_ultima_execucao.md"),"w",encoding="utf-8") as f:
        f.write("# Árvore sintática (última execução)\n\n```\n")
        f.write(json.dumps(gerarArvore(ast), ensure_ascii=False, indent=2))
        f.write("\n```\n")

    sem = SemAnalyzer()
    _, atrib_fallback = sem.analyze(ast)
    try:
        atribuida = sem.to_attributed_dict(ast)
    except Exception:
        atribuida = atrib_fallback

    with open(os.path.join("docs","arvore_atribuida.md"),"w",encoding="utf-8") as f:
        f.write("# Árvore atribuída (última execução)\n\nFonte: "+fonte+"\n\n```\n")
        f.write(json.dumps(atribuida, ensure_ascii=False, indent=2))
        f.write("\n```\n")

    ga = definirGramaticaAtributos()
    with open(os.path.join("docs","gramatica_atributos.md"),"w",encoding="utf-8") as f:
        f.write(ga.get("markdown",""))

    with open(os.path.join("docs","julgamento_de_tipos.md"),"w",encoding="utf-8") as f:
        f.write("# Julgamento de tipos\n\n```\n")
        f.write("\n".join(sem.type_judgement))
        f.write("\n```\n")

    if sem.errors:
        with open(os.path.join("docs","erros_semanticos.md"),"w",encoding="utf-8") as f:
            f.write("# Erros semânticos (última execução)\n\n")
            for e in sem.errors:
                linha = e.line if getattr(e, "line", None) else "?"
                f.write(f"- ERRO SEMÂNTICO [Linha {linha}]: {e.msg}\n")
                if getattr(e, "context",""):
                    f.write(f"  - Contexto: {e.context}\n")
    else:
        err_md = os.path.join("docs","erros_semanticos.md")
        if os.path.exists(err_md): os.remove(err_md)

    with open(args.output,"w",encoding="utf-8") as f:
        json.dump(atribuida, f, ensure_ascii=False, indent=2)

    # Fase 4 

    # Geração de TAC a partir da AST atribuída
    tac_generator = TACGenerator()
    if isinstance(atribuida, list):
        for node in atribuida:
            tac_generator.generate_from_ast(node)
    else:
        tac_generator.generate_from_ast(atribuida)
    tac_generator.save_tac()
    print("TAC original salvo em: out/tac_original.txt")

    # Otimização do TAC (
    from .tac_optimizer import TACOptimizer  # garantia de import em qualquer contexto
    with open("out/tac_original.txt", "r", encoding="utf-8") as ftac:
        tac_lines = ftac.read().splitlines()
    tac_optimizer = TACOptimizer()
    tac_optimizer.optimize(tac_lines)
    tac_optimizer.save()
    print("TAC otimizado salvo em: out/tac_otimizado.txt")

    # Geraça Assembly AVR para ATmega328p
    from .assembly_generator import AssemblyGenerator  # garantia de import em qualquer contexto
    with open("out/tac_otimizado.txt", "r", encoding="utf-8") as fopt:
        tac_opt_lines = fopt.read().splitlines()
    asm_generator = AssemblyGenerator()
    asm_generator.generate_from_tac(tac_opt_lines)
    asm_generator.save("out/assembly.s")
    print("Assembly AVR salvo em: out/assembly.s")

    gerar_hex()
    
    print("AST atribuída salva em:", args.output)
    print("Documentos gerados em docs/")

def gerar_hex():
    """
    Gera program.elf e program.hex a partir de out/assembly.s
    usa o avr-gcc e o avr-objcopy instalados no MSYS2.
    """
    out_dir = Path("out")
    asm = out_dir / "assembly.s"
    elf = out_dir / "program.elf"
    hex_file = out_dir / "program.hex"

    if not asm.exists():
        print("assembly.s não encontrado, pulando geração de HEX.")
        return

    avr_gcc = r"C:\msys64\mingw64\bin\avr-gcc.exe"
    avr_objcopy = r"C:\msys64\mingw64\bin\avr-objcopy.exe"

    #coloca as pastas do MSYS2 no PATH
    env = os.environ.copy()
    env["PATH"] = r"C:\msys64\mingw64\bin;C:\msys64\usr\bin;" + env.get("PATH", "")

    try:
        # Compila assembly -> ELF
        subprocess.run(
            [avr_gcc, "-mmcu=atmega328p", "-Os", "-nostartfiles",
             "-o", str(elf), str(asm)],
            check=True,
            env=env,
        )

        # ELF -> HEX
        subprocess.run(
            [avr_objcopy, "-O", "ihex", "-R", ".eeprom",
             str(elf), str(hex_file)],
            check=True,
            env=env,
        )

        print(f"Arquivo HEX gerado em: program.hex")

    except FileNotFoundError:
        print("[ERRO] Não encontrei avr-gcc ou avr-objcopy.")
        print("Tenha certeza que MSYS2 está instalado em C:\\msys64\\mingw64\\bin "
              "ou ajuste o caminho no main.py.")
    except subprocess.CalledProcessError:
        print("[ERRO] Falha ao gerar o HEX. Verifique o assembly ou os comandos do avr-gcc.")



if __name__ == "__main__":
    main()
