# Pradip : Write a program to check the if the number is divisible by 6 or not

n = int(input("Enter the number : "))
a = n // 6

if (n % 6 == 0):
    print(f"The number {n} is divisible by 6")
    print(f"{n } / 6 = {a}")
else: 
    print(f"The number {n} is not divisible by 6")