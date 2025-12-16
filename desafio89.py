import time
nome = []
nota_1 = []
nota_2 = []
nome.append(nota_1)
nota_1.append(nota_2)
while True:
    nome.append(input('Nome: '))
    nota_1.append(float(input('Nota_1: ')))
    nota_2.append(float(input('Nota_2: ')))
    while True:
        resp = str(input('Quer continuar? [S/N]'))
        if resp in 'SsnN':
            break
        else:
            print('Você não digitou nem S ou N digite novamente!')
    if resp in 'Nn':
        break
print(nome)
print('=-' * 25)
print('No. NOME',end='')
print(' ' * 15,end='')
print('MÉDIA')
print('-' * 30)
for cont in range(0, len(nota_2)):
    media   = (nome[0][cont + 1] + nome[0][0][cont]) / 2
    print(f'{cont:<3}{nome[cont + 1]:<20}{media:.2f}')
print('-' * 30)
while True:
    resp = int(input('Mostrar notas de qual aluno? (999 interrompe): '))
    if resp == 999:
        print('FINALIZANDO...')
        break
    else:
        print(f'Notas de {nome[resp + 1]} são {nota_1[resp + 1]} {nota_2[resp]}')
print('<<< VOLTE SEMPRE >>>')