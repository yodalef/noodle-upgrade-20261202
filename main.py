# Entry for "One Pack, One Seriously Upgraded Bowl" — a make.fun recipe entry.
import os

TEXT = "ONE-PACK MISO-BUTTER RAMEN, UPGRADED. Broth boost: stir 1 tbsp miso, 1 tsp soy sauce, 1/2 tsp sesame oil and the full seasoning packet into 550 ml boiling water. Protein: 1 egg plus 60 g shredded rotisserie chicken. Veg: 40 g frozen corn and 1 spring onion, sliced. Cook the noodles 3 min in the broth; at 2 min, swirl in the egg beaten with 1 tbsp hot broth so it ribbons. Off the heat, melt 10 g butter on top, add chicken, corn, onion and a pinch of chilli flakes. Variation 1 (spicy): swap the miso for 1 tbsp gochujang and add 1/2 tsp vinegar. Variation 2 (garlic): fry 2 minced garlic cloves in the sesame oil for 30 seconds before adding the water. Tips: never boil after the miso goes in or it turns grainy; butter goes on last so it perfumes instead of greasing; eat within 4 minutes, before the noodles drink the broth."
LIMIT = 1000


def entry() -> str:
    text = TEXT.strip()
    assert text, "recipe must not be empty"
    assert len(text) <= LIMIT, "recipe is over the 1000 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
