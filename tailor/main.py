# Define a class named Tailor
class Tailor:

    # Constructor: initializes the attributes when an object is created
    def __init__(self, name, age, machines, orders):
        # Instance attributes (each object has its own values)
        self.name = name
        self.age = age
        self.machines = machines
        self.orders = orders

    # Method to display the tailor's information
    def show_info(self):
        print(f"Tailor Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"Machines: {self.machines}")
        print(f"Orders: {self.orders}")

    # Method to increase the number of sewing machines
    def add_machine(self, number):
        self.machines += number

    # Method to accept a new order
    # Each new order increases the orders count by 1
    def accept_order(self):
        self.orders += 1

    # Method to complete an existing order
    # Check if there are any orders before decreasing the count
    def complete_order(self):
        if self.orders > 0:
            self.orders -= 1
        else:
            print("No orders to complete!")


# Create an object (instance) from the Tailor class
tailor1 = Tailor("Ahmad", 35, 3, 5)

# Display the initial information
tailor1.show_info()


# Change the object's attributes using its methods

# Add 2 sewing machines
tailor1.add_machine(2)

# Accept one new order
tailor1.accept_order()

# Complete one existing order
tailor1.complete_order()


# Display the updated information
print("\nAfter updating:")
tailor1.show_info()