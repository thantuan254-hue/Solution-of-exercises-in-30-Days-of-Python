#Operators

age = 15
height = 5.9
complex_number = 1 + 1j

base_tri = float(input("How long is the base of the triangle?"))
height_tri = float(input("How tall is the the height of the triangle?"))
area_of_tri = base_tri * height_tri / 2
print(f'The area of the triangle is {area_of_tri}')

side_a = float(input('How long is side A?'))
side_b = float(input('How long is side B?'))
side_c = float(input('How long is side C?'))
print(f'The perimeter of the triangle is {side_a + side_b + side_c}')

length_rec = float(input("How long is the length of the rectangle?"))
width_rec = float(input("How long is the width of the rectangle?"))
print(f"The perimeter is {(length_rec + width_rec) * 2}")

y_intercept = float(input("What's the y intercept?"))
slope = float(input("What's the slope?"))
x_intercept = abs(y_intercept) / slope
print(f'The x intercept is {x_intercept}')

x_1 = float(input("What's the first x"))
x_2 = float(input("What's the second x"))
y_1 = float(input("What's the first y"))
y_2 = float(input("What's the second y"))
y_slope = y_2 - y_1
x_slope = x_2 - x_1
print(f'{y_slope}/{x_slope}')

euclidean_distance = (y_slope ** 2 + x_slope ** 2) ** 0.5
print(euclidean_distance)
print(f'slope = {y_slope}/{x_slope}')

c = float(input("What's c"))
b = float(input("What's b"))
x = -b / 2
y = x**2 + b*x + c
print(f'Y is {y}')

print(len('python') < len('dragon'))

print('jargon' in 'I hope this course is not full of jargon')

print('on' in 'python' and 'on' in 'dragon')


print(type(str(float(len('python')))))

number = float(input("Check if it'even or not"))
if number % 2 == 0:
    print(bool(1))
else:
    print(bool(0))

num1 = float(input("Num1 for checking floor division"))
num2 = float(input("Num2 for checking floor division"))
if num1 // num2 == int(2.7):
    print(True)
else:
    print(False)

print(type('10') == (type(10)))

print(float('9.8') == 10)

hours = float(input('How many hours you work per week?'))
rate_per_hours = float(input('How much you get paid per hour'))
print(f'Your weekly earning is {hours * rate_per_hours}')

years = float(input('how long had you live?'))
print(f'You have lived for {years*365*24*60*60} seconds')

print(1,1,1,1,1)
print(2,1,2,4,8)
print(3,1,3,9,27)
print(4,1,4,16,64)
print(5,1,5,25,125)








