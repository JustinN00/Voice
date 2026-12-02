import socket
import sounddevice
import numpy
from io import BytesIO

UDP_IP = 'localhost'
UDP_PORT = 5005

# sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
# sock.bind((UDP_IP, UDP_PORT))



class Receiver:
    def __init__(self):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind((UDP_IP, UDP_PORT))

    def receive_packet(self):
        data, addr = self.sock.recvfrom(65535)
        print(addr)
        return numpy.load(BytesIO(data))

receiver = Receiver()
def callback(outdata, frames, time, status) -> None:
    outdata[:] = receiver.receive_packet()


samplerate = 44100
with sounddevice.OutputStream(samplerate=samplerate, callback=callback):
    input()


