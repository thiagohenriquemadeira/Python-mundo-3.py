palavras = ('aprender', 'programar','linguagem','python','curso','gratis','estudar','trabalhar','mercado','programador','futuro')
c = 0
while c!= 11:
    vogal_a = palavras[c].count('a')
    vogal_e = palavras[c].count('e')
    vogal_i = palavras[c].count('i')
    vogal_o = palavras[c].count('o')
    vogal_u = palavras[c].count('u')
    print('Na palavra {} temos '.format((palavras[c].upper())), end='')
    if vogal_a > 0:
        vogal_aa = "a " * vogal_a
        print(vogal_aa, end='')
    if vogal_e > 0:
        vogal_ee =  "e " * vogal_e
        print(vogal_ee ,end='')
    if vogal_i > 0:
        vogal_ii =  "i " * vogal_i
        print(vogal_ee, end='')
    if vogal_o > 0:
        vogal_oo =  "o " * vogal_o
        print(vogal_oo, end='')
    if vogal_u > 0:
        vogal_uu =  "u " * vogal_u
        print(vogal_uu, end='')
    c+=1
    print(' ')