# try to make mini resturant 

manu = {
    'Pizza':150,
    'Pasta':120,
    'Burger':150,
    'Salad': 70,
    'Coffee':90,
}
print ("Welcome to Python Restaurant")
print("Pizza:Rs150\n""Pasta:Rs120\n""Burger:150\n""salad:70\n""Coffee:90")
order_total=0
item_1=input("Enter the name of item you want to order=")
if item_1 in manu:
    order_total+=manu[item_1]
    print(f"Your item {item_1} has been added to your order")
else:
    print(f"ordered item{item_1}is not avaiable yet")
another_order = input("Do you want to another item?(yes/No)")
if(another_order=="yes"):
    item_2= input("Enter the name of second item=")
    if item_2 in manu:
        order_total+=manu[item_2]
        print(f"Item {item_2}  has been added to order ")
    else:
        print(f"Item {item_2}is not avaialable!!")
print(f"The total ammount of item to pay is {order_total}")   