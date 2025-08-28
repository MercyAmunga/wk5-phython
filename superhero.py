class Superhero:
    mentalpowers = "telepathy"  # Attribute

    # Method
    def problem_solving(powers):
        print("The superhero is solving a problem 🦸")

# Creating an object
my_hero = Superhero()
print(my_hero.mentalpowers)
my_hero.problem_solving()

class superhero2:
    def __init__(self, name, powers):
        self.name = name    # Instance variable
        self.powers = powers       # Instance variable
       

# Creating objects with unique attributes
my_hero = superhero2("superman", "fly")
my_hero2 = superhero2("batman", "strength")

print(my_hero.name)   # Output: superman
print(my_hero2.powers)  # Output: strength


class Heroes:
    def __init__(self, powers):
        self.powers = powers

# Creating an object of Heroes
my_heroes = Heroes(5)
print(my_heroes.powers)  # Output: 5


class superhero:
    def use_power (self):
        return "using power"
 
class hero:
    def use_power (self):
        return "soars through the skies "

# Polymorphism in action
for superhero in [hero(), hero()]:
    print(superhero.use_power())