import json

person= {
    "name" : "Filan ",
    "surname" : "Fisteku",
    "age" : 17
}

with open("person.json", "w") as file:
    json.dump(person, file, indent=4)

print("File fillestar u krijua me sukses! \n")


with open("person.json", "r") as file:
    data = json.load(file)

print("Te dhenat e lexuara nga file:")
print(data)
print()



data["age"] = 18


data["lastName"] = data.pop("surname")

print("Pas ndryshimeve:")
print(data)
print()


# 5. Ruaje versionin e ri ne file
with open("person.json", "w") as file:
    json.dump(data, file, indent=4)

print("Versioni i ri u ruajt me sukses!")