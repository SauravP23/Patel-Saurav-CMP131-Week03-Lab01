# Week 3 Assignment 2
# Displays a fictional character profile and a favorite quote

# Character information stored in variables
name = "Captain Nova Reyes"
age = 34
occupation = "Starship Pilot"
home_planet = "Kepler-22b"
fun_fact = "Has visited 47 different planets"

# Favorite quote and its author
quote = "Don't count the days, make the days count."
author = "Muhammad Ali"

# Display the character profile
print("=" * 40)
print(f"{'CHARACTER PROFILE':^40}")
print("=" * 40)
print(f"Name:\t\t{name}")
print(f"Age:\t\t{age}")
print(f"Occupation:\t{occupation}")
print(f"Home Planet:\t{home_planet}")
print(f"Fun Fact:\t{fun_fact}")
print("=" * 40)

# Display the favorite quote
print("\nFavorite Quote:")
print('"' + quote + '"')
print(f"{'- ' + author:>40}")