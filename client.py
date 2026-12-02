import sounddevice
import socket
import numpy
from io import BytesIO

SAMPLERATE = 44100

class Client:
    def __init__(self, ip, port):
        self.server_address = (ip, port)
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.setblocking(False)

    def receive_and_transmit(self):
        with sounddevice.Stream(samplerate=SAMPLERATE, callback=self._callback) as stream:
            input()

    def _receive(self):
        try:
            data, addr = self.sock.recvfrom(65535)
            print("Got data")
            return numpy.load(BytesIO(data))
        except BlockingIOError:
            return None

    def _transmit(self, data):
        sound_bytes = BytesIO()
        numpy.save(sound_bytes, data, allow_pickle=True)
        self.sock.sendto(sound_bytes.getvalue(), self.server_address)

    def _callback(self, indata, outdata, frames, time, status):
        self._transmit(indata)
        if received_data := self._receive() is not None:
            outdata[:] = received_data

if __name__ == "__main__":
    Client('localhost', 5005).receive_and_transmit()