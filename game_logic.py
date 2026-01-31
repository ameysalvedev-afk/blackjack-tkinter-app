import random
from art import logo

def deal_card():
    cards = [11,2,3,4,5,6,7,8,9,10,10,10,10]
    card = random.choice(cards)
    return card

def calculate_score(cards):
    if sum(cards) == 21 and len(cards) == 2:
        return 0
    if 11 in cards and sum(cards)<21:
       cards.remove(11)
       cards.append(1)
    return sum(cards)

def compare(your_score, computer_score):
    if your_score == computer_score:
        return "draw"
    elif computer_score ==0 :
        return "Lose , opponent has blackjack"
    elif your_score == 0:
        return "win with a blackjack"
    elif your_score > 21:
        return "you went over . You lose"
    elif computer_score > 21:
        return "opponent went over . You win"
    elif your_score>computer_score:
        return "you win"
    else:
        return "you lose"

def play():
    your_cards = []
    computer_cards = []
    your_score = 0
    computer_score = 0
    is_game_over = False
    print(logo)

    for _ in range(2):
        your_cards.append(deal_card())
        computer_cards.append(deal_card())

    while not is_game_over:
        your_score = calculate_score(your_cards)
        computer_score = calculate_score(computer_cards)
        print(f"your cards {your_cards}, current score {your_score} ")
        print(f"computer cards {computer_cards} and  current score {computer_score}")

        if your_score == 0 or computer_score == 0 or your_score > 21:
            is_game_over = True
        else:
            user_should_deal = input("do you want to deal another card ? [y/n]")
            if user_should_deal == "y":
                your_cards.append(deal_card())
                computer_cards.append(deal_card())
            else:
                is_game_over = True

    while your_score !=0 and computer_score<17 :
        computer_cards.append(deal_card())
        computer_score = calculate_score(computer_cards)
        print(f"your cards {your_cards} , current score {your_score}")
        print(f"computer cards {computer_cards} and  current score {computer_score}")
        print(compare(your_score, computer_score))

while input("do you want to play ? [y/n]") == "y":
    print("\n"*100)
    play()








