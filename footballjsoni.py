import json

ekipi ={
    "emri" :"Real Madrid",
    "vitithemelimit" : 1890,
    "lojtaret" : {"Ekipi A" : 11, "Ekipi B":28},
    "kupat":{"Laliga": 33,"Ucl":16,"World Cup":5}
}

with open("ekipi.json","w") as file:
    json.dump(ekipi, file,indent=4)

print("File fillestar u krijua me sukses\n")


with open("ekipi.json","r") as file:
    data = json.load(file)

print("Te dhenat u vendosen me sukses!")
print(data)
print()

data["kupat"]["Laliga"]= 36

data["kupat"]["ChampionsLeague"] = data["kupat"].pop("Ucl")

print("Pas update:")
print(data)
print()

with open("ekipi.json", "w") as file:
    json.dump(data, file,indent=4)

print("Versioni i ri u ruajt me sukses!")