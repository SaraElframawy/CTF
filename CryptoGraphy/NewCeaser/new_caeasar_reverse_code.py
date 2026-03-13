import string
import binascii
enc ="mlnklfnknljflfmhjimkmhjhmljhjomhmmjkjpmmjmjkjpjojgjmjpjojojnjojmmkmlmijimhjmmj"
ALPHABET = string.ascii_lowercase[:16] 

b16 = []

for i in range(len(ALPHABET)):
    b16.append("")

for i in enc:
    for k in range(len(ALPHABET)):
        index = ALPHABET.index(i)
        if(k <= index):
            b16[k]+=chr(index -k+97)
        else:
            b16[k]+=chr(index +16-k+97)

for k in range(len(ALPHABET)):
    flag=""
        b=b16[k]
       for i in range(0, len(b), 2):
               if(b[i+1] in ALPHABET and b[i] in ALPHABET):
                         index1 = ALPHABET.index(b[i])
                         index2 = ALPHABET.index(b[i+1])
                         flag+= chr((index1 <<4) +index2)
         print(flag)


''' The code is trying to decode a string that has been encoded using a substitution cipher.
The first part of the code creates an alphabet list with only 16 letters, as indicated by the [:16] in the string.ascii_lowercase function call.
    This is because each letter in the original message has been substituted with two letters from this smaller alphabet.
    Next, a for loop is used to iterate through each character in the encoded string.
    Another for loop then iterates through each letter in the smaller alphabet and performs some calculations to determine which characters should be added to each position in a new list called b16.
    In order to understand how these calculations work, it's important to know that ASCII characters are represented by numbers.
    For example, lowercase 'a' is represented by 97 and 'b' is represented by 98.
    In this case, we are dealing with hexadecimal (base-16) numbers instead of decimal (base-10) numbers.
    The first calculation takes into account the index of the current character being processed and adds it to k (which starts at 0).
    This ensures that all characters will be shifted according to their position within ALPHABET.
    If k <= index (meaning if k comes before or at index), then we simply subtract k from index and add 97 (the ASCII representation of 'a') so that we get back our original character.
    If k > index (meaning if k comes after index), then we need to wrap around back towards 'a'.
    To
    The code is trying to decode a string by converting it from base 16 to ASCII characters and then printing the result.'''
