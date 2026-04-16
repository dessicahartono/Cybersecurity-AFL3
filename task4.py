import hashlib

target = "0110b96270248f746ecca06f1ce09746"

def md5(text):
    return hashlib.md5(text.encode()).hexdigest()

with open("pinlist.txt", "r") as file:
    for line in file:
        pin = line.strip()

        if md5(pin) == target:
            print("PIN ditemukan:", pin)
            break