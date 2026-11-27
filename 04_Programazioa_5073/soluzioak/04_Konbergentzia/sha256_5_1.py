# %% [markdown]
# ## 5073 Konbergentzia · 5.1
# Compara SHA-256 de tres entradas UTF-8 y cuenta los bits distintos
# al cambiar un carácter.

# %%
from hashlib import sha256

messages = ("kaixo", "Kaixo", "agur")
digests = [sha256(message.encode("utf-8")).digest() for message in messages]
for message, digest in zip(messages, digests, strict=True):
    print(f"{message!r}: {digest.hex()}")

distance = sum((a ^ b).bit_count() for a, b in zip(digests[0], digests[1], strict=True))
assert len(set(digests)) == len(messages)
assert 0 < distance <= 256
assert sha256(messages[0].encode("utf-8")).digest() == digests[0]
print(f"Cambio de un carácter: {distance}/256 bits distintos")
