import random

def roll_dice(sides: int = 6, count: int = 1):
    if sides < 2:
        raise ValueError("O dado precisa ter pelo menos 2 lados.")
    if count < 1:
        raise ValueError("A quantidade de dados deve ser pelo menos 1.")

    return [random.randint(1, sides) for _ in range(count)]