import requests
import json

class HttpClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def get(self, endpoint):
        url = self.base_url + endpoint
        response = requests.get(url)
        return response.json()

    def post(self, endpoint, data):
        url = self.base_url + endpoint
        response = requests.post(url, json=data)
        return response.json()

    def put(self, endpoint, data):
        url = self.base_url + endpoint
        response = requests.put(url, json=data)
        return response.json()

    def delete(self, endpoint):
        url = self.base_url + endpoint
        response = requests.delete(url)
        return response.json()

class ApiException(Exception):
    pass

class HttpClientFactory:
    def create_client(self, base_url):
        return HttpClient(base_url)

def main():
    factory = HttpClientFactory()
    client = factory.create_client("https://api.example.com")

    try:
        response = client.get("/users")
        print(json.dumps(response, indent=4))

        new_user = {"name": "John Doe", "email": "johndoe@example.com"}
        response = client.post("/users", new_user)
        print(json.dumps(response, indent=4))

        user_id = response["id"]
        response = client.get(f"/users/{user_id}")
        print(json.dumps(response, indent=4))

        updated_user = {"name": "Jane Doe", "email": "janedoe@example.com"}
        response = client.put(f"/users/{user_id}", updated_user)
        print(json.dumps(response, indent=4))

        response = client.delete(f"/users/{user_id}")
        print(json.dumps(response, indent=4))
    except ApiException as e:
        print(f"Error: {e}")

    except requests.exceptions.RequestException as e:
        print(f"Request error: {e}")

if __name__ == "__main__":
    main()