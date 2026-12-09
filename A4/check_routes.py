
import requests

base_url = "http://127.0.0.1:5000/api/v1/trainees"

print(requests.post(base_url).status_code)
print(requests.put(f"{base_url}/7").status_code)
print(requests.delete(f"{base_url}/7").status_code)
print(requests.delete(base_url).status_code)