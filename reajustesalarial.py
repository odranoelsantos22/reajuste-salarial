salario = float(input("Digite o salario do funcionario? R$"))
novo_salario = salario + (salario * 15 / 100)
print('um funcinario que ganhava R${:.2f} com 15% de aumento passa a receber R${:.2f}'.format(salario, novo_salario))