#!/usr/bin/env python3
import socket
import json
import subprocess
import time
import signal

PORT = 45831
MAX_TEXT = 300
MAX_REPEAT = 30

running = True
speech = None
current_message = None
deadline = None

def stop():
    global speech, current_message, deadline

    if speech and speech.poll() is None:
        speech.terminate()

    speech = None
    current_message = None
    deadline = None

def shutdown(*args):
    global running
    running = False
    stop()

signal.signal(signal.SIGTERM, shutdown)
signal.signal(signal.SIGINT, shutdown)

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
sock.bind(("0.0.0.0", PORT))
sock.settimeout(0.2)

print("Voice Broadcast listener running")

while running:
    if current_message:
        if speech is None or speech.poll() is not None:
            speech = None

            if deadline is None or time.monotonic() < deadline:
                speech = subprocess.Popen([
                    "/usr/bin/say",
                    "-v", current_message["voice"],
                    current_message["text"]
                ])
            else:
                stop()

    try:
        data, address = sock.recvfrom(4096)
    except socket.timeout:
        continue

    try:
        msg = json.loads(data.decode())

        if msg.get("command") == "STOP":
            stop()
            continue

        if msg.get("command") != "SPEAK":
            continue

        voice = msg.get("voice")
        text = msg.get("text")
        repeat = msg.get("repeat", 0)

        if not isinstance(voice, str) or len(voice) > 80:
            continue

        if not isinstance(text, str) or not text.strip() or len(text) > MAX_TEXT:
            continue

        if type(repeat) not in (int, float) or not 0 <= repeat <= MAX_REPEAT:
            continue

        stop()

        current_message = {
            "voice": voice,
            "text": text
        }

        deadline = time.monotonic() + repeat if repeat else None

    except (ValueError, TypeError, KeyError):
        continue

stop()
sock.close()
