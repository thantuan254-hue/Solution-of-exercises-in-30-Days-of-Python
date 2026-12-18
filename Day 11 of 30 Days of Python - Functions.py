# exercise: Level 1
def add_two_numbers(num1,num2):
    if isinstance(num1,(int,float)):
        pass
    else:
        return'please type in a number'
    if isinstance(num2,(int,float)):
        pass
    else:
        return'please type in a number'
    total = num1+num2
    return total
print(add_two_numbers(5,25))

def area_of_circle(radius,pi=3.14):
    if isinstance(radius,(int,float)):
        pass
    else:
        return'please type in a number'
    area_of_circle = radius*radius*pi
    return area_of_circle
print(area_of_circle(4))

def add_all_nums(*nums):
    total = 0
    for num in nums:
        if not isinstance(num,(int,float)):
            return 'please type in a number'
        total += num
    return total
print(add_all_nums(4,18,5,'hi'))

def convert_celsius_to_fahrenheit(celsius):
    if not isinstance(celsius,(int,float)):
        return'please type in number'
    fahrenheit = celsius*9/5+32
    return fahrenheit
print(convert_celsius_to_fahrenheit(20))

def checked_season(month):
    if not isinstance(month,(int,float)):
        return'please type in your month in whole number'
    if month == 1 or month == 2 or month == 3:
        return"You're in the Spring"
    if month == 4 or month == 5 or month == 6:
        return"You're in the Summer"
    if month == 7 or month == 8 or month == 9:
        return"You're in the Fall"
    if month == 10 or month == 11 or month == 12:
        return"You're in the Winter"
    if month == 0 or month > 12:
        return'Please not playing around'
print(checked_season(10))

def calculate_slope(x1=0,x2=1,y1=0,y2=1):
    slope = (x2-x1)/(y2-y1)
    return slope

print(calculate_slope(1,2,-4,-8))

def solve_quadratic_equation(b,a):
    x = -b / (a*2)
    return x
print(solve_quadratic_equation(-25,5))

def print_list(names):
    for name in names:
        print(name)
names = ['anh','linda','idk']
print(print_list(names))

def reverse_list(List):
    return List [::-1]
print(reverse_list([1,2,3,4,5]))

def capitalize_list(input_list):
    return [item.capitalize() for item in input_list]
input_list = ['anh','linda', 'shii']
print(capitalize_list(input_list))

def add_item(current_item, item_add):
    current_item.append(item_add)
    return current_item
current_item = ['Potato','Tomato','Mango','Milk']
print(add_item(current_item, 'Apple'))

def remove_item(current_items, item_remove):
    current_items.remove(item_remove)
    return current_items
current_items = ['Linda','Anh','Amelia']
print(remove_item(current_items, 'Amelia'))

def sum_of_numbers(n):
    total = 0
    for i in range(n+1):        
        total += i
    return total
print(sum_of_numbers(100))

def sum_of_odds(n):
    total = 0
    for i in range(n+1):
        if i % 2 != 0:
            total += i
    return total
print(sum_of_odds(25))

def sum_of_even(n):
    total_of_even = 0
    for i in range(n+1):
        if i% 2 ==0:
            total_of_even +=i
    return total_of_even
print(sum_of_even(5))

# Exercise: Level 2

def evens_and_odds(count: int):
    total_evens_number = 0
    total_odds_number = 0
    if isinstance(count, bool) or not isinstance(count, int) or count <=0:
        raise ValueError('count must be positive integer and greater than 0')
    for l in range(count+1):
        if l %2 == 0:
            total_evens_number +=1
        if l %2 !=0:
            total_odds_number += 1
    print(total_evens_number)
    print(total_odds_number)
evens_and_odds(100)

def factorial(whole_number):
    factorial_number = 1
    if not isinstance(whole_number,int):
        raise ValueError('Should be a whole number')
    for lin in range(2, whole_number + 1):
        factorial_number *= lin
    return factorial_number
print(factorial(4))

def is_empty(value) -> bool:
    if value is None:
        return True
    if isinstance(value, str):
        return len(value.strip()) == 0
    if isinstance(value, (str, list, tuple, dict, set, range, bytes)):
        return len(value) == 0
    return False
print(is_empty(''))


def mean(data):
    if not isinstance(data,(list,tuple,set)):
        raise ValueError (f'{data} is not an appropriate input')
    mean_of_data = sum(data)/len(data)
    return mean_of_data

print(mean([5,25,18,4]))

def median(data):
    if not isinstance(data,(list,tuple,set)):
        raise ValueError (f'{data} is not an appropriate input')
    if len(data) % 2 != 0:
        calculated_median = data[int(len(data) /2 -1)]
    else:
        calculated_median = data[int(len(data) /2 -1):int(len(data) /2+1)]
    return calculated_median
print(median([5,25,18,4]))

def mode(data):
    if not data:
        return "Empty list"
    frequency = {}
    for number in data:
        if number in frequency:
            frequency[number] +=1
        else:
            frequency[number] = 1
    highest_frequency = max(frequency.values())
    modes = []
    for number,count, in frequency.items():
        if count == highest_frequency:
            modes.append(number)
    if highest_frequency == 1:
        return 'No mode'

    return modes

print(mode([5,5,5,18,25,25,25,4,4]))

def calculate_range(data,default=None):
    if not data:
        return "Empty List"
    range_of_data = 0
    range_of_data += max(data) - min(data)
    return range_of_data
print(calculate_range([5,5,25,25,25,4,4,18,18]))

def calculate_variance(data: list[float], sample: bool = True) -> float:
    n = len(data)
    if n == 0 or (sample and n < 2):
        raise ValueError("Not enough data points to compute variance.")

    squared_diffs = [(x - mean(data)) ** 2 for x in data]
    denominator = n - 1 if sample else n
    return sum(squared_diffs) / denominator

print(calculate_variance([5,18,25,4]))

def calculate_std_deviation(data: list[float], sample: bool = True) -> float:
    squared_diffs = [(x - mean(data)) **2 for x in data]
    variance = sum(squared_diffs) / (len(data) - 1 if sample else len(data))
    return variance ** 0.5

print(calculate_std_deviation([5,18,25,4,20,11,20,10]))

def greet(name: str = 'Guest') -> str:
    return f'Hello, {name}!'
print(greet('Anh'))
print(greet())

def show_args(**args):
    return args
print(show_args(name="Linh Dan",age=16,country="USA"))

#exercise: Level 3
def is_prime(num:int) -> bool:
    if num <= 1:
        return False
    for i in range(2, int(num**0.5)+1):
        if num % i == 0:
            return False   
    return True
print(is_prime(7))

def is_unique_item(data:list)->bool:
    if not isinstance(data,(list,tuple,set)):
        raise ValueError(f'{data} is not an appropriate input')
    return len(data) == len(set(data))
print(is_unique_item([5,18,25,4,20,11,10]))

def all_same_type(items):
    return not items or all(isinstance(item, type(items[0])) for item in items)
print(all_same_type([5,18,25,4,20,11,10]))
