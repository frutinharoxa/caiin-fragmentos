import sys
import os
import random

# garante que o diretório de trabalho é sempre o da pasta do script
os.chdir(os.path.dirname(os.path.abspath(__file__)))

BORDER_TOP = "▛///▞"
BORDER_BOTTOM = "▚▚▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂"

def gerar_bloco_numero():
    return str(random.randint(100000000, 999999999))

def gerar_blocos_unicos(quantidade):
    conjuntos = set()
    resultado = []
    while len(resultado) < quantidade:
        blocos = tuple(gerar_bloco_numero() for _ in range(5))
        if blocos not in conjuntos:
            conjuntos.add(blocos)
            resultado.append(blocos)
    return resultado

def gerar_referencias(indice, total):
    candidatos = []
    for delta in range(-5, 6):
        vizinho = indice + delta
        if vizinho != indice and 1 <= vizinho <= total:
            candidatos.append(vizinho)

    if len(candidatos) < 3:
        todos = [i for i in range(1, total + 1) if i != indice]
        for t in todos:
            if t not in candidatos:
                candidatos.append(t)

    escolhidos = random.sample(candidatos, min(3, len(candidatos)))
    escolhidos.sort()
    return escolhidos

def gerar_fragmentos(quantidade):
    pasta = "VAR"
    os.makedirs(pasta, exist_ok=True)

    todos_blocos = gerar_blocos_unicos(quantidade)

    for i in range(1, quantidade + 1):
        blocos = todos_blocos[i - 1]
        linha_numeros = " ".join(blocos)

        refs = gerar_referencias(i, quantidade)
        linha_refs = " ".join(f"[[Fragmento {r}]]" for r in refs)

        conteudo = (
            f"{BORDER_TOP} CAIIN :: {linha_numeros}\n"
            f"{linha_refs} :: {BORDER_BOTTOM}"
        )

        nome_arquivo = os.path.join(pasta, f"Fragmento {i}.md")
        with open(nome_arquivo, "w", encoding="utf-8") as f:
            f.write(conteudo)

        print(f"  [OK] Fragmento {i}.md gerado")

    print(f"\n✔ {quantidade} fragmentos criados na pasta '{pasta}/'")

def modo_interativo():
    try:
        print("\n:: CAIIN FRAGMENT GENERATOR ::\n")
        while True:
            entrada = input("quantos fragmentos gerar? ")
            try:
                quantidade = int(entrada)
                if quantidade < 1:
                    print("precisa ser pelo menos 1.")
                    continue
                break
            except ValueError:
                print("número inválido, tenta de novo.")

        print()
        gerar_fragmentos(quantidade)
        input("\npressione enter para encerrar...")

    except Exception as e:
        print(f"\n[ERRO] {e}")
        input("\npressione enter para encerrar...")

def modo_terminal(args):
    if len(args) < 2 or args[0].lower() != "frag":
        print("uso: python script.py frag <quantidade>")
        sys.exit(1)

    try:
        quantidade = int(args[1])
    except ValueError:
        print(f"erro: '{args[1]}' não é um número válido.")
        sys.exit(1)

    if quantidade < 1:
        print("erro: a quantidade deve ser pelo menos 1.")
        sys.exit(1)

    print(f"\n:: CAIIN FRAGMENT GENERATOR ::\n")
    gerar_fragmentos(quantidade)

if __name__ == "__main__":
    args = sys.argv[1:]
    if args:
        modo_terminal(args)
    else:
        modo_interativo()
