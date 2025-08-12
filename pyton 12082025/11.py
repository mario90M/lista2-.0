"""11. As Organizações Tabajara resolveram dar um aumento de 
salário aos seus colaboradores e lhe contraram para 
desenvolver o programa que calculará os reajustes. 
Faça um programa que recebe o salário de um colaborador e o 
reajuste segundo o seguinte critério, baseado no salário 
atual: - salários até R$ 280,00 (incluindo) : aumento de 20% - salários entre R$ 280,00 e R$ 700,00 : aumento de 15% - salários entre R$ 700,00 e R$ 1500,00 : aumento de 10% - salários de R$ 1500,00 em diante : aumento de 5% Após o 
aumento ser realizado, informe na tela: - o salário antes do reajuste; - o percentual de aumento aplicado; - o valor do aumento; - o novo salário, após o aumento. 
Lista de Exercícios - Estrutura de Decisão  
3 """

salario = float(input('Digite seu salario'))
if salario <= 280:
    percentualaumento = 20 /100
    novosalario = salario + (salario * percentualaumento)

elif salario > 280 and salario <= 700:
    percentualaumento = 15 /100
    novosalario = salario + (salario * percentualaumento)

elif salario > 700 and salario <= 1500:
    percentualaumento = 10 /100
    novosalario = salario + (salario * percentualaumento)

elif salario > 1500:
    percentualaumento = 5 /100
    novosalario = salario + (salario * percentualaumento)
else:
    print('Salario invalido!!!')
print(f'Salario antes do reajuste R$ {salario}')    
print(f'o percentual de aumento aplicado {percentualaumento} %')
print(f'o novo salario é R$ {novosalario}')