import socket
import ssl

def main():
    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    # Đọc file chứng chỉ và khóa bảo mật từ thư mục hiện tại của bạn
    context.load_cert_chain(certfile="server-cert.crt", keyfile="certificates/server-key.key")

    bind_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    bind_socket.bind(('localhost', 8443))
    bind_socket.listen(5)
    
    print("Server đang chờ kết nối...")

    while True:
        try:
            newsocket, fromaddr = bind_socket.accept()
            connstream = context.wrap_socket(newsocket, server_side=True)
            print(f"Đã kết nối với: {fromaddr}")
            
            # Vòng lặp giữ kết nối để nhận tin nhắn liên tục từ Client này
            while True:
                data = connstream.read(1024)
                if not data:
                    break  # Client ngắt kết nối thì thoát vòng lặp trong
                
                message = data.decode('utf-8')
                print(f"Nhận: {message}")
                
                # Phản hồi lại cho Client đúng nội dung nhận được để xác nhận
                connstream.write(f"Server đã nhận: {message}".encode('utf-8'))
                
        except Exception as e:
            print(f"Lỗi kết nối: {e}")
        finally:
            if 'connstream' in locals():
                connstream.close()

if __name__ == "__main__":
    main()