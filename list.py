import os
import socket

app_path = os.path.dirname(os.path.realpath(__file__))
sock_path = app_path + '/var/huey.sock'

client = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
client.connect(sock_path)

message = 'list'
client.send(message.encode())

response = client.recv(1024 * 4).decode()

print(response)