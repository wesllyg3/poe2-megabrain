# Builds com o Path of Building

Prepare uma vez: `python3 $S/pob.py setup`. `pob.py versao` mostra se há versão mais nova.

Receber: `python3 $S/fetch_build.py <link pobb.in | poe.ninja | arquivo.txt com o código> builds/nome.xml`.

| Pedido | Comando |
|---|---|
| Números, ou antes e depois | `pob.py stats build.xml [variante.xml ...] [--skill "Ice Shot"]` |
| Ranquear várias | `pob.py rank a.xml b.xml ... [--goal balanced\|damage\|survival] [--skill "..."]` |
| De onde vem o dano, buffs e condições ativas | `pob.py inspect build.xml` |
| Qual item é melhor | `pob.py items build.xml itens.txt --slot "Weapon 1" [--sort clear\|dps\|ehp]` (formato: `itens.md`) |
| Suportes: valor de cada um e melhores trocas | `pob.py supports build.xml [--skill "..."] [--lineage yes]` |
| Árvore: nós fracos e bons nós próximos | `pob.py tree build.xml --dist 4 > arvore.txt` (longo: leia o topo de cada seção) |
| Testar uma troca de nós inteira | `pob.py swap build.xml --remove ids --add ids` |
| Testar um mod, uma condição ou a versão com infusão | `variant.py build.xml nova.xml --mod "Gain 100% of Damage as Extra Fire Damage" --config conditionInfusionConsumedRecently=true --set "Comet=2"`, depois `stats` com as duas |
| Mudar suporte ou nível de gema | `variant.py build.xml nova.xml --add "Skill=Suporte" --remove "Skill=Suporte" --level "Skill=18"`, depois `stats` com as duas |

## Conferência

`stats` compara o resultado com o que estava salvo na build:

- **Tudo OK:** pode usar.
- **EHP e Life OK, só o dano diferente:** quase sempre foi salva numa versão anterior do PoB. O novo número vale para o patch atual, mas ache o motivo com `inspect`, `pob.py gem` e `kb.py` antes de explicar. Exemplo real: o suporte Rakiata's Flow passou a valer só para habilidades Empowered na 1.0, e builds antigas perderam dois terços do dano sem a descrição da gema avisar.
- **EHP ou Life diferente, ou o script recusou:** pare e investigue; não use os números.
- **Árvore anterior a `1_0`:** não representa o personagem no patch atual. Peça uma versão atualizada.

## O que o PoB deixa de fora

- **Pyromantic Pact (Infernalist):** conferido em 15/12/2026, o PoB não soma o fogo extra baseado em mana, então o DPS da página fica muito abaixo do real. Calcule: 4% de dano como fogo extra por 100 de mana atual (nível 20), o dobro com 65% da mana ou mais. Exemplo: 3.340 de mana cheia = 33,4 × 4 × 2 = 267%. Aplique com `--mod` e compare cheio e vazio. Confira antes se uma versão nova do PoB já calcula, para não contar duas vezes.
- **Infusões:** Arc com Lightning Infusion (`--config arcLightningInfused=true`) e Comet com Fire Infusion (`--set "Comet=2"`) vêm desligados. Cada repetição da habilidade consome a própria infusão.
- **Condições que ficam no mínimo:** Sigil of Power (1 estágio), Zenith (mana acima de 90%).
- Use esses cenários para comparar ("com mana alta bate X% mais forte"), não para prometer um DPS.

## Como se joga esta build?

Diga a ideia em uma frase e depois: limpar mapa, boss, o que mata o personagem, vale copiar. Para montar a sequência, leia as gemas com `pob.py gem`, os mods dos itens e os notables; veja qual cajado ou arma combina com qual habilidade; e separe o que é automático (auras, minions, triggers) do que ele aperta. Avise que a sequência é leitura sua, não observação do jogador.

Some toda a "Damage is taken from Mana before Life" (itens, jewels, árvore, e a parte que só vale após usar flask) antes de falar de sobrevivência.

## Avaliar e ranquear

1. A nota do `rank` é relativa ao grupo comparado, não absoluta.
2. O script escolhe a habilidade de maior DPS. Confirme que é a principal; se não for, use `--skill`.
3. Veja as condições ligadas (`inspect`) antes de comparar DPS: cargas cheias, Rage 30 e inimigo chocado inflam o número.
4. Nas duas ou três primeiras, rode `supports` e olhe pontos fracos: menor max hit, resistências abaixo de 75, atributos faltando.
5. Pese o que o PoB não mede: preço e raridade dos uniques, dificuldade de jogar, nível. Nível 98 com Mageblood não é conselho para quem começou ontem.

## Ler os números

- **DPS** aqui soma acerto e dano contínuo. Em algumas habilidades o PoB mostra só o acerto médio, então pode diferir da tela dele.
- **all-hit DPS** supõe que todos os projéteis acertam: conta nossa, boa para limpar grupos e exagerada para boss.
- **EHP** é média; **weakest max hit** diz que golpe mata primeiro. Quem morre "do nada" costuma ter max hit baixo, não EHP baixo.
- **not (fully) calculated:** o PoB não modela. 0% ali não quer dizer inútil; avise. Suporte com 0% pode servir para área ou recurso.
- Efeitos não se somam: teste o conjunto final junto.
- Antes de "corrigir" algo estranho, procure o keystone ou unique que explica.

Ao responder, comece pela conclusão ("troque X por Y: +19% de dano") e junte as ressalvas que mudam a decisão.
