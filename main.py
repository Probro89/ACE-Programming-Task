class Item:
    def __init__(self, name, price, stock):
        self.name = name
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"{self.name} - ₹{self.price} (Stock: {self.stock})"


class VendingMachine:
    def __init__(self):
        self.inventory = {
            1: Item("Coke", 40, 5),
            2: Item("Chips", 20, 10),
            3: Item("Water", 15, 8),
            4: Item("Juice", 30, 6)
        }
        self.cart = []
        self.total_cost = 0
        self.inserted_money = 0

    def show_items(self):
        print("\nAvailable Items:")
        for idx, item in self.inventory.items():
            print(f"{idx}. {item}")

    def add_to_cart(self, item_index):
        if item_index not in self.inventory:
            print("❌ Invalid item selection.")
            return
        item = self.inventory[item_index]
        if item.stock <= 0:
            print("❌ Item out of stock!")
            return
        self.cart.append(item)
        item.stock -= 1
        self.total_cost += item.price
        print(f"✅ {item.name} added to cart. Current total: ₹{self.total_cost}")

    def insert_money(self, amount):
        if amount <= 0:
            print("❌ Please insert a valid amount.")
            return
        self.inserted_money += amount
        print(f"💰 Total inserted: ₹{self.inserted_money}")

    def checkout(self):
        if self.inserted_money < self.total_cost:
            print(f"⚠️ Insufficient balance. Need ₹{self.total_cost - self.inserted_money} more.")
            return False

        change = self.inserted_money - self.total_cost
        print("\n🎉 Dispensing items:")
        for item in self.cart:
            print(f"- {item.name}")

        print(f"✅ Purchase successful! Change returned: ₹{change}")
        self.cart.clear()
        self.total_cost = 0
        self.inserted_money = 0
        return True


def run_vending_machine():
    vm = VendingMachine()
    while True:
        print("\n--- Virtual Vending Machine ---")
        print("1. View Items")
        print("2. Add Item to Cart")
        print("3. Insert Money")
        print("4. Checkout")
        print("5. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            vm.show_items()
        elif choice == "2":
            try:
                item_index = int(input("Enter item number: "))
                vm.add_to_cart(item_index)
            except ValueError:
                print("❌ Invalid input. Enter a number.")
        elif choice == "3":
            try:
                amount = int(input("Insert money (e.g., 50, 100): "))
                vm.insert_money(amount)
            except ValueError:
                print("❌ Invalid input. Enter a valid amount.")
        elif choice == "4":
            vm.checkout()
        elif choice == "5":
            print("👋 Thank you for using the vending machine!")
            break
        else:
            print("❌ Invalid choice.")


if __name__ == "__main__":
    run_vending_machine()
