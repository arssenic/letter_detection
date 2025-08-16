import itertools
import string
from hashlib import sha256
from multiprocessing import Pool, cpu_count

EXPECTED_HASH = "8acb1410c5af0ff76da758b9a0178c8efe34ba3f9d80417c849b3f3911799586"
SALT = "d248fac4a4e8a0460e2b3f87ba6ee455"

base = list("MONKEYMINOPOND")
letters = string.ascii_uppercase

def check_word(word):
    """Check if the hashed word matches the expected hash."""
    return sha256((word + SALT).encode()).hexdigest() == EXPECTED_HASH

def try_variations(args):
    """Try all combinations for given positions."""
    positions, base = args
    for replacement in itertools.product(letters, repeat=len(positions)):
        if all(replacement[i] != base[positions[i]] for i in range(len(positions))):
            candidate = base.copy()
            for idx, pos in enumerate(positions):
                candidate[pos] = replacement[idx]
            word = "".join(candidate)
            if check_word(word):
                return word
    return None

def search(up_to_changes=3):
    """Search for up to N letter changes."""
    with Pool(cpu_count()) as pool:
        for changes in range(1, up_to_changes + 1):
            print(f"[*] Trying {changes} letter changes...")
            tasks = [(pos_combo, base) for pos_combo in itertools.combinations(range(len(base)), changes)]
            for result in pool.imap_unordered(try_variations, tasks):
                if result:
                    pool.terminate()
                    return result
    return None

if __name__ == "__main__":
    match = search(3)
    if match:
        print(f"[+] Match found: {match}")
    else:
        print("[-] No match found up to 3 changes.")
