from sys import exit
from Crypto.Util.number import bytes_to_long, long_to_bytes, inverse

e = 65537
N =  23476968381528269385811286807991818195731608471270151536914322556094043834495591448583228866051724616830969660066431033049803340511579453156129176628184034
cyphertext =13092344532079726644847780016809232770248423129946082753378716385074170002064065074925678156531484478796721753971221262213652776985288014348598923195098075


def gen_key():
    """
    Generates RSA key with k bits
    """
    p = N // 2
    q = 2
    d = inverse(e, (p - 1) * (q - 1))
    return d


def decrypt(d, m):
    return pow(m, d, N)


if __name__ == "__main__":
    d = gen_key()
    plain = decrypt(d, cyphertext)
    print("N:", N)
    print("d:", d)
    print("cyphertext:", long_to_bytes(plain))
    exit()
