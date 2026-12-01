import sounddevice
import time

devices = sounddevice.query_devices()
input_device = sounddevice.query_devices(kind='input')
output_device = sounddevice.query_devices(kind='output')
samplerate = 44100



def callback(*args):
    return args

with sounddevice.Stream(samplerate=samplerate, callback=callback) as stream:
    while True:
        time.sleep(1)
        stream.callback()



while True:
    print("Beginning recording")
    recording = sounddevice.rec(int(5 * samplerate), samplerate=samplerate, channels=1)
    sounddevice.wait()

    print("Beginning Playback")
    sounddevice.play(recording)
    sounddevice.wait()


