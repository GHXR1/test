import webbrowser
import base64

print("helloworld")

encrypted_url = "aHR0cHM6Ly93d3cuYmlsaWJpbGkuY29tL3ZpZGVvL0JWMUdKNDExeDdoNy8="

decoded_url = base64.b64decode(encrypted_url).decode()
webbrowser.open(decoded_url)
