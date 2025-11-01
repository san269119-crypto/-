import random

class Card:
    """Represents a single playing card."""
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f'{self.rank} of {self.suit}'

    def get_value(self):
        """Gets the Baccarat value of the card."""
        if self.rank in ['10', 'Jack', 'Queen', 'King']:
            return 0
        elif self.rank == 'Ace':
            return 1
        else:
            return int(self.rank)

class Deck:
    """Represents the shoe of cards, typically 6-8 decks."""
    def __init__(self, num_decks=8):
        self.cards = []
        self.suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
        self.ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'Jack', 'Queen', 'King', 'Ace']
        for _ in range(num_decks):
            for suit in self.suits:
                for rank in self.ranks:
                    self.cards.append(Card(suit, rank))
        self.shuffle()

    def shuffle(self):
        """Shuffles the deck."""
        random.shuffle(self.cards)

    def deal(self):
        """Deals one card from the top of the deck."""
        if len(self.cards) > 0:
            return self.cards.pop()
        else:
            return None

class BaccaratGame:
    """Manages the logic of a single Baccarat game round."""
    def __init__(self):
        self.deck = Deck()
        self.player_hand = []
        self.banker_hand = []
        self.winner = None

    def get_hand_value(self, hand):
        """Calculates the total value of a hand."""
        value = sum(card.get_value() for card in hand)
        return value % 10

    def play_round(self):
        """Plays a single round of Baccarat and returns the winner."""
        # 1. Initial deal
        self.player_hand = [self.deck.deal(), self.deck.deal()]
        self.banker_hand = [self.deck.deal(), self.deck.deal()]

        player_value = self.get_hand_value(self.player_hand)
        banker_value = self.get_hand_value(self.banker_hand)

        print("\n--- Initial Hands ---")
        print(f"Player Hand: {[str(c) for c in self.player_hand]} (Value: {player_value})")
        print(f"Banker Hand: {[str(c) for c in self.banker_hand]} (Value: {banker_value})")

        # 2. Check for natural win
        if player_value >= 8 or banker_value >= 8:
            print("\nNatural win!")
            self._determine_winner()
            return self.winner

        # 3. Player's turn
        player_drew_card = None
        if player_value <= 5:
            player_third_card = self.deck.deal()
            self.player_hand.append(player_third_card)
            player_drew_card = player_third_card
            player_value = self.get_hand_value(self.player_hand)
            print(f"\nPlayer draws a third card: {player_third_card} (New Value: {player_value})")

        # 4. Banker's turn - CORRECTED LOGIC
        banker_draws = False
        banker_value_before_draw = self.get_hand_value(self.banker_hand)

        # Case 1: Player stands pat (did not draw a third card)
        if player_drew_card is None:
            if banker_value_before_draw <= 5:
                banker_draws = True
        # Case 2: Player drew a third card, Banker's draw depends on Player's third card
        else:
            player_third_card_value = player_drew_card.get_value()
            if banker_value_before_draw <= 2:
                banker_draws = True
            elif banker_value_before_draw == 3 and player_third_card_value != 8:
                banker_draws = True
            elif banker_value_before_draw == 4 and player_third_card_value in range(2, 8):
                banker_draws = True
            elif banker_value_before_draw == 5 and player_third_card_value in range(4, 8):
                banker_draws = True
            elif banker_value_before_draw == 6 and player_third_card_value in range(6, 8):
                banker_draws = True

        if banker_draws:
            banker_third_card = self.deck.deal()
            self.banker_hand.append(banker_third_card)
            print(f"Banker draws a third card: {banker_third_card}")

        # 5. Determine the winner
        self._determine_winner()
        return self.winner

    def _determine_winner(self):
        """Compares hands, declares the winner, and sets the winner attribute."""
        player_value = self.get_hand_value(self.player_hand)
        banker_value = self.get_hand_value(self.banker_hand)

        print("\n--- Final Results ---")
        print(f"Player Hand: {[str(c) for c in self.player_hand]} (Final Value: {player_value})")
        print(f"Banker Hand: {[str(c) for c in self.banker_hand]} (Final Value: {banker_value})")

        if player_value > banker_value:
            self.winner = "Player"
            print("\nPlayer wins!")
        elif banker_value > player_value:
            self.winner = "Banker"
            print("\nBanker wins!")
        else:
            self.winner = "Tie"
            print("\nIt's a Tie!")

def main():
    """Main function to run the Baccarat game with user interaction."""
    while True:
        print("=============================")
        print("Welcome to Command-Line Baccarat!")

        bet = ""
        while bet not in ['player', 'banker', 'tie']:
            bet = input("Place your bet (Player, Banker, or Tie): ").lower()

        game = BaccaratGame()
        result = game.play_round()

        print(f"\nThe winning hand is: {result}")
        if result.lower() == bet:
            print("Congratulations, you won!")
        else:
            print("Sorry, you lost this round.")

        play_again = input("\nPlay another round? (yes/no): ").lower()
        if play_again != 'yes':
            print("Thanks for playing!")
            break

if __name__ == '__main__':
    main()
