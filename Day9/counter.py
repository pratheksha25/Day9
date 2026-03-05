import collections
a=collections.Counter('test')
print(a)

from collections import Counter
b=Counter('encyclopedia')
print(b)

print(b.most_common(3)) #give first three
print(b.clear())
print(b.most_common(3))

#to count the frequency of the word
#by default the counter is called the dictionary