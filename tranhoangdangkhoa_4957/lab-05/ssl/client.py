import socket
import ssl

def main():
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_CLIENT)
    context.check_hostname = False
    context.verify_mode = ssl.CERT_NONE

    raw_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    secure_socket = context.wrap_socket(raw_socket, server_hostname='localhost')

    try:
        secure_socket.connect(('localhost', 8443))
        
        # Vòng lặp cho phép gõ tin nhắn liên tục từ bàn phím
        while True:
            msg = input("Nhập tin nhắn: ")
            if not msg:
                continue
            if msg.lower() == 'exit':  # Gõ 'exit' để thoát chương trình
                break
                
            secure_socket.write(msg.encode('utf-8'))
            
            # Nhận phản hồi xác nhận từ phía Server
            response = secure_socket.read(1024)
            print(response.decode('utf-8'))
            
    except Exception as e:
        print(f"Lỗi: {e}")
    finally:
        secure_socket.close()

if __name__ == "__main__":
    main()