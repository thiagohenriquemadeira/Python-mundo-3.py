tupla = ('Lápis' , 1.75 , 'Borracha' , 2.00 , 'Caderno' , 15.90 , 'Estojo' , 25.00 ,'transferidor' ,4.20 , 'Conpasso' , 9.99 ,'mochila', 120.32, 'Canetas' , 22.30 ,'Livro' , 34.90)
print('=-' * 20)
print('       LISTAGEM DE PREÇOS')
print('=-'*20)
c = 0
while c <= 16:
    print(f"{tupla[c]:<13}  |  ",end='')
    c += 1
    print(f" R$ {tupla[c]:>13.2f} ")
    c += 1
print('=-' *20)
#dados = [
#    {"nome": "Carlos", "idade": 22, "profissao": "Engenheiro"},
#    {"nome": "Ana", "idade": 28, "profissao": "Cientista"}
#]

# Cabeçalho
#print(f"{'Nome':<10} | {'Idade':>6} | {'Profissão':<12}")
#print("-" * 30)

# Dados
#for registro in dados:
#    print(f"{registro['nome']:<10} | {registro['idade']:>6} | {registro['profissao']:<12}")
