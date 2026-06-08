▛///▞ CAIIN Fragment Generator
Gerador de fragmentos `.md` com assinaturas numéricas únicas e referências cruzadas em formato wiki-link.
---
Requisitos
Python 3.6 ou superior
Nenhuma dependência externa
---
Como usar
Duplo clique em `script.py` e siga as instruções, ou via terminal:
```bash
python script.py frag <quantidade>
```
Os arquivos são criados dentro de uma pasta `VAR/` no mesmo diretório do script.
---
Estrutura gerada
```
▛///▞ CAIIN :: 657748591 905740431 380122166 713894912 417281559
\\\[\\\[Fragmento 2]] \\\[\\\[Fragmento 3]] \\\[\\\[Fragmento 5]] :: ▚▚▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂▂
```
Cada fragmento tem 5 blocos de 9 dígitos únicos no lote e 3 referências a fragmentos vizinhos (até 5 posições de distância), compatíveis com Obsidian e similares.
