names = ["Ram", "Amit", "Sham", "Neha"]

for i in range(len(names)):
    for j in range(len(names)-i-1):
        if names[j] > names[j+1]:
            names[j], names[j+1] = names[j+1], names[j]

print(names)
