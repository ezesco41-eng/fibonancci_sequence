# (8) Fibonacci Sequence:

n = int(input("How many numbers in the Fibonacci series? "))

a, b = 0, 1
count = 0

print("Fibonacci Sequence:")
while count < n:
    print(a, end=" ")
    # Update values: a becomes b, b becomes the sum
    a, b = b, a + b
    count += 1