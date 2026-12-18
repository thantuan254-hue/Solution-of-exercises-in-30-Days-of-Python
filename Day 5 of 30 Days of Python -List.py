empty_list = list()
empty_list2 = []

list1 = ["Amelia", 16, "Vietnamese", 5.2, 'mango']
print(len(list1))
print(list1[::2])

mixed_data_types = ['Anh', 15, 5.8, 'single', 6709]

it_companies = ['Facebook','Google', 'Microsoft','Apple', 'IBM', 'Oracle', 'Amazon']
print(it_companies)
print(len(it_companies))
print(it_companies[::3])

it_companies[0] = 'Meta'
print(it_companies)

it_companies.append('Twitter')
it_companies.insert(3, 'Tesla')
print(it_companies)

it_companies = [company.upper() for company in it_companies]
'#; '.join(it_companies)
print(it_companies)
print('GOOGLE' in it_companies)

print(it_companies[0:3])
print(it_companies[-3:])
print(it_companies[5:6])

del it_companies[0]
print(it_companies)

del it_companies[3:5]
print(it_companies)

del it_companies[-1]
print(it_companies)

del it_companies

front_end = ['HTML', 'CSS', 'JS', 'React', 'Redux']
back_end = ['Node','Express', 'MongoDB']

full_stack = front_end + back_end
full_stack.insert(5,'Python')
full_stack.insert(6, 'SQL')
print(full_stack)

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]
ages.sort()
print(min(ages))
print(max(ages))
median_age = ages[int(len(ages) / 2 - 1)]
print(median_age)
average_ages = sum(ages) / len(ages)
print(average_ages)
range_of_ages = max(ages) - min(ages)
print(range_of_ages)
print(abs(min(ages)-average_ages) > max(ages) - average_ages)

copy_cat, Ronaldo, Messi, *rest = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']
print(copy_cat)
print(Ronaldo)
print(Messi)
print(rest)

