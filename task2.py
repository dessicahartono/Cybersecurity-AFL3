import hashlib

target = "8d4c531eb4b0f54df72aa6839abbeaec"

def md5(text):
    return hashlib.md5(text.encode()).hexdigest()

for salt in range(10):  # 0–9
    salt_str = str(salt)

    for i in range(1000000):  # 000000–999999
        pin = str(i).zfill(6)

        data = salt_str + pin

        if md5(data) == target:
            print("PIN ditemukan:", pin)
            print("Salt ditemukan:", salt_str)
            break