numero_funcionario = int(input("Digite o número do usuário: "))
horas_trabalhadas = int(input("Digite a quantidade de horas: "))
valor_por_hora = float(input("Digite o valor recebido por horas: "))

salario = horas_trabalhadas * valor_por_hora

print(f"Funcionário {numero_funcionario} recebe R$ {salario:.2f}")

