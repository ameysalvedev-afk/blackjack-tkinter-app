import tkinter as tk
from tkinter import messagebox
from game_logic import deal_card, calculate_score, compare

class BlackjackApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Blackjack")
        self.root.geometry("400x400")

        self.user_cards = []
        self.dealer_cards = []

        tk.Label(root, text="🃏 Blackjack", font=("Arial", 20, "bold")).pack(pady=10)

        self.user_label = tk.Label(root, text="")
        self.user_label.pack()

        self.dealer_label = tk.Label(root, text="")
        self.dealer_label.pack()

        tk.Button(root, text="Hit", command=self.hit, width=10).pack(pady=5)
        tk.Button(root, text="Stand", command=self.stand, width=10).pack(pady=5)
        tk.Button(root, text="Restart", command=self.start_game, width=10).pack(pady=10)

        self.start_game()

    def start_game(self):
        self.user_cards = [deal_card(), deal_card()]
        self.dealer_cards = [deal_card(), deal_card()]
        self.update_ui()

    def update_ui(self):
        self.user_label.config(
            text=f"Your Cards: {self.user_cards} | Score: {calculate_score(self.user_cards)}"
        )
        self.dealer_label.config(
            text=f"Dealer Card: {self.dealer_cards[0]} , ?"
        )

    def hit(self):
        self.user_cards.append(deal_card())
        if calculate_score(self.user_cards) > 21:
            self.end_game()
        self.update_ui()

    def stand(self):
        while calculate_score(self.dealer_cards) < 17:
            self.dealer_cards.append(deal_card())
        self.end_game()

    def end_game(self):
        user_score = calculate_score(self.user_cards)
        dealer_score = calculate_score(self.dealer_cards)

        self.dealer_label.config(
            text=f"Dealer Cards: {self.dealer_cards} | Score: {dealer_score}"
        )

        messagebox.showinfo(
            "Game Result",
            compare(user_score, dealer_score)
        )
