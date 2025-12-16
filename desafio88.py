import random
import time
print('=' * 25)
print('   JOGA NA MEGA SENA  ')
print('=' * 25)
resp = int(input('Quantos jogo você quer que eu sorteie '))
listas = [[] for _ in range(resp)]
nao_repitiu = []
for cont in range(0,resp):
    for cont_1 in range(0, 6):
        randomico = random.randint(1,60)
        if cont_1 == 0:
            listas[cont].append(randomico)
        else:
            while True:  
                for cont_2 in range(0, cont_1):
                    if randomico != listas[cont][cont_2]:
                        nao_repitiu.append(True)
                    else: 
                        nao_repitiu.append(False)
                if nao_repitiu:
                    listas[cont].append(randomico)
                    break
                else:
                    randomico = random.randint(1,60)
        nao_repitiu = []
print(f'=-=-=- SORTEANDO {resp} JOGOS -=-=-=')
cont_1 = 1
for cont in range(0,resp):
    time.sleep(3)
    print(f'Jogo {cont_1}: {listas[cont]}')
    cont_1 += 1
print('-=-=-= < BOA SORTE! > -=-=-=')

                    
                