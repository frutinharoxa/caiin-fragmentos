import sys
import os
import random

BORDER_TOP = "▛///▞"
BORDER_BOTTOM = "▚▚▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂"

def gerar_bloco_numero():
    """Gera um bloco de 9 dígitos randômicos (sem zero inicial)."""
    return str(random.randint(100000000, 999999999))

def gerar_blocos_unicos(quantidade):
    """Gera uma lista de conjuntos de 5 blocos únicos por fragmento."""
    conjuntos = set()
    resultado = []
    while len(resultado) < quantidade:
        blocos = tuple(gerar_bloco_numero() for _ in range(5))
        if blocos not in conjuntos:
            conjuntos.add(blocos)
            resultado.append(blocos)
    return resultado

def gerar_referencias(indice, total):
    """
    Gera 3 referências únicas para fragmentos existentes,
    dentro de até 5 casas de distância do fragmento atual.
    Índice é 1-based.
    """
    candidatos = []
    for delta in range(-5, 6):
        vizinho = indice + delta
        if vizinho != indice and 1 <= vizinho <= total:
            candidatos.append(vizinho)

    if len(candidatos) < 3:
        # Fallback: complementa com outros fragmentos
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

def main():
    args = sys.argv[1:]

    if len(args) < 2 or args[0].lower() != "frag":
        print("Uso: python script.py frag <quantidade>")
        print("Exemplo: python script.py frag 12")
        sys.exit(1)

    try:
        quantidade = int(args[1])
    except ValueError:
        print(f"Erro: '{args[1]}' não é um número válido.")
        sys.exit(1)

    if quantidade < 1:
        print("Erro: a quantidade deve ser pelo menos 1.")
        sys.exit(1)

    if quantidade < 3:
        print("Aviso: com menos de 3 fragmentos, as referências podem ser limitadas.")

    print(f"\n:: CAIIN FRAGMENT GENERATOR ::")
    print(f"   Gerando {quantidade} fragmento(s)...\n")
    gerar_fragmentos(quantidade)

if __name__ == "__main__":
    main()
