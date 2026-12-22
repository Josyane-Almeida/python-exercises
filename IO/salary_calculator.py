print("Olá, por favor informe os dados a seguir\n")

worked_hours = float(input("Horas trabalhadas: "))
hourly_rate = float(input("\nValor por hora: "))
total_payment = worked_hours * hourly_rate

print(f"\nO valor a ser pago é: {total_payment:.2f}")