"""Title: Water, Allegedly

Drafts considered:
1. Interrogation angle: the fridge light as a spotlight catching me
   negotiating with a foil-wrapped half onion at midnight.
2. False-pretext angle: going for water, eating eleven cold dumplings
   in the door-light, then framing my roommate with the empty plate.
3. Diet-betrayal angle: virtuous at 11:58, demolishing leftover cake
   by 12:03 while whispering that tomorrow counts as a new life.

Why chosen: Draft 2 has the clearest scene, a concrete number
(eleven dumplings), a visual comparison (raccoon caught on camera),
and a small final twist -- the crime is not just eating, it is
planting evidence so Morning Me blames someone else. It stays in
one sentence and reads fast in a pairwise comparison.

Revision note: changed "put" to "slid" for the plate -- quieter,
sneakier, and it makes the cover-up feel deliberate.
"""

import os

ENTRY = (
    "I opened the fridge at midnight for water, ate 11 cold dumplings "
    "in the door-light like a raccoon caught on camera, and slid the "
    "empty plate back so Morning Me would blame my roommate."
)

LIMIT = 280


def main() -> None:
    assert len(ENTRY) <= LIMIT, f"Entry is {len(ENTRY)} chars, limit is {LIMIT}"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
