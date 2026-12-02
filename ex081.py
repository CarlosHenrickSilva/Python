'''Leia vários números e coloque em uma lista. Depois, mostre:
A) Quantos números foram digitados.
B) A lista de valores, ordenada de forma crescente.
C) Se o valor 5 foi digitado e está ou não na lista.'''
valores = []
while True:
    valores.append(int(input('Digite um valor: ')))
    resp = str(input('Quer continuar? [S/N]'))
    if resp in 'Nn':
        break
print('-=' *30)
print(f'Você digitou {len(valores)} elementos.')
valores.sort(reverse=True)
print(f'Os valores em ordem são {valores}.')
if 5 in valores:
    print('O número 5 entá na lista')
else:
    print('O valor 5 não está na lista')
    
                           