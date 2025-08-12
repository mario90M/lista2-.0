"""7. Faça um Programa que leia três números e mostre o maior e 
o menor deles. 
Lista de Exercícios - Estrutura de Decisão  
2 """

n1 = float(input('Digite o 1º numero'))
n2 = float(input('Digite o 2º numero'))
n3 = float(input('Digite o 3º numero'))

if n1 > n2 and n1 > n3:
    print(f'{n1} é o maior numero')
elif n2 > n1 and n2 > n3:
    print(f'{n2} é o maior nuemro')
elif n3 > n1 and n3 > n2:
    print(f'{n3} é o maior')
elif n1 ==n2 and n1 == n3:
    print(f'Os numeros são iguais')
else:
    print(f'valores digitados invalidos')

if n1 < n2 and n1 > n3:
    print(f'{n1} é o menor numero')
elif n2 < n1 and n2 > n3:
    print(f'{n2} é o menor nuemro')
elif n3 > n1 and n3 > n2:
    print(f'{n3} é o menor')
elif n1 ==n2 and n1 == n3:
    print(f'Os numeros são iguais')
else:
    print(f'valores digitados invalidos')

