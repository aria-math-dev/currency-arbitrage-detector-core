def multiply(rates, fee):
    total = 1
    for rate in rates:
        total = total * rate * (1 - fee)
    return total

print(multiply([0.8699, 1.2799, 1 / 1.1001], 0))
print(multiply([1.0999, 1 / 1.2801, 1 / 0.8701], 0))

for step in range(0, 11):
    fee = step / 1000
    result = multiply([0.8699, 1.2799, 1 / 1.1001], fee)
    if result > 1:
        print(fee, result, "earns")
    else:
        print(fee, result, "loses")
