from pwn import *
import binascii
from Crypto.Util.number import long_to_bytes
m = 88064071396927641694094635481450498147869651840934866398259429051161691559758445321352346350867822158247037096830583111323265516865045538887927181468288634668599718699349131063305416861781508157675796659298728840378899387819384036647954678659442842179675854839875258649854682838501305741095131506901033815010 //2
print(long_to_bytes(m))


r = remote("mercury.picoctf.net", 33780)
print(r.recvuntil("n:"))
n = int(r.recvline())
print(n)
print(r.recvuntil("e:"))
e = int(recvline())  # recieve a message
print(e)
print(r.recvuntil("ciphertext :"))  # recieve until a specified condition is encountered
c = int(r.recvline())
print(c)
print(r.recvuntil("to decrypt:"))
# we will send c*2ê. it decrypts toc^d*2^(ed) = 2*c^d
# it is different, and will decrypt to plaintext
r.sendline(str(pow(2, e, n) * c))
print(r.recvuntil("you go:"))
p2 = int(r.recvline())
print(p2)
print(p2 // 2)
st = "{:x}".format(p2 // 2)
print(binascii.unhexlify(st))
