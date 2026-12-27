"""
Simulate a farm where animals interact and perform actions.

Animals can talk, gain energy by eating, and produce resources.
"""

from farm.cow import Cow
from farm.chicken import Chicken

print("\n\n📝 Üçüncü Gün: Hayvanlar Konuşuyor")

cow = Cow()
female_chicken = Chicken("female")
male_chicken = Chicken("male")

print(f"İnek {cow.talk()} diyor.")
print(f"Dişi tavuk {female_chicken.talk()} diyor.")
print(f"Erkek tavuk {male_chicken.talk()} diyor")

print("\n\n📝 Dördüncü Gün: Hayvanları Besle")

# Put all animals into a list.
animals = [cow, female_chicken, male_chicken]

# Feed every animal.
for animal in animals:
    animal.feed()

# Print the resources produced by each animal.
print(f"The cow produced {cow.milk} liters of milk")
print(f"The female chicken produced {female_chicken.eggs} eggs")
print(f"The male chicken produced {male_chicken.eggs} eggs")
