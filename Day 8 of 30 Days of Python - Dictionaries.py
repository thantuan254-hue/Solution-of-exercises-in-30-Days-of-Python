me = dict()
me['name'] = 'Tuan'
me['age'] = 15

bae = {
    'first_name' : 'Amelia',
    'last_name' : 'Nguyen',
    'gender' : 'Female',
    'age' : 16,
    'country' : 'USA',
    'city' : 'Skokie',
    'hobbies' : ['mango', 'calico criters', 'K-drama','sleep','strawberry']
}

print(len(bae))

print(type(bae['hobbies']))
bae['hobbies'].extend(['boba','badminton'])

print(bae.keys())

print(bae.values())

print(bae.items())

bae.pop('city')
bae['country'] = 'VietNam'

print(bae['first_name'])

print(bae)

del me

