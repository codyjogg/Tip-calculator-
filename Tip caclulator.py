bill = int(input("what is the bill amount" ))
tip = int(input("How much would you like to tip? 15%, 20%, 25%?" ))

if tip == 25:
    tip_amount = bill * (tip / 100)
    total = bill + tip_amount
elif tip == 20:
    tip_amount = bill * (tip / 100)
    total = bill + tip_amount
elif tip == 15:
    tip_amount = bill * (tip / 100)
    total = bill + tip_amount
else:
    print("No moneys lol" )

print(f"You tipped {tip} and the total is {total}" )
