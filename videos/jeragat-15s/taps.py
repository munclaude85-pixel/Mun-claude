# Jana assets/taps.wav: bunyi "pop" lembut setiap kali teks masuk. Guna: python3 taps.py
import math, struct, wave
R = 48000
buf = [0.0] * (R * 15)
def pop(t, vol=0.6):
    phase, n = 0.0, int(R * 0.12)
    for i in range(n):
        x = i / R
        phase += 2 * math.pi * (320 + 620 * min(1, x / 0.05)) / R
        env = min(1, x / 0.006) * math.exp(-max(0, x - 0.006) * 45)
        buf[int(t * R) + i] += vol * math.sin(phase) * env
for t in (0.05, 3.0, 5.0, 8.0, 10.0, 12.0):
    pop(t)
with wave.open("assets/taps.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(R)
    w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v)) * 32767)) for v in buf))
