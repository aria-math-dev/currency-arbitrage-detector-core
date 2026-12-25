def multiply(rates, fee):
    total = 1
    for rate in rates:
        total = total * rate * (1 - fee)
    return total

print(multiply([0.8699, 1.2799, 1 / 1.1001], 0))
print(multiply([0.8699, 1.2799, 1 / 1.1001], 0.0025))
