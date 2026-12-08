import requests
new_post={"title":"my post",
          "body":"hello",
          "user_id":"1"}
response=requests.post("https://jsonplaceholder.typicode.com/posts",json=new_post)
print(response.status_code)
print(response.json())