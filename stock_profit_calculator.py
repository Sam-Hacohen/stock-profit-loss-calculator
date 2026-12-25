while True:
    print("stock name?")
    stock = input()

    if stock.isalpha():
        break
    else:
        print("Error: enter letters only")

while True:
    print("Long or short position?")
    position = input().lower()

    if position == "long" or position == "short":
        break
    else:
        print("Error: enter long or short")

while True:
    try:
        if position == "long":
            print("amount invested?")
        else:
            print("amount sold?")

        capital = float(input())

        if capital > 0:
            break
        else:
            print("Error: enter a positive number")

    except ValueError:
        print("Error: enter a number")

while True:
    try:
        print("starting price?")
        starting_price = float(input())

        if starting_price > 0:
            break
        else:
            print("Error: enter a positive number")

    except ValueError:
        print("Error: enter a number")


while True:
    try:
        print("exit price?")
        new_price = float(input())

        if new_price > 0:
            break
        else:
            print("Error: enter a positive number")

    except ValueError:
        print("Error: enter a number")


amount = capital / starting_price
print(f"{amount:.2f} shares")

difference = new_price - starting_price
print(f"${difference:.2f} difference in price")

profit = difference * amount

if profit > 0:
    print(f"${profit:.2f} profit")
elif profit < 0:
    print(f"${abs(profit):.2f} loss")
else:
    print("break even")

percentage_return = (profit / capital) * 100
print(f"{percentage_return:.2f}% return")
difference = new_price - starting_price
print(f"${difference:.2f} difference in price")

profit = difference * amount
if profit > 0:
    print(f"${profit:.2f} profit")
elif profit < 0:
    print(f"${profit:.2f} loss")
else:
    print("break even")

percentage_return = (profit/capital) * 100
print(f"{percentage_return:.2f}% return")
