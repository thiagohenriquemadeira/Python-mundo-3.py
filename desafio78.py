valor = []
maior = []
maior_cont = []
menor = []
menor_cont = []
c = 0
c2 = 0
for cont in range(0, 5, 1):
    while True:
        valor.append(int(input(f"Digite um valor de para a Posição {cont}:")))
        if valor[cont] < 0:
            valor.pop(cont)
        else:
            if cont == 0:
                maior.append(valor[cont])
                maior_cont.append(cont)
                menor.append(valor[cont])
                menor_cont.append(cont)
                print(f'{maior} ')
                print(f'{menor} ')
                break
            elif maior[0] < valor[cont]:
                maior.append(valor[cont]) 
                maior.pop(0)
                if c > 0:
                    for contador in range(0, c, 1):
                        maior_cont.pop(contador)    
                c = 0
                maior_cont.append(cont)
                maior_cont.pop(0)
            elif maior[0] == valor[cont]:
                maior_cont.append(cont)
                c += 1
            if menor[0] > valor[cont]:
                menor.append(valor[cont]) 
                menor.pop(0)
                if c2 > 0:
                    for contador in range(0, c2, 1):
                        menor_cont.pop(contador)    
                c2 = 0
                menor_cont.append(cont)
                menor_cont.pop(0)
            elif menor[0] == valor[cont]:
                menor_cont.append(cont)
                print(cont)
                c2 += 1
            break
print('Você digitou os valores {}'.format(valor))
if c > 0 :
    print(f'O maoior foi {maior} na posições ', end='')
    #for cont in range(0, c, 1 ):
       # print(f'{maior_cont[cont]}... ' ,end='')
    for numero in maior_cont:
        print(f'{numero}... ' ,end='')
    print('\n')
else:
   print(f'O maoior foi {maior} na posiçâo {maior_cont[0]}' ) 
if c2 > 0 :
    print(f'O menor foi {menor} na posições ', end='')
    #for cont in range(0, c2, 1 ):
    #    print(f'{menor_cont[cont]}... ' ,end='')
    for numero in menor_cont:
        print(f'{numero}... ' ,end='')
    print('\n')
else:
    print(f'O menor foi {menor} na posiçâo {menor_cont[0]}')



