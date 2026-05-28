import socket
import os


white_list = [r'file_sender\dist\test.exe']

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

ip = socket.gethostbyname(socket.gethostname())

s.bind((ip, 8000))
s.listen(10)

step = 10000
while True:
    try:
        conn, addr = s.accept()
        print(f'connected from {addr}')

        path = conn.recv(1024).decode(encoding='utf-16')
        print(f'file {path}')
        if path in white_list:
            print('in white list!')
            conn.send(str('1').encode(encoding='utf-16'))
        else:
            print('denied, path not in white list')
            conn.send(str('0').encode(encoding='utf-16'))
            continue

        size = os.path.getsize(path)
        data = open(path, 'rb').read()

        f_count = size/step

        conn.send(str(f_count).encode(encoding='utf-16'))
        conn.send(str(step).encode(encoding='utf-16'))

        for i in range(0, size, step):
            conn.send(data[i:i+step])
        else:
            conn.send(b'')

        conn.close()
    except Exception as e:
        print(e)
