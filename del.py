import requests
result=requests.delete("https://jsonplaceholder.typicode.com/photos/1")
print(result.status_code)
print(result.text)
print(result.json())