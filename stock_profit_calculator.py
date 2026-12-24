print("amount invested?")
capital = float(input())

print("starting price?")
starting_price = float(input())

print("exit price?")
new_price = float(input())

amount = capital / starting_price
print(f"{amount:.2f} shares")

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