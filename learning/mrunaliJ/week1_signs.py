
signs = ["one", "two", "three", "four", "five"]

print("Available signs:")

for i in range(len(signs)):
    print(i + 1, signs[i])

choice = int(input("Pick a number 1-5: "))

if choice >= 1 and choice <= 5:
    print("Selected sign:", signs[choice - 1])
else:
    print("Invalid choice")
