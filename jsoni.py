import json
#Konvertimi i nje dictionary ne json file   json=java script object notation

jsonfile = {
    "ekipi" : "Real Madrid",
    "vitithemelimit" : 1899,
    "shteti" : "Spanjë",
    "qyteti" : "Madrid"

}

with open("jsoni.json","w") as file:
    json.dump(jsonfile, file, indent=4)

#konvertimi i nje json file ne dictionary
#metoda load()

with open("jsoni.json","r") as file2:
    lexo = json.load(file2)

for x, y in lexo.items():
    print(f"{x} : {y}")


#konvertimi i nje json string ne dictionary

jsonstring = '''{
     "name" : "Armando",
     "surname" : "Broja"

}'''
dictionary = json.loads(jsonstring)
print("Json string i konvertuar ne dictionary")
print(dictionary)

#konvertimi i nje dictionary ne json string
person = {
    "name" : "Armando",
    "age" : 17,
    "skills" : ["Python", "PHP"]
}

jsontext = json.dumps(person)
print("Dictionary i konvertuar ne dictionary")
print(jsontext)