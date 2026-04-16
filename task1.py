import hashlib

target = "0110b96270248f746ecca06f1ce09746"

def md5(text):
    return hashlib.md5(text.encode()).hexdigest()

for i in range(1000000):
    pin = str(i).zfill(6)

    if md5(pin) == target:
        print("PIN ditemukan:", pin)
        break