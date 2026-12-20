import os

# One upgrade only: chili crisp, bloomed in the pot before the water goes in.
# The crackling garlic and shallots give sound, aroma, and crunch in one step.
# Brick-red oil on every strand is the vivid, restaurant-grade payoff.
ENTRY = "Fry a spoonful of chili crisp in the pot until its garlic and shallots crackle, then add the water and noodles so every strand glistens with brick-red, smoky, spicy, savory oil."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
