class Car:
    def __init__(self, make, model, price, color, location, listed_by):
        self.make = make
        self.model = model
        self.price = price
        self.color = color
        self.location = location
        self.listed_by = listed_by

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
        self.users = {}  # Stores registered users by lowercase name

    def register_user(self, user):
        self.users[user.name.lower()] = user

    def get_user(self, name):
        return self.users.get(name.lower())

    def register_car(self, car):
        self.cars.append(car)

    def list_all_cars(self):
        print("\n--- All Listed Cars ---")
        if not self.cars:
            print("No cars have been listed yet.")
            return
        for car in self.cars:
            print(car)


def main():
    platform = Dealership()

    while True:
        print("\n=== Car Listing System ===")
        print("1. Register Owner or Client")
        print("2. Add a Car")
        print("3. List All Cars")
        print("4. Exit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            role = input("Enter role (owner/client): ").strip().lower()
            name = input("Enter user's name: ").strip()

            if not name:
                print("Name cannot be empty.")
            elif role == "owner":
                platform.register_user(Owner(name))
                print(f"Owner '{name}' registered successfully.")
            elif role == "client":
                platform.register_user(Client(name))
                print(f"Client '{name}' registered successfully.")
            else:
                print("Invalid role. Please type 'owner' or 'client'.")

        elif choice == "2":
            user_name = input("Enter the name of the Owner or Client adding the car: ").strip()
            user = platform.get_user(user_name)

            if not user:
                print(f"User '{user_name}' not found. Please register them first (Option 1).")
                continue

            make = input("Car Make (e.g., Toyota): ").strip()
            model = input("Car Model (e.g., Corolla): ").strip()
            color = input("Color: ").strip()
            location = input("Location: ").strip()

            try:
                price = float(input("Price: ").strip())
            except ValueError:
                print("Invalid price. Please enter a numeric value.")
                continue

            user.add_car(platform, make, model, price, color, location)
            print("Car added successfully!")

        elif choice == "3":
            platform.list_all_cars()

        elif choice == "4":
            print("Exiting program.")
            break

        else:
            print("Invalid option. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
