# Fontes

Em ordem de confiança:

1. Notas de patch e hotfix da GGG (pathofexile2.com, pathofexile.com). Mudam depois de publicadas: use a versão mais recente.
2. Dados do jogo: `pob.py gem` (dados do PoB instalado), a árvore oficial em github.com/grindinggear/poe2-skilltree-export e o poe2db.tw (português em poe2db.tw/pt/Nome_Com_Underline).
3. `kb.py`: base local até a 1.0.0b Hotfix 3, com a fonte de cada mecânica indicada.
4. poe2wiki.net, Maxroll, Mobalytics, poebuilds.cc: boas para conceito e guias; confira a data.
5. Vídeos e Reddit: relato, não prova.

Armadilhas comuns: páginas de antes de 11/12/2026 descrevem o acesso antecipado; nomes iguais no PoE1 (Shadow, Assassin, Chaos Orb, Impale) funcionam de outro jeito; a descrição da gema pode omitir condições que aparecem em `raw stats` no `pob.py gem`.

## Pesos de craft

Vêm do poe2db. Famílias novas da 1.0 ainda sem medição aparecem como `(nao medido)`, e `craft.py` mostra uma faixa ou um aviso. Nunca apresente esses casos como chance exata.

## Depois de um patch grande

`pob.py setup` atualiza gemas, uniques, bases, árvore e cálculo. A base local (`data/`: mecânicas, liga, pesos, waystones, Atlas, nomes do filtro) não se atualiza sozinha: avise o usuário que ela pode estar velha e apoie-se nas notas oficiais.
