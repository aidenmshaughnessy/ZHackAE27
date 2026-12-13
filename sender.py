import socket
import json
import argparse

PORT = 45831

parser = argparse.ArgumentParser()
parser.add_argument("--voice", default="Zarvox")
parser.add_argument("--text", default="")
parser.add_argument("--repeat", type=int, default=0)
parser.add_argument("--stop", action="store_true")

args = parser.parse_args()

if args.stop:
    message = {"command": "STOP"}
else:
    if not args.text.strip():
        parser.error("You need to provide --text")

    if not 0 <= args.repeat <= 30:
        parser.error("--repeat must be between 0 and 30")

    message = {
        "command": "SPEAK",
        "voice": args.voice,
        "text": args.text,
        "repeat": args.repeat
    }

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)

sock.sendto(
    json.dumps(message).encode(),
    ("255.255.255.255", PORT)
)

print("ZHAE27_File Sent")
sock.close()
