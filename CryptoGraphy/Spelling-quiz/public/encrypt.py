import random
import os
import sys
'''
files = [
    os.path.join(path, file)
    for path, dirs, files in os.walk('.')
    for file in files
    if file.split('.')[-1] == 'txt'
]
'''

alphabet = list('abcdefghijklmnopqrstuvwxyz')
random.shuffle(shuffled := alphabet[:]) # :=assigns values to variable as part of larger expression
# the [:] means the absolute beginning to absolute ending
dictionary = dict(zip(alphabet, shuffled))
print(dictionary)
exit()

for filename in files:
    text = open(filename, 'r').read()
    encrypted = ''.join([
        dictionary[c]
        if c in dictionary else c
        for c in text
    ])
    open(filename, 'w').write(encrypted)
