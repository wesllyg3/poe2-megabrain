# Builds do poe.ninja

O site protege as páginas de personagens contra acesso automático, então o caminho depende do ambiente. Tente nesta ordem e não insista contra um bloqueio.

## Um personagem

1. `fetch_build.py <link> builds/nome.xml`. Se responder 403 ou "sem acesso", passe ao 2.
2. Navegador, se houver um nesta sessão: abra o link, use o botão da página que copia ou exporta para o Path of Building, salve o código num .txt e rode `fetch_build.py arquivo.txt builds/nome.xml`.
3. Peça ao usuário o código exportado ou um link do pobb.in. Explique em uma frase que o poe.ninja bloqueou a leitura.

No navegador, a página do personagem tem um campo com o código do PoB (`Path of Building import code`) e um botão de copiar. Se o texto da página vier vazio, leia os elementos interativos ou o `main`. Para só entender a build, dá para ler gemas, itens e árvore ali mesmo; para calcular, salve o código em .txt.

Perfil privado (401): só o dono pode liberar.

## Página com vários personagens ("quais as melhores dessa lista?")

1. Abra o link no navegador e preserve os filtros dele (classe, habilidade, liga).
2. Anote o que a página mostra por personagem (nível, vida, ES, EHP, DPS, habilidade) e quantos existem no total.
3. Escolha uma amostra de 5 a 10, não só o topo por DPS: inclua alguns de nível e EHP medianos. O topo costuma ter equipamento caríssimo e mostra o teto, não o que o usuário vai ter.
4. Traga cada um como acima. Vá no ritmo de uma pessoa; são poucas páginas.
5. `pob.py rank builds/*.xml --goal ...`
6. Diga quantos foram comparados, de quantos, e quais não abriram.

O DPS mostrado no poe.ninja usa a configuração de cada jogador, então não compara bem entre builds: confira as condições com `inspect`.

## Quanto custa

Preços por categoria em `poe.ninja/poe2/economy/<liga sem espaços>/` + `unique-accessories`, `unique-jewels`, `unique-flasks`, `unique-charms`, `unique-armours`, `unique-weapons`, `lineage-support-gems`, `runes`, `soul-cores`, `uncut-gems`, `currency`. A lista abre com 40 linhas (há "show more") e cada valor tem o ícone da moeda: confira se é divine ou chaos.

- Some e diga o total com e sem o item mais caro, com liga, data e cotação do divine.
- Itens raros não têm preço ali. O site oficial de trade costuma barrar com verificação anti-bot: não tente contornar nem chute; indique o botão de busca no comércio ao lado de cada item na página do personagem.
- Unique com mod variável (Prism of Belief, Heart of the Well) tem preço geral, não o daquele mod.
- Diga quais peças fazem a build funcionar e quais são luxo, e em que ordem comprar.

Vale também dizer o que as melhores têm em comum (uniques, keystones, suportes): isso ajuda mais que copiar uma só.
