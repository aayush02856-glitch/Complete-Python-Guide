# Inventory Manager !

'''
Store each item's quantity and price.
Support selling an item, restocking it, listing items with fewer than five
units and computing the total stock value.
'''
'''
NOTE : Your logic and my logic can be different.
       If the code works properly at required Conditions then it is correct.
'''

# Tip : First make logic then focus on presentation

# Menu Function
def show_menu() -> None :
    print("=========== Inventory Manager ==========")
    print("1 : Add an item\n2 : Sell an item\n3 : Restock an item\n4 : Total Stock Value \n5 : Exit")
    print("-"*40)


# Add Function
def add_item(inventory) -> None :
    while True :
        print("-"*40)
        item_name = input("Item Name     : ").lower()

        if item_name == 'done':
            break
        elif item_name in inventory.keys():
            print("NOTE : This item is already in Inventory !")
        else :

            try :
                item_quantity = int(input("Item Quantity : "))
                item_price    = int(input("Item Price    : "))
            except ValueError :
                print("Invalid !")
            else:
                inventory[item_name] = {"Quantity" : item_quantity , "Price" : item_price}
                print("-"*40)
                print("Item Added !")
                print("-"*40)


# Sell Function
def sell_item(inventory) -> None :
    while True :
        print("-"*40)
        item_name = input("Item Name     : ").lower()

        if  item_name == 'done':
            break
        elif item_name in inventory.keys():

            try :
                item_quantity = int(input("Item Quantity : "))
            except ValueError :
                print("Invalid !")
            else :

                if item_quantity <= inventory[item_name]["Quantity"]:
                    inventory[item_name]["Quantity"] -= item_quantity
                    print("-"*40)
                    print("Item Sold !          ( 'Done' for exit )")
                    print("-"*40)
                else :
                    print("NOTE : Insufficient Quantity of this item in Inventory !")
                    print("NOTE : Current Quantity of this item : ", inventory[item_name]["Quantity"])
        else :
            print("NOTE :There is no item of this name in Inventory !")


# Restock Function
def restock_item(inventory):
    while True :
        print("-"*40)
        item_name = input("Item Name     : ").lower()

        if  item_name == 'done':
            break
        elif item_name in inventory.keys():

            try :
                item_quantity = int(input("Item Quantity : "))
            except ValueError :
                print("Invalid !")
            else :

                item_price    = input("Item Price ( Update ) : ").strip()
                if item_price != "" :
                    try :
                        item_price = int(item_price)
                    except ValueError:
                        print("Invalid !")
                    else :
                        inventory[item_name]["Price"] = item_price
                inventory[item_name]["Quantity"] += item_quantity
                print("-"*40)
                print("Item Restocket !     ( 'Done' for exit )")
                print("-"*40)
                print("NOTE : Current Quantity of this item : ", inventory[item_name]["Quantity"])
        else :
            print("NOTE : There is no item of this name in Inventory !")


# Stock Function 
def total_stock_value(inventory):
    total_stock_value = 0
    print("-"*40)
    print(f"{'Item':<10}{'Quantity':<10}{'Price':<10}{'Stock Value'}")

    for item in inventory.keys():
        stock_value = inventory[item]["Quantity"] * inventory[item]["Price"]
        print(f"{item:<10}{inventory[item]["Quantity"]:<10}{inventory[item]["Price"]:<10}{stock_value}")
        total_stock_value += stock_value

    print("-"*40)
    print("Total Stock Value : ",total_stock_value)
    print("-"*40)
    print("Items with fewer than five units : ")

    for item in inventory.keys():
        if inventory[item]["Quantity"] < 5 :
            print(f"{item:<10}{inventory[item]["Quantity"]:<10}{inventory[item]["Price"]:<10}{stock_value}")


# Main Function        
def main(inventary):
    while True :
        show_menu()

        try :
            option_number = int(input("Select an option : "))
        except ValueError :
            print("Invalid !")
        else :

            if option_number == 1:
                add_item(inventary)
            elif option_number == 2:
                sell_item(inventary)
            elif option_number == 3:
                restock_item(inventary)
            elif option_number == 4:
                total_stock_value(inventory)
            elif option_number == 5:
                print("-"*40)
                print("Thank You !")
                break
            else :
                print("Invalid Command !")


inventory = {}
main(inventory)    # Main Function Call