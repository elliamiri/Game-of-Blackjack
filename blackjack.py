import random

SUITS = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
RANKS = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
VALUES = {'2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8,
          '9': 9, '10': 10, 'J': 10, 'Q': 10, 'K': 10, 'A': 11}


def build_deck():
    deck = [(rank, suit) for suit in SUITS for rank in RANKS]
    random.shuffle(deck)
    return deck


def hand_value(hand):
    value = sum(VALUES[card[0]] for card in hand)
    aces = sum(1 for card in hand if card[0] == 'A')
    while value > 21 and aces:
        value -= 10
        aces -= 1
    return value


def display_hand(hand, label, hide_second=False):
    print(f"\n{label}:")
    for i, (rank, suit) in enumerate(hand):
        if hide_second and i == 1:
            print("  [Hidden]")
        else:
            print(f"  {rank} of {suit}")
    if not hide_second:
        print(f"  Total: {hand_value(hand)}")


def play():
    print("=== Welcome to Blackjack ===\n")
    balance = 100

    while balance > 0:
        print(f"\nBalance: ${balance}")
        try:
            bet = int(input(f"Place your bet (1-{balance}): "))
            if not 1 <= bet <= balance:
                print("Invalid bet.")
                continue
        except ValueError:
            print("Enter a valid number.")
            continue

        deck = build_deck()
        player = [deck.pop(), deck.pop()]
        dealer = [deck.pop(), deck.pop()]

        display_hand(dealer, "Dealer", hide_second=True)
        display_hand(player, "Your hand")

        # Check for player blackjack
        if hand_value(player) == 21:
            display_hand(dealer, "Dealer")
            if hand_value(dealer) == 21:
                print("\nBoth have Blackjack! Push.")
            else:
                print("\nBlackjack! You win 1.5x!")
                balance += int(bet * 1.5)
            continue

        # Player turn
        while hand_value(player) < 21:
            action = input("\nHit or Stand? (h/s): ").strip().lower()
            if action == 'h':
                player.append(deck.pop())
                display_hand(player, "Your hand")
            elif action == 's':
                break
            else:
                print("Enter 'h' or 's'.")

        player_total = hand_value(player)
        if player_total > 21:
            display_hand(dealer, "Dealer")
            print(f"\nBust! You lose ${bet}.")
            balance -= bet
            continue

        # Dealer turn
        display_hand(dealer, "Dealer")
        while hand_value(dealer) < 17:
            print("Dealer hits...")
            dealer.append(deck.pop())
            display_hand(dealer, "Dealer")

        dealer_total = hand_value(dealer)

        # Result
        if dealer_total > 21:
            print(f"\nDealer busts! You win ${bet}!")
            balance += bet
        elif player_total > dealer_total:
            print(f"\nYou win ${bet}!")
            balance += bet
        elif dealer_total > player_total:
            print(f"\nDealer wins. You lose ${bet}.")
            balance -= bet
        else:
            print("\nPush! Bet returned.")

        if balance <= 0:
            print("\nOut of money. Game over!")
            break

        again = input("\nPlay another hand? (y/n): ").strip().lower()
        if again != 'y':
            break

    print(f"\nFinal balance: ${balance}. Thanks for playing!")


if __name__ == '__main__':
    play()
