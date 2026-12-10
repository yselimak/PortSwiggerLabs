import requests

url = "https://0a64007204bccaa480f5a87c00ec004a.web-security-academy.net/"


#---------------------------------- GET REQUEST
#res = requests.get(url)
#print(f"URL: {res.request.url}\n")
#print(f"Method: {res.request.method}\n")
#print(f"Body: {res.request.body}\n")
#print(f"status code: {res.status_code}\n")
#print(f"text: {res.text}\n")

#----------------------------------- POST REQUEST
payload = {"username": "hacking_*", "password": "12345"}
custom_headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Referer": "https://google.com" #we are make like came from google
}
#res2 = requests.post(url,  headers=custom_headers, data = {"isim": "ali"})

#print(f"URL: {res2.request.url}\n")
#print(f"Method: {res2.request.method}\n")
#print(f"Body: {res2.request.body}\n")
#print(f"durum kodu: {res2.status_code}\n")
#print(f"text: {res2.text}\n")
#print(f"bizim gönderdiğimiz başlıkar: {res2.request.headers}")

#----------------------------------- GET REQUEST HEADERS
#for key, value in res.request.headers.items():
#	print(f"{key}: {value}")

#----------------------------------- POST REQUEST HEADERS
#print(f"{res2.request.headers}")




