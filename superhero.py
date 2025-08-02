class Superhero:
    """Base class for all superheroes"""
    
    def __init__(self, name, secret_identity, powers, origin_story):
        self.name = name
        self._secret_identity = secret_identity  # Encapsulated attribute
        self.powers = powers
        self.origin_story = origin_story
        self._health = 100  # Private attribute
    
    def introduce(self):
        """Public method to introduce the hero"""
        print(f"I am {self.name}! {self.origin_story}")
    
    def use_power(self):
        """Abstract method to be implemented by subclasses"""
        raise NotImplementedError("Subclasses must implement this method")
    
    def get_secret_identity(self):
        """Getter for encapsulated attribute"""
        return self._secret_identity
    
    def _take_damage(self, amount):
        """Protected method for internal use"""
        self._health -= amount
        if self._health <= 0:
            print(f"{self.name} has been defeated!")
    
    def __str__(self):
        return f"{self.name} - Powers: {', '.join(self.powers)}"


class FlyingHero(Superhero):
    """Subclass for heroes with flight capability"""
    
    def __init__(self, name, secret_identity, powers, origin_story, max_altitude):
        super().__init__(name, secret_identity, powers + ['Flight'], origin_story)
        self.max_altitude = max_altitude  # in meters
    
    def use_power(self):
        """Polymorphic implementation for flying heroes"""
        print(f"{self.name} soars through the air at {self.max_altitude}m!")
    
    def aerial_attack(self):
        print(f"{self.name} performs a devastating aerial attack!")
        self._take_damage(10)  # Using protected method from parent


class TechHero(Superhero):
    """Subclass for tech-based heroes"""
    
    def __init__(self, name, secret_identity, powers, origin_story, gadgets):
        super().__init__(name, secret_identity, powers + ['Tech Mastery'], origin_story)
        self.gadgets = gadgets
    
    def use_power(self):
        """Polymorphic implementation for tech heroes"""
        print(f"{self.name} deploys {self.gadgets[0]}!")
    
    def invent_gadget(self, new_gadget):
        print(f"{self.name} has invented a new gadget: {new_gadget}!")
        self.gadgets.append(new_gadget)


# Example usage
if __name__ == "__main__":
    # Create instances
    superman = FlyingHero(
        name="Superman",
        secret_identity="Clark Kent",
        powers=["Super Strength", "Heat Vision", "X-Ray Vision"],
        origin_story="Last son of Krypton",
        max_altitude=20000
    )
    
    iron_man = TechHero(
        name="Iron Man",
        secret_identity="Tony Stark",
        powers=["Genius Intelligence", "Powered Armor"],
        origin_story="Armor-clad industrialist",
        gadgets=["Repulsor Beams", "Unibeam", "Jarvis AI"]
    )
    
    # Demonstrate polymorphism
    heroes = [superman, iron_man]
    for hero in heroes:
        hero.introduce()
        hero.use_power()  # Same method, different behavior
    
    # Demonstrate encapsulation
    print(f"\nSuperman's secret identity: {superman.get_secret_identity()}")
    
    # Demonstrate inheritance
    superman.aerial_attack()
    iron_man.invent_gadget("Nano-tech Armor")
    
    # Show string representation
    print(f"\n{superman}")
    print(f"{iron_man}")
