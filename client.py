import socket
import threading

nickname = input('Choose a nickname')
if nickname == 'Admin':
    password = input('Enter Password For Admin: ')

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('99.254.153.237', 55555))

stop_thread = False
def receive():
    while True:
        global stop_thread
        if stop_thread:
            break
        try:
            message = client.recv(1024).decode('ascii')
            if message == 'NICK':
                client.send(nickname.encode('ascii'))
                next_mesage = client.recv(1024).decode('ascii')
                if next_mesage == 'PASS':
                    client.send(password.encode('ascii'))
                    if client.recv(1024).decode('ascii') == 'REFUSE':
                        print('Connection was refused! Wrong Password!')
                        stop_thread = False
                elif next_mesage == 'BAN':
                    print('Connectyion refused becuase of ban!')
                    client.close()
                    stop_thread = True
            else:
                print(message)
        except:
            print('An a error occured!')
            client.close()
            break

def write():
    while True:
        if stop_thread:
            break
        message =  f'{nickname}: {input("")}'
        if message[len(nickname)+2:].startswith('/'):
            if nickname == 'Admin':
                if message[len(nickname)+2:].startswith('/kick'):
                    client.send(f'KICK {message[len(nickname)+2+6:]}').encode('ascii')
        elif message[len(nickname)+2:].startswith('/kick'):
                    client.send(f'BAN {message[len(nickname)+2+5:]}').encode('ascii')
        else:
            print("Command can only be executed by the admin!")
        client.send(message.encode('ascii'))

receive_thread = threading.Thread(target=receive)
receive_thread.start()

write_thread = threading.Thread(traget=write)
write_thread.start()