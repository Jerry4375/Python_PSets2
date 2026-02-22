cost=50
while cost>0:
    print("Amount Due:",cost)
    coin=int(input("Insert Coin:"))
    cost=cost-coin
print("Change Owed",-1*cost)
