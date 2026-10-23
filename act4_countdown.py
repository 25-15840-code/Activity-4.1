n = int(input("Enter n: "))

while n <= 0:
    n = int(input("Enter n: "))

for i in range(n, 0, -1):
    print(i, end=" ")

print("Liftoff!")