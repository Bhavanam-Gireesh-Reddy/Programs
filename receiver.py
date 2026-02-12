# receiver.py
import socket
import pyperclip

# --- Configuration ---
# Use '0.0.0.0' to listen on all available network interfaces
HOST = '0.0.0.0' 
PORT = 65432  # Port to listen on (must match the sender)

def main():
    """
    Runs the server to listen for incoming data and copy it to the clipboard.
    """
    # Get the actual IP address for display purposes
    hostname = socket.gethostname()
    try:
        ip_address = socket.gethostbyname(hostname)
        print(f"✅ Server is running. Listening on IP: {ip_address}, Port: {PORT}")
    except socket.gaierror:
        print(f"✅ Server is running. Could not determine IP, but listening on Port: {PORT}")
        print("   (Ensure sender uses the correct IP address of this machine)")


    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen()
        print("\nWaiting for a connection...")
        
        while True:
            conn, addr = s.accept()
            with conn:
                print(f"🔗 Connected by {addr}")
                data_chunks = []
                while True:
                    chunk = conn.recv(1024) # Receive data in 1024-byte chunks
                    if not chunk:
                        break
                    data_chunks.append(chunk)
                
                # Decode the received bytes into a string
                received_data = b"".join(data_chunks).decode('utf-8')
                
                if received_data:
                    # Copy the received data to the clipboard
                    pyperclip.copy(received_data)
                    print(f"📋 Copied to clipboard: '{received_data[:50]}...'")
                else:
                    print("Received no data.")
                print("\nWaiting for the next connection...")

if __name__ == '__main__':
    main()