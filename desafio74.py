import random
n = []
n.append(0)
c = 0
maior = 0
menor = 0
while True:
    if c == 5:
        break
    n[c] = random.randint(1, 10)
    if c == 0:
        maior = n[c]
        menor = n[c]
    if maior < n[c]:
        maior = n[c]
    if menor > n[c]:
        menor = n[c]
    c += 1
    if c <= 4:
        n.append(0)
nova_tupla = tuple(n)
print('Os valores soteados doram : {}'.format(nova_tupla))
print(' menor valor sorteado: {}  maior valor sorteado: {}'.format(menor, maior))


