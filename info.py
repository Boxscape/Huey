import argparse
import os
import socket

parser = argparse.ArgumentParser(allow_abbrev=False)
parser.add_argument("device_address", help="The address of the device you want to execute the action for.")
args = parser.parse_args()

app_path = os.path.dirname(os.path.realpath(__file__))
sock_path = app_path + '/var/huey.sock'

client = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
client.connect(sock_path)

message = f"{args.device_address}|info"

client.send(message.encode())

response = client.recv(1024).decode()

print(response)