'''Leia vários números e coloque em uma lista, depois disso, crie duas listas extras
que vão conter apenas os valores pares e os valores ímpares digitados
respectivamente. Ao, final, mostre o conteúdo das três listas geradas.'''
num = list ()
par = list()
impar = list()
while True:
    num.append(int(input('Digite um número: ')))
    resp = str(input('Quer continuar? [S/N] '))
    if resp in 'Nn':
        break
    print(num)
for i, v in enumerate(num):
    if v % 2 == 0:
        par.append(v)
    else:
        impar.append(v)
print('-=' *30)      
print(f'A lista completa é {num}')
print(f'A lista de pares é {par}')
print(f'A lista de impares é {impar}')