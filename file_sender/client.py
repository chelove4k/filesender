import socket
from time import time
import math


s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

ip = input('Enter IP:\n>> ')

s.connect((ip, 8000))

data = bytearray()

file = r'file_sender\dist\test.exe'
s.send(file.encode(encoding='utf-16'))

answ = int(s.recv(10).decode(encoding='utf-16'))
if answ != 1: exit(f'Что то пошле не так, ошибка [ {answ} ]')


frame_count = float(s.recv(1024).decode(encoding='utf-16'))
frame_size = int(s.recv(1024).decode(encoding='utf-16'))

print(f'Колличество фреймов  : {math.ceil(frame_count)}')
print(f'Размер одного фрейма : {frame_size}')

k = 0
last = None
time_all = 0
while True:
    start = time()
    frame = s.recv(frame_size)
    # print(len(frame))
    if frame == b'':
        print(f'\nВремени затрачено    : {round(time_all)} секунд {abs(round((time_all - round(time_all))*100))} милисекунд')
        break
    data += frame
    end = time()

    k += 1

    time_all += end-start
    speed = round((frame_size / 1024) / (end-start), 1)
    procent = round(k/frame_count * 50)
    if last != procent:
        print(f"\rПроцес выполнения    : {procent*'━':50s} | {speed} Кб/С ", end="")
        last = procent
    
    

open('test.exe', 'wb').write(data)
input('Нажмите для продолжения...')
