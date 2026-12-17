import os

CARD = """2 A.M. RED LENTIL & COCONUT CURRY SOUP
1 bowl, 15 minutes, one pot, no soaking.

INGREDIENTS (lentils : water : coconut = 75g : 400ml : 200ml)
75g red lentils (1/2 cup), rinsed; 400ml water + 1 stock cube
200ml coconut milk (half a tin)
1 tbsp oil; 2 garlic cloves, sliced
1 tsp curry powder; 1/2 tsp chilli flakes; 1 tsp sugar
1 tsp vinegar or lemon juice; salt; black pepper

METHOD
1. Medium heat: fry garlic in oil 1 minute, pale gold.
2. Add curry powder and chilli; stir 30 seconds until toasted.
3. Add lentils, water, stock. Boil, simmer 10 minutes, lid ajar,
   stirring twice, until lentils collapse.
4. Stir in coconut milk and sugar; simmer 2 minutes, no hard boil.
5. Off heat: vinegar, 1/2 tsp salt, plenty of pepper. Taste,
   re-salt if flat, eat straight from the pot.

PRO TIP
Coconut mutes salt and heat: season in the pot, then again at the
table. Vinegar last, off heat, or its brightness cooks away.
"""


def main() -> None:
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = os.path.join(os.getcwd(), "output")
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(CARD)


if __name__ == "__main__":
    main()
