import sounddevice
import socket
import numpy
from io import BytesIO

SAMPLERATE = 44100

class Client:
    def __init__(self, ip, port):
        self.server_address = (ip, port)
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        self.sock.bind(('0.0.0.0', 5006))
        self.sock.setblocking(False)

    def receive_and_transmit(self):
        with (sounddevice.OutputStream(samplerate=SAMPLERATE, callback=self._output_callback) as ostream, 
        sounddevice.InputStream(samplerate=SAMPLERATE, callback=self._input_callback) as istream):
            print("Connected")
            input()

    def _receive(self):
        try:
            data, addr = self.sock.recvfrom(65535)
            return numpy.load(BytesIO(data))
        except BlockingIOError:
            return None

    def _transmit(self, data):
        sound_bytes = BytesIO()
        numpy.save(sound_bytes, data, allow_pickle=True)
        self.sock.sendto(sound_bytes.getvalue(), self.server_address)

    def _input_callback(self, indata, frames, time, status):
        self._transmit(indata)

    def _output_callback(self, outdata, frames, time, status):
        received_data = self._receive()
        if received_data is not None:
            outdata[:] = received_data

if __name__ == "__main__":
    try:
        print("Starting up and such")
        Client('127.0.0.1', 5005).receive_and_transmit()
    except Exception as exc:
        print(exc)
    input()