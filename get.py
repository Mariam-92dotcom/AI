import requests
result=requests.get("https://jsonplaceholder.typicode.com/todos")
print (result.status_code)
todos=result.json()
for t in todos:
    if t['userId']==5 and t['id']==89:
       print(t)
