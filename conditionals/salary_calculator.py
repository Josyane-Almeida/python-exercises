print("Olá, por favor informe os dados a seguir\n")

try:
    worked_hours = float(input("Horas trabalhadas: "))
    hourly_rate = float(input("\nValor por hora: "))
except ValueError:
    print("Erro. Por favor digite apenas números.")
    quit()

if worked_hours > 40:
    payment = 40 * hourly_rate
    overtime_hours = worked_hours - 40
    overtime_payment = overtime_hours * hourly_rate * 1.5
    total_payment = overtime_payment + payment
else:
    total_payment = worked_hours * hourly_rate

print(f"\nO valor a ser pago é: {total_payment:.2f}")