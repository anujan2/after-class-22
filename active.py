values = input("Enter values separated by spaces: ").split()

frequency = {}

for v in values:
    if v in frequency:
        frequency[v] += 1
    else:
        frequency[v] = 1

print("Frequency of values:")
for key in frequency:
    print(key, ":", frequency[key])
