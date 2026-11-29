def show_cards(t: str,current_plyer_cards: list, sum_cards: int):
    print(f'{t.title()} hand: ',*current_plyer_cards,f' | Total: {sum_cards}')
    
def print_winner(winner: str, sum_plyer_cards, sum_computer_cards):
    print(f'''Final score: You {sum_plyer_cards} | Computer {sum_computer_cards} 
{winner} win!''')