stocks={
    "AAPL":180,
    "TSLA":250,
    "GOOG":150,
    "MSFT":400
}
total=0
with open("portfolio.txt","w") as file:
    pass
for i in range(3):
    stock_name = input("Enter name: ").strip().upper()
    if stock_name in stocks:
        price = stocks[stock_name]
        quantity=int(input("enter  quantity:"))
        investment=price*quantity
        total+=investment
        
        with open("portfolio.txt", "a") as file:
            file.write(f"{stock_name} - {quantity} shares - {price * quantity}\n")
    else:
        print("stock not avaliable") 
print("Total Investment:",total) 

with open("portfolio.txt","r") as file:
    print(file.read()) 

#output   
# Enter name: AAPL
# enter  quantity:5
# Enter name: TSLA
# enter  quantity:2
# Enter name: GOOG
# enter  quantity:3
# Total Investment: 1850
# AAPL - 5 shares - 900
# TSLA - 2 shares - 500
# GOOG - 3 shares - 450