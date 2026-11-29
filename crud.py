import random

def create_cards():
    cards = []
    for _ in range(4):
        for i in  range(1,14):
            if i == 1: cards.append("A")
            elif i > 10: cards.append(10)
            else: cards.append(i)    
    mix_card(cards)
    return cards

def mix_card(card : list):
    for _ in range(50):
        card.append(card.pop(random.randint(0,51)))
    
print(create_cards())