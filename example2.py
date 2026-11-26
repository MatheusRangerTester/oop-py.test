class Car:
    def __init__(self, make, model, price, color, location, listed_by):
        self.make = make
        self.model = model
        self.price = price
        self.color = color
        self.location = location
        self.listed_by = listed_by  # Stores the Owner or Client object

    def __str__(self):
        return (
            f"{self.make} {self.model} | "
            f"Color: {self.color} | "
            f"Price: ${self.price:,.2f} | "
            f"Location: {self.location} | "
            f"Added by: {self.listed_by.name} ({self.listed_by.role})"
        )


class User:
    def __init__(self, name, role):
        self.name = name
        self.role = role

    def add_car(self, dealership, make, model, price, color, location):
        new_car = Car(make, model, price, color, location, self)
        dealership.register_car(new_car)


class Owner(User):
    def __init__(self, name):
        super().__init__(name, role="Owner")


class Client(User):
    def __init__(self, name):
        super().__init__(name, role="Client")


class Dealership:
    def __init__(self):
        self.cars = []

    def register_car(self, car):
        self.cars.append(car)

    def list_all_cars(self):
        print("--- All Listed Cars ---")
        for car in self.cars:
            print(car)


# --- Example Usage ---
platform = Dealership()

# Create users
owner1 = Owner("Alice")
client1 = Client("Bob")
client2 = Client("Charlie")

# Owners and clients insert cars
owner1.add_car(platform, "Toyota", "Corolla", 22000, "Silver", "New York")
client1.add_car(platform, "Honda", "Civic", 19500, "Black", "Chicago")
client2.add_car(platform, "Ford", "Mustang", 35000, "Red", "Miami")

# List all inserted cars
platform.list_all_cars()
