"""3. Faça um Programa que verifique se uma letra digitada é 
"F" ou "M". Conforme a letra escrever: F - Feminino, M - 
Masculino, Sexo Inválido. """

letra = input('Digite F - Feminino ou M - Masculino').lauwer()
if letra == 'f':
    print('Genero Feminino')
elif letra == 'm':
   print('Genero Masculino')
else: 
  print('Genero Invalido')