"""Module for the parent Animal class."""


class Animal:
    """Base class for all animals."""

    def __init__(self):
        """Initialize an animal with zero energy."""
        self.energy = 0

    def feed(self):
        """Increase the animal's energy by one."""
        self.energy += 1
