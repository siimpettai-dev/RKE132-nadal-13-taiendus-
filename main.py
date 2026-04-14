from animal import Animal, Cat, Dog

my_cat = Cat("Fluffy")
my_dog = Dog("Rex")
neighbours_dog = Dog("Chilly")

# Need read panevad kassi tegutsema:
my_cat.cat_sees(my_dog)
my_cat.cat_sees(neighbours_dog)