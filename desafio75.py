lista = []
cont = 0
lista.append(0)
par = 0
while cont != 4:
    lista[cont] = int(input('Digite um número: '))
    if lista[cont] % 2 == 0:
        par += 1
    cont +=1
    if cont < 4:
        lista.append(0)
lista1 = tuple(lista)
print('Você digitou os valores {}'.format(lista1)) 
print('O valor 9 apareceu {} vezes'.format(lista1.count(9)))
if 3 in lista1:
    print('O valor 3 pareceu na {}ª posição'.format(lista1.index(3)+1))
else:
    print('O vlaor 3 não foi digitado em nenhuma posição')
print('Os valores pares digitados foram  {}'.format(par))
