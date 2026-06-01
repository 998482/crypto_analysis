import json
d={
    "Lucknow":1000000,
    "Delhi":2000000,
    "Mumbai":3000000
}
json_data=json.dumps(d)
print(json_data)
with open("citites.json","w")as f:
    f.write(json_data)

name=input("Enter name of city")
pop=int (input("Enter popuation of city"))
d.update({name:pop})
json_data=json.dumps(d)
with open("citites.json","w")as f:
    f.write(json_data)




