# calculator.py

def add(a, b):
    return a + b

def divide(a, b):
    # Posible bug: división entre cero no controlada
    return a / b

def average(numbers):
    # Code smell: no valida lista vacía
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)
