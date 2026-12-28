print("Informe os dados abaixo")

altura = float(input("Informe sua altura em metros (ex: 1.72): "))
peso = float(input("Informe sua altura em kilos (ex: 65.4): "))
imc = peso / (altura ** 2)

print(f"O seu IMC é {imc:.2f}")