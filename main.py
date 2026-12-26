"""Pancake one-liner, 200 gate, ratio/leavening/rest/heat/bubble/trick. Stdlib only; writes entry.txt."""
import os
from pathlib import Path

ENTRY = "Mix 250g flour, 1 tbsp baking powder, 2 tbsp sugar, 300ml buttermilk, 2 eggs, 40g butter, ½ tsp salt; rest 10 min, ladle medium-low till bubbles pop and hold, flip once — leave lumps, they're lift."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(len(ENTRY), ENTRY)

if __name__ == "__main__":
    main()
