import json

data = {
    "name": "Daksh",
    "age": 22,
    "skills": ["Python", "SQL", "Java"]
}

file = open("profile.json", "w")
json.dump(data, file)
file.close()


file = open("profile.json", "r")
data = json.load(file)

print(data)
file.close()