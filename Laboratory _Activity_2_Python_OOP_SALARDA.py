class GroceryItem:
    def __init__(self, name, quantity, price):
        self.name = name
        self.quantity = quantity
        self.price = price
        self.purchased = False

    def mark_purchased(self):
        self.purchased = True

    def get_total_price(self):
        return self.quantity * self.price

    def __str__(self):
        status = "✓" if self.purchased else "○"
        return f"{status} {self.name} - Qty: {self.quantity} - ${self.get_total_price():.2f}"


class GroceryList:
    def __init__(self):
        self.items = []

    def add_item(self, name, quantity, price):
        item = GroceryItem(name, quantity, price)
        self.items.append(item)
        print(f"Added '{name}' to the list")

    def remove_item(self, name):
        for item in self.items:
            if item.name.lower() == name.lower():
                self.items.remove(item)
                print(f"Removed '{name}' from the list")
                return
        print(f"'{name}' not found")

    def view_list(self):
        if not self.items:
            print("Your list is empty!")
            return
        print("\n--- Grocery List ---")
        for item in self.items:
            print(item)
        print(f"Total: ${sum(item.get_total_price() for item in self.items if not item.purchased):.2f}\n")

    def mark_purchased(self, name):
        for item in self.items:
            if item.name.lower() == name.lower():
                item.mark_purchased()
                print(f"'{name}' marked as purchased")
                return
        print(f"'{name}' not found")


def main():
    grocery_list = GroceryList()

    while True:
        print("\n1. Add Item")
        print("2. Remove Item")
        print("3. View List")
        print("4. Mark as Purchased")
        print("5. Exit")

        try:
            choice = int(input("\nChoice (1-5): "))

            if choice == 1:
                name = input("Item name: ")
                quantity = float(input("Quantity: "))
                price = float(input("Price: "))
                grocery_list.add_item(name, quantity, price)

            elif choice == 2:
                name = input("Item to remove: ")
                grocery_list.remove_item(name)

            elif choice == 3:
                grocery_list.view_list()

            elif choice == 4:
                name = input("Item to mark purchased: ")
                grocery_list.mark_purchased(name)

            elif choice == 5:
                print("Goodbye!")
                break

            else:
                print("Invalid choice!")

        except ValueError:
            print("Error: Please enter valid input!")
        except Exception as e:
            print(f"Error: {e}")


if __name__ == "__main__":
    main()