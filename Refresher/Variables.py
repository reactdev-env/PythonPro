money=50
item=15
tax= .03

money_left = money - item - (item * tax)
print(money_left)
print("I have $" + str(money_left) + " left after buying the item and paying tax.")