class CoffeeMachine:
    def __init__(self):
        # Ingredient levels (in ml or grams)
        self.water_level = 1000  # in ml
        self.coffee_beans = 500  # in grams
        self.milk_level = 500    # in ml
        self.usage_count = 0     # Count number of uses before cleaning

    def check_ingredients(self, water_needed, coffee_needed, milk_needed):
        """Check if the machine has enough ingredients for a coffee."""
        if self.water_level < water_needed:
            print("Not enough water. Please refill.")
            return False
        if self.coffee_beans < coffee_needed:
            print("Not enough coffee beans. Please refill.")
            return False
        if self.milk_level < milk_needed:
            print("Not enough milk. Please refill.")
            return False
        return True

    def brew_coffee(self, coffee_type, strength, milk, sugar):
        """Simulate brewing coffee based on user's preferences."""
        print(f"Brewing your {coffee_type}...")

        # Water and coffee usage based on drink and strength
        water_needed = 200
        coffee_needed = 20 if strength == 'normal' else 30
        milk_needed = 0

        if milk:
            milk_needed = 50
        
        # Check if ingredients are available
        if self.check_ingredients(water_needed, coffee_needed, milk_needed):
            # Deduct the used ingredients
            self.water_level -= water_needed
            self.coffee_beans -= coffee_needed
            self.milk_level -= milk_needed

            print(f"{coffee_type.capitalize()} is ready with {strength} strength.")
            if milk:
                print("Added milk.")
            if sugar:
                print(f"Added {sugar} teaspoons of sugar.")
            
            self.usage_count += 1
            self.maintenance_check()
        else:
            print("Please refill ingredients and try again.")

    def refill_ingredients(self):
        """Refill water, coffee beans, and milk."""
        self.water_level = 1000
        self.coffee_beans = 500
        self.milk_level = 500
        print("Ingredients refilled.")

    def maintenance_check(self):
        """Check if the machine needs cleaning after 5 uses."""
        if self.usage_count >= 5:
            print("Maintenance required: Please clean the machine.")
            self.usage_count = 0  # Reset the usage count after cleaning

    def display_status(self):
        """Display current ingredient levels and machine status."""
        print(f"Water Level: {self.water_level} ml")
        print(f"Coffee Beans: {self.coffee_beans} g")
        print(f"Milk Level: {self.milk_level} ml")
        print(f"Usage count before cleaning: {5 - self.usage_count} uses left.")


# Simulating the coffee machine
def main():
    coffee_machine = CoffeeMachine()

    while True:
        print("\nWelcome to the Advanced Coffee Machine!")
        coffee_machine.display_status()

        print("\nChoose a coffee type:")
        print("1. Espresso")
        print("2. Americano")
        print("3. Latte")
        choice = input("Enter choice (1-3) or 'q' to quit: ")

        if choice == 'q':
            print("Turning off the machine. Have a great day!")
            break

        coffee_types = {"1": "espresso", "2": "americano", "3": "latte"}
        coffee_type = coffee_types.get(choice, "espresso")

        strength = input("Choose strength (normal/strong): ").lower()
        if strength not in ["normal", "strong"]:
            strength = "normal"

        milk = input("Do you want milk? (yes/no): ").lower() == 'yes'
        sugar = input("How many teaspoons of sugar? (0 for none): ")

        try:
            sugar = int(sugar)
        except ValueError:
            sugar = 0

        coffee_machine.brew_coffee(coffee_type, strength, milk, sugar)

        refill = input("Do you want to refill ingredients? (yes/no): ").lower()
        if refill == 'yes':
            coffee_machine.refill_ingredients()


if __name__ == "__main__":
    main()
