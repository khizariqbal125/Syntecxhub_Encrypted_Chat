import socket
from cryptography.fernet import Fernet

# Ye key dono files mein bilkul ek jaisi honi chahiye
key = b'vS-O7Jp4W-v6V_S_8_K1W-Q7L0Z7y_vS-O7Jp4W-v6U=' 
cipher = Fernet(key)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('0.0.0.0', 9999))
server.listen(1)
print("Server start ho gaya... Intezar kar raha hai...")

conn, addr = server.accept()
print(f"Connection mil gaya: {addr}")

while True:
    data = conn.recv(1024)
    if not data: break
    
    # Message ko unlock (decrypt) karna
    decrypted = cipher.decrypt(data).decode()
    print(f"Encrypted message mila: {data}")
    print(f"Asli Message: {decrypted}")

conn.close()
