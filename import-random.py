import random

def testar_sorteio():
    """Função que realiza um sorteio e retorna o resultado"""
    numero_sorteado = random.randint(1, 20)
    
    print(f"\nNúmero sorteado: {numero_sorteado}")
    
    if numero_sorteado == 1:
        print("Falha crítica!")
    elif numero_sorteado == 20:
        print("Acerto crítico!")
    elif 2 <= numero_sorteado <= 9:
        print("Você não passou no teste.")
    else:  # 10 a 19
        print("Você passou no teste.")
    
    return numero_sorteado

# Exemplo de uso simples
testar_sorteio()

# Exemplo com múltiplos testes (descomente para usar):
# print("\n=== Realizando 5 testes ===")
# for i in range(5):
#     testar_sorteio()