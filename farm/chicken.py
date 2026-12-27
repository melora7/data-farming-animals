"""Module for the Chicken class."""

from farm.animal import Animal


class Chicken(Animal):
    """Represents a chicken."""

    def __init__(self, gender):
        """Initialize a chicken with its gender."""
        super().__init__()
        self.gender = gender
        self.eggs = 0

    def talk(self):
        """Return the sound made by a chicken."""
        if self.gender == "female":
            return "cluck cluck"
        return "cock-a-doodle-doo"

    def feed(self):
        """Increase energy and produce eggs if the chicken is female."""
        super().feed()
        if self.gender == "female":
            self.eggs += 2
