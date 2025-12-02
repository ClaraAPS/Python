nota = float(input("Informe a nota do estudante: "))

if nota < 40:
    print("Reprovado")
elif nota >= 40 and nota < 60:
    print("Recuperação")
else: print("Aprovado!")

