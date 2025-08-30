# Program to check if a number is a power of 8

num = int(input("Enter a number: "))

# Start with 1 because 8^0 = 1
power = 1

while power < num:
    power = power * 8

if power == num:
    print(num, "is a power of 8")
else:
    print(num, "is NOT a power of 8")
