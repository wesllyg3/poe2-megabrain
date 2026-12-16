# PoE2 Megabrain

Um especialista em **Path of Exile 2** para conversar em português no Claude. Você pergunta como perguntaria a um amigo que joga muito, e ele confere antes de responder: calcula com o Path of Building, consulta dados do jogo ou pesquisa na web.

Feito para a 1.0 e a liga **Conquerors of Wraeclast**. Base de dados até a **1.0.0b Hotfix 3 (15/12/2026)**, mais o anúncio da GGG de 16/12.

## O que ele faz

| Função | Exemplo do que perguntar |
|---|---|
| **Avaliar builds** do poe.ninja, do pobb.in ou por código do PoB | "Essa build é boa? O que está fraco?" |
| **Explicar como se joga** uma build, no mapa e no boss | "Como o cara joga com isso?" |
| **Comparar e ranquear** várias builds | "Qual dessas três é melhor para boss?" |
| **Testar trocas** de item, suporte, gema ou árvore | "Vale trocar meu cajado por este?" |
| **Estimar o custo** de um setup e a ordem de compra | "Quanto custa? O que compro primeiro?" |
| **Achar por que você morre** | "Por que eu morro do nada no T15?" |
| **Guiar na liga**: facções, tropas, contras, fortaleza, Mantimentos, commanders, Reforging | "Que tropa usar contra Undead?" |
| **Calcular craft**: tiers e chances de modificadores | "Qual a chance de sair esse mod?" |
| **Waystones**: mods perigosos e regex para a busca | "Faz um regex para evitar esses mods" |
| **Atlas**: planejar a árvore para a mecânica que você quer | "Monta minha árvore para Breach" |
| **Filtro de loot**: criar, validar e testar | "Faz um filtro mais rígido" |
| **Farm de currency**, com pesquisa do que rende no momento | "O que farmar hoje?" |
| **Patch notes, gemas, uniques e mecânicas** | "O que mudou no Infernalist?" |

## Como funciona

1. **Você conversa normalmente.** O Claude percebe que o assunto é PoE2 e usa a skill.
2. **Ele escolhe a fonte certa.** Números de build vêm do Path of Building. Liga, craft, Atlas e waystones vêm da base incluída aqui. Preço e meta ele pesquisa na hora.
3. **Ele responde separando as coisas:** o que foi calculado, o que veio de uma fonte e o que é opinião. Quando algo não está confirmado, ele avisa.

Na primeira conta de build, ele baixa o Path of Building (cerca de 100 MB) para o ambiente do Claude, normalmente na nuvem. As outras funções não precisam disso.

## Instalar

Antes, ligue a execução de código nas configurações do Claude.

1. No Claude, abra **Customize > Plugins > Add > Add marketplace**.
2. Cole `wesllyg3/poe2-megabrain` e adicione o plugin **PoE2 Megabrain**.
3. Abra uma conversa nova e pergunte algo do jogo.

No Claude Code:

```
/plugin marketplace add wesllyg3/poe2-megabrain
/plugin install poe2-megabrain@poe2-megabrain-br
```

## Atualizações

**Esta skill será atualizada conforme saírem novos patch notes, hotfixes e ligas.** O jogo muda rápido, então uma resposta sobre balanceamento pode mudar de um patch para o outro.

- **Para receber:** no menu do marketplace, ligue **Sync automatically**. Se a opção não aparecer ou não ligar, clique em **Check for updates** depois de cada patch.
- **O que mudou:** veja NOVIDADES.md, no repositório.
- **Saiu um patch e a skill ainda não foi atualizada?** Ela é instruída a procurar as notas oficiais mais novas antes de responder sobre balanceamento, bugs ou liga. Na dúvida, peça: "confere no último patch".

## Limites

- Não joga, não compra e não manda mensagem por você.
- Nunca pede senha, cookie ou `POESESSID`. Não envie isso a ninguém.
- O poe.ninja pode bloquear a leitura do link. Nesse caso, copie o código do Path of Building na página da build e cole na conversa.
- O Path of Building não calcula tudo, e a skill pode errar. Confira antes de gastar muita moeda.
- Não serve para Path of Exile 1.

## Licença e créditos

GPL-3.0, com partes MIT. Os dados de tropas e construções (`liga.json`) vêm do poe2db.tw, cuja wiki é CC BY-NC-SA 3.0: **não use comercialmente**. Autores e fontes em [CREDITOS.md](skills/poe2-megabrain/CREDITOS.md).

Projeto de fã. This product isn't affiliated with or endorsed by Grinding Gear Games in any way.
