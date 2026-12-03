import os
import math
import wave
import struct
import random

OUTPUT = "assets/audio"
RATE = 22050

os.makedirs(OUTPUT, exist_ok=True)
random.seed(42)


def save_wav(filename, samples):
    peak = max(max(abs(x) for x in samples), 0.000001)
    scale = min(0.9 / peak, 1.0)

    with wave.open(os.path.join(OUTPUT, filename), "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(RATE)

        frames = bytearray()

        for sample in samples:
            value = max(-1, min(1, sample * scale))
            frames.extend(struct.pack("<h", int(value * 32767)))

        f.writeframes(frames)


def tone(freq, duration, volume=0.3, decay=1.5):
    count = int(RATE * duration)
    result = []

    for i in range(count):
        t = i / RATE
        envelope = (1 - i / count) ** decay
        value = math.sin(2 * math.pi * freq * t)
        result.append(volume * envelope * value)

    return result


def effect(frequencies, duration, volume=0.3):
    count = int(RATE * duration)
    result = []

    for i in range(count):
        t = i / RATE
        p = i / max(count - 1, 1)

        freq = frequencies[0] + (
            frequencies[-1] - frequencies[0]
        ) * p

        envelope = (1 - p) ** 1.6
        value = math.sin(2 * math.pi * freq * t)

        result.append(volume * envelope * value)

    return result


def music(filename, bpm, gameplay=False):
    duration = 16
    total = RATE * duration
    result = [0.0] * total

    beat = 60 / bpm

    chords = [
        [110, 130.81, 164.81],
        [87.31, 110, 130.81],
        [98, 123.47, 146.83],
        [73.42, 87.31, 110],
    ]

    for bar in range(8):
        chord = chords[(bar // 2) % 4]
        start_time = bar * beat * 2

        for freq in chord:
            samples = tone(freq, beat * 2, 0.07, 0.2)
            start = int(start_time * RATE)

            for j, value in enumerate(samples):
                if start + j < total:
                    result[start + j] += value

        melody = [chord[0] * 2, chord[1] * 2,
                  chord[2] * 2, chord[1] * 2]

        for k, freq in enumerate(melody):
            samples = tone(
                freq, beat / 2 * 0.9,
                0.10 if gameplay else 0.075,
                1.2
            )

            start = int((start_time + k * beat / 2) * RATE)

            for j, value in enumerate(samples):
                if start + j < total:
                    result[start + j] += value

    fade = int(RATE * 0.2)

    for i in range(fade):
        result[i] *= i / fade
        result[-1-i] *= i / fade

    save_wav(filename, result)


# Background music
music("menu_music.wav", 98)
music("game_music.wav", 124, gameplay=True)

# Action sound effects
save_wav("click.wav", effect([900, 700], 0.08))
save_wav("start.wav", effect([330, 494, 659, 988], 0.5))
save_wav("eat.wav", effect([750, 1100], 0.10))
save_wav("powerup.wav", effect([440, 660, 880, 1320], 0.7))
save_wav("victory.wav", effect([523, 659, 784, 1047], 1.2))
save_wav("game_over.wav", effect([660, 494, 330, 196], 1.0))

print("\nAUDIO ASSETS CREATED SUCCESSFULLY!")

for filename in sorted(os.listdir(OUTPUT)):
    print(" -", filename)
