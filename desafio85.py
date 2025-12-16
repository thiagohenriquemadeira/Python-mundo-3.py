cont = 1
valores_pares = []
valores_impares = []
Valores = []
Valores.append(valores_pares)
Valores.append(valores_impares)
for cont1 in range(0, 7):
    valor = (int(input(f'Digite o {cont}o. valor: ')))
    if valor % 2:
        valores_impares.append(valor)
    else:
        valores_pares.append(valor) 
valores_pares = valores_pares.sort()
valores_impares = valores_impares.sort()
print('=-' * 30)
print(f'Os valores pares digitados foram: {Valores[0]}')
print(f'Os valores impares digitados foram: {Valores[1]}')