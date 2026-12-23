import socket  # подключаем модуль для работы с сокетами
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)  # создаём UDP-сокет (IPv4)
sock.bind(('127.0.0.1', 60000))  # привязываем сокет к localhost и порту 60000
print('UDP-сервер запущен и ждёт сообщение...')  # выводим статус запуска сервера
data, addr = sock.recvfrom(1024)  # принимаем датаграмму (до 1024 байт) и адрес клиента
print('received from:', addr)  # выводим адрес и порт отправителя
print(data.decode('UTF-8'))  # декодируем байты из UTF-8 и выводим в консоль
sock.sendto(data.upper(), addr)  # переводим текст в верхний регистр и отправляем обратно
sock.close()  # закрываем сокет сервера