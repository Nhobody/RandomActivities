import random



def spin_row():
    symbols = ['🍎','🍉','🍒','🛎️','⭐']
    return[random.choice(symbols) for symbol in range(3)]

def printRow(row):
    print("========================")
    print(" | ".join(row))
    print("========================")
    

def payout(row,bet):
    if row[0] == row[1] == row[2]:
        if row[0] == "🍒":
            return bet * 3
        elif row[0] == "🍉":
            return bet * 4
        elif row[0] == "🍎":
            return bet * 5
        elif row[0]=="⭐":
            return bet * 6
    else:
        return 0
    




def main():
    balance = 100

    print("========================")
    print("Welcome to slot machine")
    print("Symbols: 🍎 🍉 🍒 🛎️ ⭐")
    print("========================")

    while balance > 0:
        print(f"Current Balance: ${balance}")
        bet = input("Place your bet amount: ")

        if not bet.isdigit():
            print("Please Enter a valid number")
            continue
        bet = int(bet)

        if bet > balance:
            print("insuffiecient funds")
            continue

        if bet <= 0:
            print("Bet must be greater than 0")
            continue
        balance -= bet

        row = spin_row()
        print("Spinning....\n")
        print(row)

        checkout= payout(row,bet)

        if checkout > 0:
            print(f"You won ${checkout}")
        else:
            print("You lost this round")

        balance += checkout
        
        game = True
        

        while game:
            playAgain = input("Do you wanna play again? (Y/N)").lower()
            if  playAgain.isdigit():
               print("Enter \"y\" for yes and \"n\" for no")
               break
            else:
                if playAgain != 'y':        
                    continue
                else:
                    game = False


            

      
    print("==========================================")
    print(f"Game over Your final balance is {balance}")
    print("==========================================")

if __name__ == "__main__":
    main()
