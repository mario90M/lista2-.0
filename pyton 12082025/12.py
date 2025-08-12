"""12. Faça um programa para o cálculo de uma folha de 
pagamento, sabendo que os descontos são do Imposto de Renda, 
que depende do salário bruto (conforme tabela abaixo) e 3% 
para o Sindicato e que o FGTS corresponde a 11% do Salário 
Bruto, mas não é descontado (é a empresa que deposita). O 
Salário Líquido corresponde ao Salário Bruto menos os 
descontos. O programa deverá pedir ao usuário o valor da sua 
hora e a quantidade de horas trabalhadas no mês. - Desconto do IR: - Salário Bruto até 900 (inclusive) - isento - Salário Bruto até 1500 (inclusive) - desconto de 5% - Salário Bruto até 2500 (inclusive) - desconto de 10% - Salário Bruto acima de 2500 - desconto de 20% Imprima na 
tela as informações, dispostas conforme o exemplo abaixo. No 
exemplo o valor da hora é 5 e a quantidade de hora é 220. 
Salário Bruto: (5 * 220)        
(-) IR (5%)                     
(-) INSS ( 10%)                 
FGTS (11%)                      
Total de descontos              
Salário Liquido                 
: R$ 1100,00 
: R$   55,00   
: R$  110,00 
: R$  121,00 
: R$  165,00 
: R$  935,00 """

valorhora = float(input('Digite o valor da hora'))
quathora = int(input('Digite a quantidade de horas trabalhadas'))
print(f'Salario Bruto : ({valorhora}) * {quathora}')
if valorsalario > 900 and valorsalario <= 1500:
   ir = valorsalario * 0.05
elif valorsalario>1500 and valorsalario <= 2500
   ir = valorsalario * 0.01
else:
   ir = valorsalario * 0.02
   texto 