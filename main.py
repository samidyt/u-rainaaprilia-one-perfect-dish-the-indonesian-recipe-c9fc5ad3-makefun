#!/usr/bin/env python3
"""One Perfect Dish: Rendang Daging Sapi, Padang, West Sumatra.

Writes the recipe to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt) and self-checks the sealed gate: 1-1000 UTF-8
characters, not only whitespace.
"""

import hashlib
import os
import sys

RECIPE = """RENDANG DAGING SAPI - Padang, West Sumatra
Indonesia's most famous dish: beef slow-cooked in spiced coconut milk until the sauce turns dark, oily, and clings to every piece. Serves 4.

Ingredients
500 g beef chuck, in 4 cm cubes; 400 ml coconut milk; 2 lemongrass stalks, bruised; 3 kaffir lime leaves; 1 turmeric leaf (or 1 tsp turmeric); 2 tbsp tamarind paste; salt and palm sugar to taste.
Bumbu (spice paste): 8 shallots, 5 garlic cloves, 5 dried red chillies (soaked), 3 cm ginger, 3 cm galangal, 1 tsp coriander, 1/2 tsp cumin.

Method
1. Blend the paste smooth with a little water.
2. Simmer paste, coconut milk, lemongrass and leaves over medium heat, stirring, until fragrant and the oil splits - about 10 minutes.
3. Add the beef and tamarind. Keep a gentle bubble, lid ajar.
4. Cook 2-2.5 hours, stirring every 15 minutes, until the sauce is dark brown, the oil separates and the beef yields to a fork.
5. Season with salt and palm sugar, rest 10 minutes, then serve with steamed rice."""


def check_gate(text):
    """Sealed gate: 1-1000 UTF-8 chars, not only whitespace."""
    chars = len(text)
    if not 1 <= chars <= 1000:
        return f"FAIL: {chars} chars outside 1-1000"
    if not text.strip():
        return "FAIL: entry is only whitespace"
    return None


def main():
    text = RECIPE
    problem = check_gate(text)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    out_text = text + "\n"
    chars = len(out_text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(out_text)
    digest = hashlib.sha256(out_text.encode("utf-8")).hexdigest()
    print(f"OK: {chars} chars ({len(out_text.encode('utf-8'))} bytes)")
    print(f"sha256: {digest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
