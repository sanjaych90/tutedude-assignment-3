import math as m

num = float(input("Enter a real number: "))
if num < 0:
    print("Square root and logarithm of negative number is undefined in real number system.")
else:
    root = m.sqrt(num)
    print(f"Square root: {root}")
    log = m.log(num)
    print(f"Natural Logarithm: {log}")

sine = m.sin(num)
print(f"Sine of {num} in radians: {sine}")