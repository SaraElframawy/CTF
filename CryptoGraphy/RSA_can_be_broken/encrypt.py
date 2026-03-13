from sys import exit
from Crypto.Util.number import bytes_to_long, inverse ,long_to_bytes
from setup import get_primes

e = 65537
N =15762546407104717456407908353622653302854154033553669357145589391672462088723889001438585250018989266474410543035622496752740723889678705827204626922642886
e: 65537
cyphertext = 12379755942582440668232890846254156522393733879782048458189254433747301885077129750932707274679055308903323258369204801132943411463511164715054595761891115


def gen_key(k):
    """
    Generates RSA key with k bits
    """
    p,q = get_primes(k//2)
    N = p*q
    d = inverse(e, (p-1)*(q-1))

    return ((N,e), d)

def encrypt(pubkey, m):
    N,e = pubkey
    return pow(bytes_to_long(m.encode('utf-8')), e, N)

def main(flag):
    pubkey, _privkey = gen_key(1024)
    encrypted = encrypt(pubkey, flag) 
    return (pubkey[0], encrypted)

if __name__ == "__main__":
    flag = open('flag.txt', 'r').read()
    flag = flag.strip()
    N, cypher  = main(flag)
    print("N:", N)
    print("e:", e)
    print("cyphertext:", cypher)
    exit()

