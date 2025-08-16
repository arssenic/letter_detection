import itertools
from hashlib import sha256

EXPECTED_HASH = "8acb1410c5af0ff76da758b9a0178c8efe34ba3f9d80417c849b3f3911799586"
SALT = "d248fac4a4e8a0460e2b3f87ba6ee455"

def check_guess(guess):
    return sha256((guess + SALT).encode()).hexdigest() == EXPECTED_HASH

alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

for length in range(3, 6):  # try lengths 3, 4, 5
    for combo in itertools.product(alphabet, repeat=length):
        guess = "".join(combo)
        if check_guess(guess):
            print(f"[+] Found match: {guess}")
            exit()

print("[-] No match found for length 3–5.")
