"""Write the single group-chat-ending reply to entry.txt.

The joke works as a deterrent rather than a plea for calm. The mock
official "New rule" framing gives a bystander instant referee authority
without picking a side, so nobody has to lose face. The cost of typing
the next message suddenly becomes explaining the whole heated exchange
out loud to Grandma, slowly, which turns an abstract screen argument
into an embarrassing real-world performance. The final restriction,
using only the actual facts, quietly suggests that much of the fight
would not survive being said plainly to a real person in the room.
Silence becomes the funniest and safest move for everyone.
"""

import os


LINE = (
    "New rule: whoever types next must explain this whole argument "
    "out loud to Grandma, slowly, using only the actual facts."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
