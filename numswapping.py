a = int(input("Enter value of a: "))
b = int(input("Enter value of b: "))
c = int(input("Enter value of c: "))

print("Before swapping:")
print(a, b, c)

a, b, c = b, c, a

print("After swapping:")
print(a, b, c)