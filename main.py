def add(p,q):
    return p + q
def sub(p,q):
    return p - q
def multiply(p,q):
    return p * q
def divide(p,q):
    return p / q
print("choose the operation you want to perform:")
print("1. Addition")
print("2. Subtraction")
print("3. Multiplication")
print("4. Division")

num_1 = int(input("Enter first number: "))
num_2 = int(input("Enter second number: "))
choice=input("Enter choice(1/2/3/4/):")
if choice == '1':
    print(add(num_1, num_2))
elif choice == '2':
    print(sub(num_1, num_2))
elif choice == '3':
    print(multiply(num_1, num_2))
elif choice == '4':
    print(divide(num_1, num_2))
else:
    print("Invalid choice")