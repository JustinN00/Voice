import sounddevice

devices = sounddevice.query_devices()
input_device = sounddevice.query_devices(kind='input')
output_device = sounddevice.query_devices(kind='output')
samplerate = 44100

print("Beginning recording")
recording = sounddevice.rec(int(5 * samplerate), samplerate=samplerate, channels=1)
sounddevice.wait()

print("Beginning Playback")
sounddevice.play(recording)


