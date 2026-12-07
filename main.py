from pathlib import Path

TEXT = 'Nasi Goreng Kampung with Ayam Suwir, Telur, Sayur, and Sambal Terasi\n\nServings: 2\nPrep time: 15 minutes\nCook time: 20 minutes\n\nThe wok hisses, garlic turns golden, and the smell of shrimp paste, sweet soy, and charred rice fills the kitchen before the first bite is even served.\n\nIngredients:\n- 400 g cold cooked white rice, day-old if possible\n- 200 g cooked chicken breast, shredded\n- 2 large eggs\n- 100 g cabbage, thinly sliced\n- 1 medium carrot, 80 g, cut into thin matchsticks\n- 3 cloves garlic, finely chopped\n- 2 shallots, thinly sliced\n- 2 red chillies, sliced, seeds removed if you prefer less heat\n- 2 tablespoons sweet soy sauce (kecap manis)\n- 1 tablespoon soy sauce\n- 1 teaspoon shrimp paste (terasi), toasted\n- 1/2 teaspoon salt\n- 1/4 teaspoon ground white pepper\n- 3 tablespoons cooking oil\n- 2 spring onions, sliced, for serving\n- 1 tomato, sliced, for serving\n- 1 cucumber, sliced, for serving\n\nFor the sambal terasi:\n- 5 red chillies\n- 2 cloves garlic\n- 1 teaspoon toasted shrimp paste\n- 1/2 teaspoon salt\n- 1 teaspoon lime juice\n\nSteps:\n1. Pound the sambal ingredients, except the lime juice, in a mortar until coarse, stir in the lime juice, and set aside.\n2. Heat 1 tablespoon of oil in a wok over medium-high heat, scramble the eggs until just set, remove them, and set aside.\n3. Heat the remaining 2 tablespoons of oil in the same wok, fry the garlic and shallots for 1 minute until fragrant and golden at the edges.\n4. Add the chillies, shrimp paste, cabbage, and carrot, and stir-fry for 2 minutes until the vegetables are bright and just tender.\n5. Add the shredded chicken and cold rice, and stir-fry for 3 minutes, breaking up any clumps, until the rice is hot through.\n6. Pour in the sweet soy sauce and soy sauce, add the salt and white pepper, and stir-fry for 2 more minutes until every grain is glossy and lightly smoky.\n7. Return the scrambled egg to the wok, toss once to combine, and taste for salt.\n8. Remove from the heat and serve immediately.\n\nServing note: Serve hot on warm plates with the rice mounded in the centre, the tomato and cucumber at the side, spring onions scattered on top, and a spoonful of sambal terasi beside it. The plate should be eaten at once, while the rice is still steaming, the egg is soft, and the sambal is bright and fiery against the sweet, savoury rice.'

def main():
    for out in [Path("/output/entry.txt"), Path("output/entry.txt")]:
        try:
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(TEXT, encoding="utf-8")
        except OSError:
            continue

if __name__ == "__main__":
    main()
