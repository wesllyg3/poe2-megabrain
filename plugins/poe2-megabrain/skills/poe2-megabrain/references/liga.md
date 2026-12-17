# Conquerors of Wraeclast (liga da 1.0)

Começou em 11/12/2026 com o lançamento. Números de tropas e construções: `liga.py` (dados do jogo). O resto vem das notas da GGG e de guias dos primeiros dias, que ainda podem mudar.

## Etapas

1. **Campanha.** Varric (alguns textos dizem "Varek") entra no Act 1. Recrute em mais de 70 pontos, junte War Supplies nos caches guardados e jogue mais de 20 Missions. No Act 1 você pega o martelo de Reforging.
2. **Fortaleza.** No endgame, escolha uma facção e construa. A primeira construção de tropa é grátis.
3. **Commanders.** Até três: o primeiro vem depois do primeiro grande cerco do endgame, e os outros dois depois do boss final da história (relato de guias). Recebem tropas e Waystones e limpam mapas em tempo real; com Tablets, buscam recompensas específicas.
4. **The Blood Lord's Promise.** A história de endgame contra os Sanguar. Terminar libera a guerra.
5. **Guerra dos castelos.** Mais de 100 castelos, disputados pela facção inteira. Castelo dá raridade de item, mapas especiais e ponto de partida no Atlas enquanto a facção o mantiver.

## Batalhas

- Compare a força pedida pela Mission com a sua (`liga.py exercito`). Tropa morta não volta, mas perder a batalha não obriga a perder o exército: renasça no checkpoint e recue.
- Ordem de prioridade: força suficiente, depois contras (`liga.py contra`), depois posição.
- Adjacente é só frente, trás e lados; diagonal não conta. Alinhado é a linha ou coluna inteira.
- Ponha suportes atrás ou ao lado de corpo a corpo, escudos contra linhas de arqueiros e casters, e quebre cedo a linha Vampiric: cada uma fortalece as outras.
- O jogador decide a luta: mate você os suportes e casters inimigos, depois o chefe.

## O que mudou na 1.0.0c (16/12/2026)

Detalhes: `kb.py "1.0.0c troops" --tipo hotfix`.

- Recrutar e melhorar tropa no endgame custa **metade do ouro**, e toda Mission de endgame termina com um cache de ouro para o dono do mapa.
- **Veteran** (+50% de força) e **Elite** (+100%) aparecem nos Recruitment Outposts do Atlas. São diferentes das tropas que a fortaleza melhora e que o `liga.py` chama de elite.
- Supplies aparecem no mapa ao matar o boss e ao achar checkpoints.
- A Mission que pede arma de cerco agora avisa antes.

**Anunciado e ainda fora da 1.0.0c** (`--tipo anunciado`): vampiros do Sevira's Castle sem bônus entre si, botão Retreat e Hunting Grounds dos Sanguar com recompensas melhores.

## Supplies (Mantimentos)

Construção custa **Supplies**; tropa custa **ouro**. Missions também gastam Supplies.

- **Campanha:** caches guardados (ícone de espada e escudo, carroça quebrada). Para repetir uma área, Ctrl+clique no waypoint e instância nova.
- **Endgame:** mapas do Atlas marcados "War Supplies" são a fonte prioritária; os mapas comuns também têm estoque guardado. Uma tabela da comunidade (poe2tools.wiki, sem dizer a unidade nem a fonte) mostra o fator de Supplies subindo com o tier: 2051 no T1, 2816 no T8, 3713 no T11, 6119 no T15, 7062 no T16. Use como tendência, não como valor por mapa.
- **Em grupo:** até o fim do Act 5 todos recebem o valor cheio do baú; depois, quem não é dono da área recebe metade.
- **Não confirmado:** se commanders trazem Supplies. Os guias só dizem que trazem os itens e ficam com o ouro.

## Facções

Fatos dos dados do jogo, não ranking:

- **Ezomyte:** elenco mais variado (escudo, arqueiro, mago, cura, cultista). Bons contra Undead, o que ajuda contra os Sanguar. Unidade máxima: Seraph of Blind Devotion (Cathedral, a construção mais cara).
- **Maraketh:** Trading Posts aumentam a produção de todas as tropas, e há atordoamento (Daze). Cresce com o tempo.
- **Karui:** corpo a corpo com muita vida e melhorias pagas com Jade, que exige Jade Quarry.

A facção também define o lado na guerra. Dá para trocar, segundo Jonathan Rogers (GGG) em entrevista, mas o custo e o que se perde não foram divulgados: escolha como se fosse para ficar. O equilíbrio entre facções na guerra muda todo dia; se ele perguntar qual está ganhando, pesquise.

Ajude a escolher pelo jeito de jogar: quer opções e facilidade contra Undead (Ezomyte), quer acúmulo passivo (Maraketh), quer linha de frente resistente (Karui).

## Reforging

1. Use o material na peça e escolha o modificador que você tiraria: vira Forgemark.
2. Repita nos outros ruins.
3. Reforje: cada Forgemark vira um Fractured aleatório e travado.

- Faça **antes** do resto do craft. Item que já tem Fractured não aceita Forgemark, então marque tudo de uma vez.
- Material por peça: Iron (arma e aljava), Hide (armadura e cinto), Gold (amuleto e anel), Raw Bloodstone (jewel).
- Básico só até ilvl 64; Greater garante nível de mod 35 e Perfect, 50. Guarde Perfect para base boa.
- Sanguar Resin, Thread e Oil (até a 1.0.0b: Crimson Copper, Leather e Silver) sobem 1 tier de um mod que você quer manter, até ilvl 35: use na campanha, não guarde.
- Bloodvials trocam um **sufixo** por um exclusivo, no máximo um por item.

## Não confirmado

Custo da troca de facção, custo das armas de cerco, requisito de cada commander, perdas e tempo dos commanders, lista completa dos 8 desafios. Os prêmios saem com 2, 4, 6 e 8 desafios (Lordsworn Armour Set). Se perguntarem, pesquise e diga a data.
