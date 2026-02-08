import socket
import threading
from crypto_utils import decrypt_message

# Configuration
HOST = '127.0.0.1'
PORT = 9999

clients = []

def broadcast(message, _sender_socket):
    """Sends a message to all clients except the sender."""
    for client in clients:
        if client != _sender_socket:
            try:
                client.send(message)
            except:
                clients.remove(client)

def handle_client(client_socket):
    while True:
        try:
            # Receive encrypted data (1024 bytes buffer)
            encrypted_msg = client_socket.recv(1024)
            if not encrypted_msg:
                break

            # --- THE UNIQUE "VISUAL PROOF" ---
            # We display the raw HEX of the encrypted packet.
            # This proves to the viewer that the data is unreadable on the wire.
            print(f"\n[ENCRYPTED TRAFFIC]: {encrypted_msg.hex()[:60]}...")

            # Decrypt locally just to log what happened for the admin
            decrypted_text = decrypt_message(encrypted_msg)
            print(f"[SERVER LOG] Decoded: {decrypted_text}")

            # Broadcast the ENCRYPTED message to others
            # (The server passes it along without needing to re-encrypt)
            broadcast(encrypted_msg, client_socket)

        except:
            clients.remove(client_socket)
            break

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"[*] Secure Server listening on {HOST}:{PORT}")
    print("[*] ENCRYPTION MODE: AES-256-GCM")
    print("[*] Visualizing raw ciphertext traffic below...\n")

    while True:
        client, addr = server.accept()
        print(f"[+] New Connection: {addr}")
        clients.append(client)
        thread = threading.Thread(target=handle_client, args=(client,))
        thread.start()

if __name__ == '__main__':
    start_server()