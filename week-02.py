
def show_menu():
    print("\n===== FANTASY ITEM SHOP =====")
    print("1. Buy Sword - 50 gold")
    print("2. Buy Shield - 30 gold")
    print("3. Buy Potion - 10 gold")
    print("4. Buy Armor - 75 gold")
    print("5. Show inventory")
    print("6. Exit shop")
    print("============================")


def show_inventory(inventory):
    print("\n===== INVENTORY =====")

    if len(inventory) == 0:
        print("Your inventory is empty.")
    else:
        for item in inventory:
            print("- " + item)


def can_buy(gold, price):
    if gold >= price:
        return True
    else:
        return False


def buy_item(gold, inventory, item_name, price):
    if can_buy(gold, price):
        gold -= price
        inventory.append(item_name)

        print("You bought a " + item_name + "!")
        print("You now have", gold, "gold.")
    else:
        print("Not enough gold!")
        print("You need", price, "gold.")

    return gold


# Bonus 1: Items verkopen
def sell_item(gold, inventory):
    if len(inventory) == 0:
        print("You have nothing to sell.")
        return gold

    show_inventory(inventory)

    item = input("Which item do you want to sell? ")

    if item in inventory:
        inventory.remove(item)
        gold += 10
        print("You sold", item, "for 10 gold!")
    else:
        print("You don't have this item.")

    return gold


# Bonus 2: Gold verdienen
def work(gold):
    gold += 20
    print("You worked hard and earned 20 gold!")
    print("You now have", gold, "gold.")
    return gold


# Bonus 3: Moeilijkheid kiezen
def choose_difficulty():
    print("\nChoose your difficulty:")
    print("1. Easy (150 gold)")
    print("2. Normal (100 gold)")
    print("3. Hard (50 gold)")

    choice = input("Choose: ")

    if choice == "1":
        return 150
    elif choice == "2":
        return 100
    elif choice == "3":
        return 50
    else:
        print("Invalid choice. Normal difficulty selected.")
        return 100


# Start van het programma
player_gold = choose_difficulty()
inventory = []

running = True

while running:
    print("\nYou have", player_gold, "gold.")

    show_menu()

    choice = input("Choose an option: ")

    match choice:
        case "1":
            player_gold = buy_item(
                player_gold, inventory, "Sword", 50
            )

        case "2":
            player_gold = buy_item(
                player_gold, inventory, "Shield", 30
            )

        case "3":
            player_gold = buy_item(
                player_gold, inventory, "Potion", 10
            )

        case "4":
            player_gold = buy_item(
                player_gold, inventory, "Armor", 75
            )

        case "5":
            show_inventory(inventory)

        case "6":
            print("Thanks for visiting the Fantasy Item Shop!")
            running = False

        case "7":
            player_gold = sell_item(player_gold, inventory)

        case "8":
            player_gold = work(player_gold)

        case _:
            print("Invalid choice. Try again.")
