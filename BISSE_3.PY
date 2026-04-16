import math

def MEAN(x, y):
    arifmetik = (x + y) / 2
    geometrik = math.sqrt(x * y)
    return arifmetik, geometrik

# Sinov (A, B, C, D sonlaridan juftliklar)
A, B, C, D = 4, 9, 16, 25
for juftlik in [(A, B), (A, C), (A, D)]:
    ari, geo = MEAN(juftlik[0], juftlik[1])
    print(f"{juftlik} uchun: O'rta arifmetik={ari}, O'rta geometrik={geo}")