# Jana assets/taps.wav: ketukan lembut "tok-tok" setiap kali teks masuk. Guna: python3 taps.py
import math, random, struct, wave
R = 48000
buf = [0.0] * (R * 15)
rng = random.Random(7)
def tap(t, f, vol):
    for i in range(int(R * 0.09)):
        x = i / R
        body = math.sin(2 * math.pi * f * x) * math.exp(-x * 70)
        click = rng.uniform(-1, 1) * math.exp(-x * 600)
        buf[int(t * R) + i] += vol * (body + 0.45 * click) * min(1, i / 24)
for t in (0.05, 3.0, 5.0, 8.0, 10.0, 12.0):
    tap(t, 820, 0.55)
    tap(t + 0.16, 1040, 0.45)
with wave.open("assets/taps.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(R)
    w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v)) * 32767)) for v in buf))
