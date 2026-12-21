name = input("Enter the full name: ").strip()

name = name.title()

print("Formatted name:", name)
print("Number of characters:", len(name))
print("First character:", name[0])
print("Last character:", name[-1])

modified_name = name.replace(" ", "_")
print("Modified name:", modified_name)