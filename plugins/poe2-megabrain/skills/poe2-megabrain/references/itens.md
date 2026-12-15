# Itens para `pob.py items`

Um arquivo de texto, um bloco por item, separados por linha em branco. O texto que o jogo copia com Ctrl+C (cliente em inglês) já serve.

```
Rarity: RARE
Pain Volley (8 div)
Obliterator Bow
Quality: 20
Implicits: 1
{enchant}{rune}Bow Attacks fire an additional Arrow
57% increased Physical Damage
+149 to Accuracy Rating
Adds 19 to 40 Physical Damage
```

- Linha 2: nome. O preço entre parênteses aparece na tabela.
- Linha 3: a base real, como no anúncio. Base inventada dá erro.
- `Implicits: N`: quantas das linhas seguintes são implícitas. Runas e encantamentos contam, com o prefixo `{enchant}{rune}`.
- Unique: `Rarity: UNIQUE`. Corrompido: `Corrupted` na última linha.
- Não escreva dano, ataques por segundo nem requisitos: o PoB calcula.
- Não inclua o item atual: a linha `[CURRENT]` sempre aparece.

Slots: `Weapon 1`, `Weapon 2`, `Helmet`, `Body Armour`, `Gloves`, `Boots`, `Amulet`, `Ring 1`, `Ring 2`, `Belt`.

## Conferir antes de recomendar

- `weapon DPS` bate com o anúncio? (O site mostra normalizado para 20% de qualidade.) Se não bater, houve erro de transcrição.
- `CANNOT USE YET`: falta nível ou atributo. Diga junto da recomendação, não depois da compra.
- `not calculated`: o PoB não entendeu a linha. Veja se ela importa para a habilidade dele.
- Item lido de print ou descrito no chat: mostre o `weapon DPS` para ele confirmar.
