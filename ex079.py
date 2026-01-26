'''Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os
em uma lista. No final, serão exibidos todos os valores únicos digitados, em ordem crescente.'''
números = list ()
while True:
    n = int(input('Digite um valor: '))
    if n not in números:
        números.append(n)
        print('Valor adicionado com sucesso')
    else:
        print('Valor duplicado, não irei adicionar!')
    r = str(input('Qquer continuar? [S/N]'))
    if r in 'Nn':
        break
print('-=' * 30)
números.sort()
print(f'Você digitou os valores {números}')