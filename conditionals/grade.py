try:
    score = float(input("Digite sua pontuação da prova: "))
except ValueError:
    print("Erro, digite apenas números.")
    quit()

if score < 0.0 or score > 1.0:
    print("Erro, digite uma nota válida (de 0.0 a 1.0).")
    quit()

if score >= 0.9:
    grade = "A"
elif score >= 0.8:
    grade = "B"
elif score >= 0.7:
    grade = "C"
elif score >= 0.6:
    grade = "D"
else:
    grade = "F"

print(f"Sua nota final é: {grade}")