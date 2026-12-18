empty_tuple = ()
empty_tuple1 = tuple()

parents = ('Cuong', 'Huong')
lover = ('Amelia','Tuan')
family1 = parents + lover
family = list(family1)
family.append('Khoa')
members = len(family)
print(f'There are {members} people in the family {family}')
print(family.count('Amelia'))


fruits = ('Mango','Apple', 'Strawberry')
vegetables = ('Potato', 'Spinach')
animals = ('Cat', 'Dog', 'Hamster')
food_stuff_tp = fruits + vegetables  + animals
print(food_stuff_tp)
list(food_stuff_tp)
print(food_stuff_tp[3:5])
print(food_stuff_tp[:3])
print(food_stuff_tp[:-3])
del food_stuff_tp

nordic_countries = ('Denmark', 'Finland','Iceland', 'Norway', 'Sweden')
print('Estonia' in nordic_countries)
print('Iceland' in nordic_countries)
