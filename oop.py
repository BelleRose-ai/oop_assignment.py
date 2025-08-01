# 1. Create a class representing a Superhero
class Superhero:
    # 3. Use constructors to initialize each object with unique values
    def __init__(self, name, superpower, team):
        self.name = name
        self.superpower = superpower
        self.team = team

    # 2. Add attributes and methods
    def display_info(self):
        """Prints the superhero's information."""
        print(f"Hero Name: {self.name}")
        print(f"Superpower: {self.superpower}")
        print(f"Team: {self.team}")

    def use_power(self):
        """Simulates the hero using their power."""
        print(f"{self.name} uses their power of {self.superpower}!")

# 4. Add an inheritance layer (demonstrates inheritance)
class FlyingHero(Superhero):
    def __init__(self, name, superpower, team, flight_speed):
        # Call the parent class constructor
        super().__init__(name, superpower, team)
        self.flight_speed = flight_speed

    # This method is overridden, demonstrating polymorphism in a way
    def use_power(self):
        """Simulates the hero using their flying power."""
        print(f"{self.name} is flying at a speed of {self.flight_speed} mph!")


# Create instances of the classes
print("--- Assignment 1: Superhero Classes ---")
hero1 = Superhero("Captain Courage", "Super Strength", "Justice Brigade")
hero2 = FlyingHero("Sky Rider", "Flight", "Alpha League", 500)

hero1.display_info()
hero1.use_power()
print("-" * 20)
hero2.display_info()
hero2.use_power()
