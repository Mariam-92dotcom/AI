import requests
update= {
    "id": 4,
    "name": "Mariam Nisar",
    "username": "MN",
    "email": "Nathan@yesenia.net",
    "address": {
      "street": "Douglas Extension",
      "suite": "Suite 847",
      "city": "McKenziehaven",
      "zipcode": "59590-4157",
      "geo": {
        "lat": "-68.6102",
        "lng": "-47.0653"
      }
    },
    "phone": "1-463-123-4447",
    "website": "ramiro.info",
    "company": {
      "name": "Romaguera-Jacobson",
      "catchPhrase": "Face to face bifurcated interface",
      "bs": "e-enable strategic applications"
    }
  }

result= requests.put("https://jsonplaceholder.typicode.com/users/3",json=update)
print(result.status_code)
print(result.text)
print(result.json())

