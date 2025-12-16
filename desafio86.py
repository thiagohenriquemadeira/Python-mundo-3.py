matrix = []
linha_1 = [0, 0, 0]
linha_2 = [0, 0, 0]
linha_3 = [0, 0, 0]
matrix.append(linha_1[:])
matrix.append(linha_2[:])
matrix.append(linha_3[:])
for cont in range(0,len(matrix)):
    for cont_1 in range(0, len(matrix)):
        matrix[cont][cont_1] = int(input(f'Digite um valor para a [{cont}, {cont_1}]: '))
print('=-' * 30)
for cont in range(0, len(matrix)):
    for cont_1 in range(0, len(matrix)):
        if cont_1 == len(matrix) - 1:
            print(f'[ {matrix[cont][cont_1]} ]')
        else:
            print(f'[ {matrix[cont][cont_1]} ]',end='')