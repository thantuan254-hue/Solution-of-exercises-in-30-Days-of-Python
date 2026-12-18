age = int(input('Enter your age: '))
if age >= 18:
    print("You're old enough to drive")
else:
    age = 18 - age
    print(f'You need {age} more years to learn to drive')




my_age = 15
your_age = int(input('Enter your age: '))

if your_age > my_age:
    year = your_age - my_age
    print(f" You're {year} older than me.")
elif your_age == my_age:
    print(f" Yo, what's good bro?")
else:
    print('Shut your bitch ass up lil')
               



a = int(input("What's the value of a?"))
b = int(input("What's the value of b?"))

if a > b:
    print('a is greater than b')
elif a == b:
    print('a is equal to b')
else:
    print('a is less than b')



score = int(input("What's your score? "))
if not isinstance(score, int):
    print('enter your grade as a number please')
if score >= 90:
    print('A')
if score >= 80:
    print('B')
if score >= 70:
    print('C')
if score >= 60:
    print('D')
if score < 60:
    print('F')


Autumn = 'september', 'october', 'november', '9', '10','11'
Winter = 'december', 'january', 'february', '12','1', '2'
Spring = 'march', 'april', 'may', '3','4','5'
Summer = 'june', 'july', 'august', '6','7','8'
month = input('What month are you in?')
month = month.lower()
if month in Autumn:
    print("You're in the fall")
elif month in Winter:
    print("You're in the winter")
elif month in Spring:
    print("You're in the spring")
elif month in Summer:
    print("You're in the summer")
else:
    print('Please check what did you type because that is not a month')



fruits = ['banana', 'orange', 'mango', 'lemon']
fruit = input('Enter any fruit please! ').strip()

try:
    float(fruit)
    print("Fuck you nga, don't even try that shit")

except ValueError:
    if fruit in fruits:
        print('Fruit is already exist in the list')
    else:
        fruits.append(fruit)
        print(fruits)


person={
    'first_name': 'Amelia',
    'last_name': 'Nguyen',
    'age': 16,
    'country': 'USA',
    'is_married': False,
    'her_favorite': ['mango', 'calico criters', 'badminton', 'sleep', 'me'],
    'address': {
        'street': 'Babb',
        'zipcode': '60672'
    }
    }
if 'her_favorite' in person:
    print(person['her_favorite'][2:3])
if 'her_favorite' in person:
    if 'me' in person['her_favorite']:
        print('True')
if person['is_married'] == False and person['country'] == 'USA':
    print(person['first_name'] + " " + "lives in the USA and isn't married")
    

    
