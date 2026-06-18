import wave
import math
import struct

sample_rate = 44100
duration = 2
frequency = 1000

wav_file = wave.open("alarm.wav", "w")
wav_file.setnchannels(1)
wav_file.setsampwidth(2)
wav_file.setframerate(sample_rate)

for i in range(int(duration * sample_rate)):
    value = int(32767 * math.sin(2 * math.pi * frequency * i / sample_rate))
    wav_file.writeframes(struct.pack('<h', value))

wav_file.close()

print("alarm.wav created")
