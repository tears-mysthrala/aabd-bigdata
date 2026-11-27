# %% [markdown]
# # 5071 · Tokenización euskera/inglés
# Se usa cl100k_base y se conserva la comparación de las dos frases del
# ejemplo docente, tres pares y el escenario de coste. Las piezas son bytes
# porque un token aislado puede cortar un carácter Unicode.

# %%
from decimal import Decimal

import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")
examples = (
    "Adimen artifizialaren ereduak ulertzen ari naiz Lanbide Heziketan.",
    "Pneumonoultramicroscopicsilicovolcanoconiosis is a long word.",
)
pairs = (
    ("Kaixo, mundua!", "Hello, world!"),
    ("Gaur eguzkia atera da.", "Today the sun came out."),
    ("Adimen artifiziala etorkizuna da.", "Artificial intelligence is the future."),
)
for sentence in examples:
    ids = encoding.encode(sentence)
    pieces = [encoding.decode_single_token_bytes(token_id) for token_id in ids]
    assert b"".join(pieces).decode("utf-8") == sentence
    assert encoding.decode(ids) == sentence
    print(f"{len(ids):2} | {sentence}\n     {pieces}")

for eu, en in pairs:
    eu_count, en_count = (len(encoding.encode(text)) for text in (eu, en))
    print(f"{eu_count}/{en_count} ({eu_count / en_count:.2f}x) | {eu} / {en}")

# %% [markdown]
# ## Coste hipotético del enunciado
# 0,005 USD por 1.000 tokens de entrada y 10.000 mensajes cada día.
# Cada resultado depende del tokenizer, las frases y el supuesto de precio.

# %%
messages = (
    "Bezeroaren eskaera prozesatu da eta hurrengo egunean iritsiko da pakete osoa.",
    "The customer order has been processed and the full package will arrive the next day.",
)
price_per_thousand = Decimal("0.005")
costs = []
for language, message in zip(("EU", "EN"), messages, strict=True):
    count = len(encoding.encode(message))
    cost = Decimal(count) * 10_000 / 1_000 * price_per_thousand
    costs.append(cost)
    print(f"{language}: {count} tokens, {cost:.2f} USD/día")
print(f"Diferencia en 365 días: {(costs[0] - costs[1]) * 365:.2f} USD")
