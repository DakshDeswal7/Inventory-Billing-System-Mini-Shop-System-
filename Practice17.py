import requests

url1 = "https://jsonplaceholder.typecode.com/users"

response = requests.get(url1)

data = response.json()

print(data)


url2 = "https://jsonplaceholder.typecode.com/users"

response = requests.get(url2)
data = response.json()

print("First user name:", data[0]["name"])
print("First user email:", data[0]["email"])
print("City:", data[0]["address"]["city"])


url3 = "https://jsonplaceholder.typecode.com/posts/1"

response = requests.get(url3)

print("Status Code:", response.status_code)

data = response.json()
print(data)