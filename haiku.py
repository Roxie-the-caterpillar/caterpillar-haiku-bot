import random

lines_1 = ["Soft moss in moonlight", "Tiny green segments", "Fireflies drift by"]
lines_2 = ["Sipping sweet Starbucks dew tea", "Dreaming of bright wings", "Flipping star-fries fast"]
lines_3 = ["Wiggle, sleep, repeat.", "Glows the quiet night.", "Butterflies awake."]

def make_haiku():
    return "\n".join([
        random.choice(lines_1),
        random.choice(lines_2),
        random.choice(lines_3),
    ])

if __name__ == "__main__":
    print(make_haiku())