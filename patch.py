import requests
change={
    "email":"nisarmariam9@gmail.com"
}
result=requests.patch("https://jsonplaceholder.typicode.com/users/1",json=change)
print(result.status_code)
print(result.text)
print(result.json())