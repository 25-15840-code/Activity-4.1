names = []
for i in range(5):
    name = input(f"Enter name {i + 1}: ")
    names.append(name)

print("Reversed:", names[::-1])

print("Alphabetical:", sorted(names))

print("Original:", names)
