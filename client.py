import socket
import threading
import sys
from crypto_utils import encrypt_message, decrypt_message

HOST = '127.0.0.1'
PORT = 9999

# ANSI Colors for terminal UI
GREEN = "\033[92m"
BLUE = "\033[94m"
RESET = "\033[0m"

def receive_messages(client_socket):
    while True:
        try:
            encrypted_msg = client_socket.recv(1024)
            if not encrypted_msg:
                break
            
            # Decrypt the incoming message
            plain_text = decrypt_message(encrypted_msg)
            
            # \r clears the current line so the prompt doesn't get messy
            sys.stdout.write(f"\r{BLUE}{plain_text}{RESET}\n")
            sys.stdout.write(f"{GREEN}You: {RESET}")
            sys.stdout.flush()
        except:
            print("Connection lost.")
            client_socket.close()
            break

def start_client():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        client.connect((HOST, PORT))
    except ConnectionRefusedError:
        print("Server is offline.")
        return

    nickname = input("Choose a codename: ")
    
    # Start a thread to listen for incoming messages
    thread = threading.Thread(target=receive_messages, args=(client,))
    thread.start()

    print(f"[*] Connected. {GREEN}Type and press enter to send.{RESET}")
    sys.stdout.write(f"{GREEN}You: {RESET}")
    sys.stdout.flush()

    while True:
        msg_content = input()
        if msg_content.lower() == 'exit':
            break
        
        full_msg = f"{nickname}: {msg_content}"
        
        # Encrypt locally before sending
        encrypted_packet = encrypt_message(full_msg)
        client.send(encrypted_packet)

        # Re-print prompt
        sys.stdout.write(f"{GREEN}You: {RESET}")
        sys.stdout.flush()

if __name__ == '__main__':
    start_client()