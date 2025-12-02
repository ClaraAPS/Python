import math
import os
import random
import re
import sys

print("Insira o peso em kg e a altura em m")
peso = float(input().strip())
altura = float(input().strip())

IMC = (peso)/(altura ** 2)
print(f"Seu IMC é {IMC}")

if 19 > IMC < 24:
    print("Peso ideal")
elif 25 > IMC < 29:
    print("Sobrepeso")
elif 30 > IMC < 34:
    print("Obesidade grau I")
elif 35 > IMC < 39:
    print("Obesidade grau II")
elif 35 > IMC < 39:
    print("Obesidade grau III")