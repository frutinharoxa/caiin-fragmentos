# ▛///▞ Gerador simples de fragmentos 

Gerador de fragmentos `.md` com assinaturas numéricas únicas e referências cruzadas em formato wiki-link.

---

## Requisitos

- Python 3.6 ou superior
- Nenhuma dependência externa — só bibliotecas padrão

---

## Como usar

```bash
python script.py frag <quantidade>
```

**Exemplo — gerar 12 fragmentos:**

```bash
python script.py frag 12
```

Os arquivos são criados automaticamente dentro de uma pasta chamada `VAR/`, no mesmo diretório do script.

---

## Estrutura gerada

```
VAR/
├── Fragmento 1.md
├── Fragmento 2.md
├── Fragmento 3.md
└── ...
```

Cada arquivo segue este padrão interno:

```
▛///▞ CAIIN :: 657748591 905740431 380122166 713894912 417281559
[[Fragmento 2]] [[Fragmento 3]] [[Fragmento 5]] :: ▚▚▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂
```

### Linha 1 — Assinatura
- 5 blocos de 9 dígitos gerados aleatoriamente
- Nenhum fragmento do mesmo lote repete o mesmo conjunto de blocos

### Linha 2 — Referências cruzadas
- 3 links no formato `[[Fragmento N]]`, compatíveis com Obsidian e outros editores de notas
- Cada referência aponta para um fragmento existente dentro de até 5 posições de distância
- Fragmentos nas bordas (como o primeiro e o último) ajustam as referências automaticamente

---

## Compatibilidade

Os links `[[]]` são reconhecidos como links internos por:

- [Obsidian](https://obsidian.md/)
- [Logseq](https://logseq.com/)
- [Foam](https://foambubble.github.io/foam/) (VS Code)
- Qualquer editor que suporte wiki-links

---

## Erros comuns

| Mensagem | Causa |
|---|---|
| `Uso: python script.py frag <quantidade>` | Comando digitado errado |
| `'X' não é um número válido` | O segundo argumento não é um inteiro |
| `a quantidade deve ser pelo menos 1` | Valor zero ou negativo informado |
