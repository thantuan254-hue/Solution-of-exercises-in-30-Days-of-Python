#Day 4 of 30 days of Python

string = ['Thirty', 'Days', 'Of', 'Python']
concatenate_string = ' '.join(string)
print(concatenate_string)

a, b, c = 'Coding', 'For', 'All'
print(f'{a} {b} {c}')

company = 'Coding for all'
print(company)

print(len(company))

print(company.upper())
print(company.lower())

print(company.capitalize())
print(company.title())
print(company.swapcase())

print(company[7:])

print(company.find('Coding'))
print(company.index('Coding'))

print(company.replace('Coding', 'Python'))
print(company.replace('all', 'Everyone'))
print(company.split())

big_tech ="Facebook,Google,Microsoft, Apple,IBM,Oracel,Amazon"
print(big_tech.split(','))

print(company[:1])
print(company[-1])
print(company[10:12])

phrase = 'Python For Everypne'
acronym = "".join(word[0] for word in phrase.split())
print(acronym)

abbreviation = "".join(char for char in company if char.isupper())
print(abbreviation)

print(company.index('C'))
print(company.index('f'))
print(company.rfind('l'))

phrase_2 = 'You cannot end a sentence with because because because is a conjunction'
print(phrase_2.find('because'))
print(phrase_2.rindex('because'))

print(phrase_2[31:55])

print('Coding For All'.startswith('Coding'))
print('Coding For All'.endswith('coding'))

clean_string = '  Coding For All  '.strip()
print(clean_string)

variable = 'thirty_days_of_python'
print(variable.isidentifier())

random_list = ['Django', 'Flask', 'Bottle', 'Pyramid', 'Falcon']
new_random_list = ", ".join(random_list)
print(new_random_list)
#or
new_random_list = ''
for i in random_list:
    new_random_list += i + "|"
print(new_random_list)

lines = 'I am enjoying this challenge\nI just wonder what is next'
print(lines)
#or
lines = '''I am enhoying this challenge
I just wonder what is next'''
print(lines)

lines2 = 'Name\t        Age\tCountry\t      City'
lines3 = 'Asabeneh\t250\tFinland\t      Helsinki'
print(lines2)
print(lines3)


