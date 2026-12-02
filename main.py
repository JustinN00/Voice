import sounddevice
from transmitter import Transmitter as tns
from io import BytesIO
import numpy

devices = sounddevice.query_devices()
input_device = sounddevice.query_devices(kind='input')
output_device = sounddevice.query_devices(kind='output')
samplerate = 44100


transmitter = tns()


def callback(indata, frames, time, status) -> None:
    print(indata)
    sound_bytes = BytesIO()
    numpy.save(sound_bytes, indata, allow_pickle=True)

    transmitter.send_packet(sound_bytes.getvalue())
    

with sounddevice.InputStream(samplerate=samplerate, callback=callback) as stream:
    input()
