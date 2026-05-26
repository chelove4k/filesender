import socket
import os


white_list = [r'dist\test.exe']

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.bind(('26.92.69.208', 8000))
s.listen(10)

step = 10000
while True:
    try:
        conn, addr = s.accept()
        print(f'connected from {addr}')

        path = conn.recv(1024).decode()
        print(f'file {path}')
        if path in white_list:
            print('in white list!')
            conn.send(b'1')
        else:
            print('denied, path not in white list')
            conn.send(b'0')
            continue

        size = os.path.getsize(path)
        data = open(path, 'rb').read()

        f_count = size/step

        conn.send(str(f_count).encode())
        conn.send(str(step).encode())

        for i in range(0, size, step):
            conn.send(data[i:i+step])
        else:
            conn.send(b'')

        conn.close()
    except Exception as e:
        print(e)