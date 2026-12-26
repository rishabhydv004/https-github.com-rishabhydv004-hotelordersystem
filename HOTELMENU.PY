menu = {
    "pizza": 70,
    "burger": 50,
    "sandwich": 40,
    "coffee": 30,
    "tea": 20
}
print ("Welcome to our Hotel ")
for item, price in menu.items():
    print(f"{item}: Rs.{price}")
    order_total = 0
    item_1 = input("Enter the item you want to order: ").lower()
    if item_1 in menu:
        print(f"You have ordered {item_1}.")
    else:
        print("Sorry, we don't have that item on the menu.")
        another_order = input("Do you want to order another item? (yes/no): ").lower()
        if another_order == "yes":
            item_2 = input("Enter the item you want to order: ").lower()
            if item_2 in menu:
                order_total += menu[item_2]
                print(f"Your order total is: Rs.{order_total}")