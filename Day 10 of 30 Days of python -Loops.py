#1
for a in range(11):
    print(a)
#2
m = 0
while m < 11:
    print(m)
    m += 1
#3
for e in range(10,-1,-1):
    print(e)

#4
l = 10
while l != -1:
    print(l)
    l -= 1
#5
i = '#'
for a in range(8):
    print(i)
    i += '#'

#6
for d in range(8):
    for r in range(8):
        print('#', end=' ')
    print()

#7
f = 0
b = 0
for t in range(11):
    print(f'{f} x {f} = {b}')
    f += 1
    b = f * f

#8    
code =  ['Python', 'Numpy','Pandas','Django', 'Flask']
for s in code:
    print(s)


#9
for z in range(101):
    if z % 2 ==0:
        print(z)
#10
for u in range(101):
    if u % 2 != 0:
        print(u)
#11
list_num = []
for num in range(101):
    list_num.append(num)

print(sum(list_num))

#12
list_even_num = []
list_odd_num = []
for numb in range(101):
    if numb % 2 == 0:
        list_even_num.append(numb)
    else:
        list_odd_num.append(numb)
even_sum = sum(list_even_num)
odd_sum = sum(list_odd_num)
print(f'The sum of all evens is {even_sum}. And the sum of all odds is {odd_sum}.')

#13
countries = [
  'Afghanistan',
  'Albania',
  'Algeria',
  'Andorra',
  'Angola',
  'Antigua and Barbuda',
  'Argentina',
  'Armenia',
  'Australia',
  'Austria',
  'Azerbaijan',
  'Bahamas',
  'Bahrain',
  'Bangladesh',
  'Barbados',
  'Belarus',
  'Belgium',
  'Belize',
  'Benin',
  'Bhutan',
  'Bolivia',
  'Bosnia and Herzegovina',
  'Botswana',
  'Brazil',
  'Brunei',
  'Bulgaria',
  'Burkina Faso',
  'Burundi',
  'Cabo Verde',
  'Cambodia',
  'Cameroon',
  'Canada',
  'Central African Republic',
  'Chad',
  'Chile',
  'China',
  'Colombia',
  'Comoros',
  'Congo, Democratic Republic of the',
  'Congo, Republic of the',
  'Costa Rica',
  "Côte d'Ivoire",
  'Croatia',
  'Cuba',
  'Cyprus',
  'Czech Republic',
  'Denmark',
  'Djibouti',
  'Dominica',
  'Dominican Republic',
  'East Timor (Timor-Leste)',
  'Ecuador',
  'Egypt',
  'El Salvador',
  'Equatorial Guinea',
  'Eritrea',
  'Estonia',
  'Eswatini',
  'Ethiopia',
  'Fiji',
  'Finland',
  'France',
  'Gabon',
  'Gambia',
  'Georgia',
  'Germany',
  'Ghana',
  'Greece',
  'Grenada',
  'Guatemala',
  'Guinea',
  'Guinea-Bissau',
  'Guyana',
  'Haiti',
  'Honduras',
  'Hungary',
  'Iceland',
  'India',
  'Indonesia',
  'Iran',
  'Iraq',
  'Ireland',
  'Israel',
  'Italy',
  'Jamaica',
  'Japan',
  'Jordan',
  'Kazakhstan',
  'Kenya',
  'Kiribati',
  'Korea, North',
  'Korea, South',
  'Kuwait',
  'Kyrgyzstan',
  'Laos',
  'Latvia',
  'Lebanon',
  'Lesotho',
  'Liberia',
  'Libya',
  'Liechtenstein',
  'Lithuania',
  'Luxembourg',
  'Madagascar',
  'Malawi',
  'Malaysia',
  'Maldives',
  'Mali',
  'Malta',
  'Marshall Islands',
  'Mauritania',
  'Mauritius',
  'Mexico',
  'Micronesia',
  'Moldova',
  'Monaco',
  'Mongolia',
  'Montenegro',
  'Morocco',
  'Mozambique',
  'Myanmar',
  'Namibia',
  'Nauru',
  'Nepal',
  'Netherlands',
  'New Zealand',
  'Nicaragua',
  'Niger',
  'Nigeria',
  'North Macedonia',
  'Norway',
  'Oman',
  'Pakistan',
  'Palau',
  'Palestine',
  'Panama',
  'Papua New Guinea',
  'Paraguay',
  'Peru',
  'Philippines',
  'Poland',
  'Portugal',
  'Qatar',
  'Romania',
  'Russia',
  'Rwanda',
  'Saint Kitts and Nevis',
  'Saint Lucia',
  'Saint Vincent and the Grenadines',
  'Samoa',
  'San Marino',
  'Sao Tome and Principe',
  'Saudi Arabia',
  'Senegal',
  'Serbia',
  'Seychelles',
  'Sierra Leone',
  'Singapore',
  'Slovakia',
  'Slovenia',
  'Solomon Islands',
  'Somalia',
  'South Africa',
  'South Sudan',
  'Spain',
  'Sri Lanka',
  'Sudan',
  'Suriname',
  'Sweden',
  'Switzerland',
  'Syria',
  'Tajikistan',
  'Tanzania',
  'Thailand',
  'Togo',
  'Tonga',
  'Trinidad and Tobago',
  'Tunisia',
  'Turkey',
  'Turkmenistan',
  'Tuvalu',
  'Uganda',
  'Ukraine',
  'United Arab Emirates',
  'United Kingdom',
  'United States',
  'Uruguay',
  'Uzbekistan',
  'Vanuatu',
  'Vatican City',
  'Venezuela',
  'Vietnam',
  'Yemen',
  'Zambia',
  'Zimbabwe'
];

def has_land_word(countries):
     if 'land' in countries:
         return countries
land_word_countries = list(filter(has_land_word, countries))
print(land_word_countries)
#or
land_countries = []
for land in countries:
    if 'land' in land:
        land_countries.append(land)

print(land_countries)

#14
fruit_list = ['banana', 'orange','mango','lemon']
reversed_fruit = []

for i in range(len(fruit_list) -1,-1,-1):
    reversed_fruit.append(fruit_list[i])

print(reversed_fruit)

#15
unique_languages = set()

for country in countries:
    for language in country['languages']:
        unique_languages.add(language)

total_languages = len(unique_languages)
print(f"Total number of unique languages: {total_languages}")

#16
language_counts = {}

for country in countries:
    for language in country['languages']:
        if language in language_counts:
            language_counts[language] += 1
        else:
            language_counts[language] = 1

sorted_languages = sorted(language_counts.items(), key=lambda x: x[1], reverse=True)

print("Ten most spoken languages:")
for i in range(10):
    print(f"{i+1}. {sorted_languages[i][0]} (spoken in {sorted_languages[i][1]} countries)")

#17
sorted_countries = sorted(countries, key=lambda c: c['population'], reverse=True)

print("Ten most populated countries:")
for i in range(10):
    print(f"{i+1}. {sorted_countries[i]['name']} - Population: {sorted_countries[i]['population']}")

