import socket  # подключаем модуль для работы с сокетами
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # создаём клиентский UDP-сокет (IPv4)
sock.sendto(bytes('hello, world', encoding='UTF-8'), ('127.0.0.1', 60000))  # отправляем байты UTF-8 на 127.0.0.1:60000
data, addr = sock.recvfrom(1024)  # принимаем ответ сервера (до 1024 байт) и его адрес
sock.close()  # закрываем сокет
print(data.decode('UTF-8'))  # декодируем ответ из UTF-8 и выводим на экран