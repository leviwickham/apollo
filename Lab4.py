# Lab4.py
# making change using while statement

while True:
    starting_amount=float(input("Enter the amount of money you have: "))
    candy_price=float(input("Enter candy price: "))
    change=starting_amount-candy_price   
    
    cents=round(change * 100)
    dollars=cents // 100
    cents=cents % 100

    quarters=cents // 25
    cents=cents % 25

    dimes=cents // 10
    cents=cents % 10

    nickels=cents // 5
    cents=cents % 5

    pennies=cents

    if change < 0:
        print("You do not have enough money to buy the candy.")
    else:
        print("Your change is: $",round(change, 2))
        print("Dollars:", dollars)
        print("Quarters:", quarters)
        print("Dimes:", dimes)
        print("Nickels:", nickels)
        print("Pennies:", pennies)
        answer=input("Would you like to make another purchase? (y/n) ")
        if answer == "y":
            continue
        else:
            break
