sp=int(input("Enter selling price:"))
cp=int(input("Enter cost price:"))
if sp>cp:
    profit=sp-cp
    print("Profit:",profit)
else:
    loss=cp-sp
    print("Loss:",loss)
