from prints import show_cards

def plyer_turn(plyer_cards, cards):
    flag = True
    while flag:
        show_cards("plyer", plyer_cards, calculate_sum(plyer_cards))
        if calculate_sum(plyer_cards) >= 21:
            return "check"
        if not want_to_draw():
            flag = False
        else:
            rm_card = cards.pop()
            print(f'You drew: {rm_card}')
            plyer_cards.append(rm_card)
            
    
def computer_turn(computer_cards, plyer_cards, cards):
    flag = True
    while flag:
        show_cards("computer", computer_cards, calculate_sum(computer_cards))
        if calculate_sum(computer_cards) > 17:
            flag = False
        else:
            rm_card = cards.pop()
            print(f'Computer drew: {rm_card}')
            computer_cards.append(rm_card)                                 

def calculate_sum(current_plyer_cards: list) -> int:
    if not 'A' in current_plyer_cards:
        return sum(current_plyer_cards)
    sum_cards = sum([i for i in current_plyer_cards if i != 'A'])
    if sum_cards + 11 <= 21:
        return sum_cards + 11
    
    return sum_cards + 1
    
    
    
def want_to_draw():
    flag = True
    while flag:
        choose = input("Draw or stand? [d/s]:").strip().upper()
        if choose == "D":
            return True
        if choose == "S":
            return False
        
def check_equals_twenty_one(current_plyer_cards: list) -> bool :
    return calculate_sum(current_plyer_cards) == 21

def check_winner(plyers_cards: list, computer_cards: list) -> str :
    return "Plyer" if calculate_sum(plyers_cards) > calculate_sum(computer_cards) else "Computer" if calculate_sum(plyers_cards) < calculate_sum(computer_cards) else "Draw"