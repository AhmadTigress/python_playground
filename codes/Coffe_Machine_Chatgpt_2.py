import datetime

class CoffeeMachine:
    def __init__(self):
        # Ingredient levels (in ml or grams)
        self.water_level = 1000  # in ml
        self.coffee_beans = 500  # in grams
        self.milk_level = 500    # in ml
        self.usage_count = 0     # Count number of uses before cleaning
        self.user_log = []       # Keep track of all users and their orders

        # Costs of coffee types
        self.coffee_costs = {
            "espresso": 2.5,
            "americano": 3.0,
            "latte": 3.5
        }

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

    def brew_coffee(self, user_name, coffee_type, strength, milk, sugar, temperature):
        """Simulate brewing coffee based on user's preferences."""
        print(f"Brewing your {coffee_type}...")

        # Water and coffee usage based on drinkk and strength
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

            # Calculate the cost
            cost = self.coffee_costs[coffee_type]

            print(f"{coffee_type.capitalize()} is ready with {strength} strength at {temperature}°C.")
            if milk:
                print("Added milk.")
            if sugar:
                print(f"Added {sugar} teaspoons of sugar.")
            
            print(f"Total Cost: ${cost:.2f}")

            # Log the order
            order_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.log_order(user_name, coffee_type, strength, milk, sugar, temperature, cost, order_time)

            self.usage_count += 1
            self.maintenance_check()
        else:
            print("Please refill ingredients and try again.")

    def log_order(self, user_name, coffee_type, strength, milk, sugar, temperature, cost, order_time):
        """Logs the user's order and preferences."""
        order_details = {
            "user_name": user_name,
            "coffee_type": coffee_type,
            "strength": strength,
            "milk": milk,
            "sugar": sugar,
            "temperature": temperature,
            "cost": cost,
            "order_time": order_time
        }
        self.user_log.append(order_details)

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

    def show_user_log(self):
        """Display all user order logs."""
        print("\n--- User Order Log ---")
        for order in self.user_log:
            print(f"User: {order['user_name']}, Coffee: {order['coffee_type']}, "
                  f"Strength: {order['strength']}, Milk: {order['milk']}, "
                  f"Sugar: {order['sugar']} tsp, Temp: {order['temperature']}°C, "
                  f"Cost: ${order['cost']:.2f}, Ordered at: {order['order_time']}")


# Simulating the coffee machine
def main():
    coffee_machine = CoffeeMachine()

    while True:
        print("\nWelcome to the Advanced Coffee Machine!")
        coffee_machine.display_status()

        user_name = input("Please enter your name: ")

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

        temperature = input("Set the coffee temperature (in °C, e.g., 70): ")
        try:
            temperature = int(temperature)
        except ValueError:
            temperature = 70  # Default to 70°C

        coffee_machine.brew_coffee(user_name, coffee_type, strength, milk, sugar, temperature)

        refill = input("Do you want to refill ingredients? (yes/no): ").lower()
        if refill == 'yes':
            coffee_machine.refill_ingredients()

        show_log = input("Do you want to view the user log? (yes/no): ").lower()
        if show_log == 'yes':
            coffee_machine.show_user_log()


if __name__ == "__main__":
    main()
