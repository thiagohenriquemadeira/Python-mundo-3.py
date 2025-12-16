matrix = []
linha_1 = [0, 0, 0]
linha_2 = [0, 0, 0]
linha_3 = [0, 0, 0]
matrix.append(linha_1[:])
matrix.append(linha_2[:])
matrix.append(linha_3[:])
soma_pares = 0
for cont in range(0,len(matrix)):
    for cont_1 in range(0, len(matrix)):
        matrix[cont][cont_1] = int(input(f'Digite um valor para a [{cont}, {cont_1}]: '))
        if matrix[cont][cont_1] % 2 == 0:
            soma_pares += matrix[cont][cont_1]
print('=-' * 25)
for cont in range(0, len(matrix)):
    for cont_1 in range(0, len(matrix)):
        if cont_1 == len(matrix) - 1:
            print(f'[ {matrix[cont][cont_1]} ]')
        else:
            print(f'[ {matrix[cont][cont_1]} ]',end='')
soma_terceira = 0
for cont in range(0,len(matrix)):
    soma_terceira += matrix[cont][2]
maior_segunda = 0
for cont in range(0, len(matrix)):
    if cont == 0:
        maior_segunda = matrix[1][cont]
    if matrix[1][cont] > maior_segunda:
        maior_segunda = matrix[1][cont]
print('=-' * 25)
print(f'A soma dos valores pares é {soma_pares}.')
print(f'A soma dos valores da tercera coluna é {soma_terceira}.')
print(f'O maior valor da segunda linha é {maior_segunda}.')