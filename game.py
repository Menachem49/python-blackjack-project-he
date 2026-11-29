from turn import plyer_turn , computer_turn, calculate_sum, check_winner
from crud import create_cards
from prints import print_winner


def play_game():
    cards = create_cards() 
    plyers_cards = [cards.pop(0), cards.pop(1)]
    computer_cards = [cards.pop(0), cards.pop(1)]
    print('=== Blackjack ===')
    res = plyer_turn(plyers_cards, cards) 
    if res:
        if calculate_sum(plyers_cards) > 21:
            result = "Computer"
        else:
            result = check_winner(plyers_cards, computer_cards)
        print_winner(result, calculate_sum(plyers_cards), calculate_sum(computer_cards)) 
        return
    print("Computer's turn")
    computer_turn(computer_cards, plyers_cards, cards)
    if calculate_sum(computer_cards) > 21:
        print_winner("Plyer", calculate_sum(plyers_cards), calculate_sum(computer_cards))
    else:
        result = check_winner(plyers_cards, computer_cards)
        print_winner(result, calculate_sum(plyers_cards), calculate_sum(computer_cards))
    
if __name__ == "__main__":
    play_game()
    
    