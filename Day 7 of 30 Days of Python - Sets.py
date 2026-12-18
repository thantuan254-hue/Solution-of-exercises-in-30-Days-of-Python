# sets
it_companies = {'Facebook', 'Google', 'Microsoft', 'Apple', 'IBM', 'Oracle', 'Amazon'}
A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
age = [22, 19, 24, 25, 26, 24, 25, 24]

print(len(it_companies))
it_companies.add('Twitter')
print(it_companies)
it_companies.update(['Amazon','Space X','Nvidia'])
print(it_companies)
it_companies.discard('Amazon')
print(it_companies)
'''we could use 'remove' right here, but if we remove something that's not
in set then it will raise an error,however 'discard' doesn't raise an error
like remove'''
AB = A.union(B)
print(AB)
print(A.intersection(B)) #or A - B
print(A.issubset(B))
print(A.isdisjoint(B))
BA = B.union(A)
print(BA)
print(A ^ B) #or symmetric_difference
del A
del B


print(len(age))
set(age)
print(len(age))
'''List is a collection of elements that are ordered, mutable,
   and duplicate members []

   Tuple is a collection of elements that are ordered, but immutable, and
   duplicate members ()

   Set is a collection of elements that are unordered, can add and remove
   members but used to store unique items'''

phrase = 'I am a teacher and I love to inspire and teach people.'
phrase_list = phrase.split()
phrase_set = set(phrase_list)
print(phrase_set)

      
