import socket
from time import time
from colorama import Fore, init
import math

init(autoreset=True) 
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

s.connect(('26.92.69.208', 8000))

data = str('').encode()

file = r'dist\test.exe'
s.send(file.encode())

answ = int(s.recv(10).decode())
if answ != 1: exit(f'Что то пошле не так, ошибка [ {answ} ]')


frame_count = float(s.recv(1024).decode())
frame_size = int(s.recv(1024).decode())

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
        print(f'\nВремени затрачено    : {round(time_all)} секунд {round((time_all - round(time_all))*100)} милисекунд')
        break
    data += frame
    end = time()

    k += 1

    time_all += end-start
    speed = round((frame_size / 1024) / (end-start), 1)
    procent = round(k/frame_count * 50)
    if last != procent:
        if 0 <= procent < 10:
            prefix = Fore.RED
        print(f"\rПроцес выполнения    : {procent*'━':50s} | {speed} Кб/С ", end="")
        last = procent
    
    

open('test.exe', 'wb').write(data)