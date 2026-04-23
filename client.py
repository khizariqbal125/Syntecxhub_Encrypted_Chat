import socket
from cryptography.fernet import Fernet

key = b'vS-O7Jp4W-v6V_S_8_K1W-Q7L0Z7y_vS-O7Jp4W-v6U=' 
cipher = Fernet(key)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('127.0.0.1', 9999))

while True:
    msg = input("Apna message likhen: ")
    # Message ko lock (encrypt) karna
    encrypted_msg = cipher.encrypt(msg.encode())
    client.send(encrypted_msg)
    print(f"Encrypted hokar gaya: {encrypted_msg}")

