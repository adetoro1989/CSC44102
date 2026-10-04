import random

def task7():
    cards = list(range(52))
    for i in range(52):
        a = random.randint(0, 51)
        b = random.randint(0, 51)
        cards[a], cards[b] = cards[b], cards[a]
    print(cards)
task7()
