"""9. Faça um Programa que leia três números e mostre-os em 
ordem decrescente. """

n1 = float(input('Digite o primeiro numero'))
n2 = float(input('Digite o segundo numero'))
n3 = float(input('Digite o terceiro numero'))
a, b, c = sorted([n1, n2, n3])
a, b, c = reversed([n1, n2, n3])

print(a, b,c)