tupla = ('zero','um','dois','três','quatro','cinco','seis','sete','oito','nove','dez','onze','doze','treze','catorze','quinze','dezesseis','dezessete','dezoito','dezenove','vinte')
while True:
    n = int(input('Digite um número ente 0 a 20:'))
    if  20  >= n >= 0:
        break
    print('Tente novamente. ', end= '')
print('Você digitou o número {}'.format(tupla[n]))  