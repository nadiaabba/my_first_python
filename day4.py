num1 = int(input("Write Your First Number: "))
num2 = int(input("Write Your Second Number: "))

print("\n--- MENU ---")
print("1. Plus")
print("2. Minus")
print("3. Multiply")
print("4. Divide")

choice = int(input("\nApna choice likho 1-4: "))

if choice == 1:
    print("Jawab:", num1 + num2)
elif choice == 2:
    print("Jawab:", num1 - num2)
elif choice == 3:
    print("Jawab:", num1 * num2)
elif choice == 4:
    print("Jawab:", num1 / num2)
else:
    print("Galat choice! 1 se 4 tak likho")