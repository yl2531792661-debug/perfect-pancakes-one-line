"""One-Line Recipe for the Perfect Pancakes.

Angles drafted:
1. Mix flour, milk and egg, fry until golden on both sides, serve hot with butter.
2. Whisk 200g flour, 1 tbsp sugar, 2 tsp baking powder and a pinch of salt with 300ml milk, 1 egg and melted butter, rest 10 minutes, fry on medium until bubbles hold their holes, flip once.
3. Lumpy batter is fine: fold wet into dry, rest, ladle onto a hot pan and flip at the first bubbles.

Winner: Angle 2. It is cookable as written: exact ratio, leavening, rest, medium heat, and 'bubbles hold their holes' is the memorable flip cue a cook keeps.
"""

import os
from pathlib import Path

# Final line; bubbles holding their holes is the flip cue worth remembering.
ENTRY = 'Whisk 200g flour, 1 tbsp sugar, 2 tsp baking powder and a pinch of salt with 300ml milk, 1 egg and melted butter, rest 10 minutes, fry on medium until bubbles hold their holes, flip once.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1 to 200 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
