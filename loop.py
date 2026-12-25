def multiply(rates):
    total = 1
    for rate in rates:
        total = total * rate
    return total

print(multiply([0.8699, 1.2799, 1 / 1.1001]))
