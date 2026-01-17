import time
import sys

RESET  = "\033[0m"
CYAN   = "\033[96m"
YELLOW = "\033[93m"
RED    = "\033[91m"

lyrics = [
    CYAN + "Jaa padosi ke chulhe se aag lei lay" + RESET,
    YELLOW + "Beedi jalai layyyyy" + RESET,
    CYAN + "Jigar se piyaaa" + RESET,
    RED + "Jigar maa badi aag hai" + RESET,
]

timestamps = [0, 6, 10, 14]

typing_speed = 0.05
start = time.time()

for ts, line in zip(timestamps, lyrics):
    now = time.time() - start
    wait = ts - now
    if wait > 0:
        time.sleep(wait)

    for ch in line:
        sys.stdout.write(ch)
        sys.stdout.flush()
        time.sleep(typing_speed)
    print()
