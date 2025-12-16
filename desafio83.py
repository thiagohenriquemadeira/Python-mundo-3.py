expressao = str(input('Digite a expressão:'))
numero = 0
for cont in range(0, len(expressao)):
    if expressao[cont] in "()":
        numero += 1
if numero % 2:
    print('Sua expressão esta errada!')
else:
    print('Sua expressão está certa!') 