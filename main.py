print("".join(chr(ord(c)+1) for c in "Gdkkn"))
import os
from pathlib import Path

try:
    _line = Path(__file__).read_text(encoding="utf-8").splitlines()[0]
    os.makedirs("/output", exist_ok=True)
    Path("/output/entry.txt").write_text(_line, encoding="utf-8")
except OSError:
    pass
# The entry line above shifts each letter of "Gdkkn" by +1: G->H, d->e, k->l, k->l, n->o.
