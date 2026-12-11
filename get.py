import requests
result=requests.get("https://jsonplaceholder.typicode.com/todos")
print (result.status_code)
todos=result.json()
for todo in todos:
    if todo['completed'] == True:
       print(todo)
