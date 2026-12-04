signs = ["one", "two", "three", "four", "five"]
for i in range(len(signs)):
    print(i, signs[i])
    
choice = int(input("Pick a number 1-5: "))


if choice >= 1 and choice <= 5:
    print("Your chosen sign is:", signs[choice - 1])
else:
    print("Invalid choice")
