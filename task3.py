import hashlib

target = "b20f8b0405b88e2b0b50eb3356d34ba7"

def md5(text):
    return hashlib.md5(text.encode()).hexdigest()

for salt in range(10):
    salt_str = str(salt)

    for i in range(1000000):
        pin = str(i).zfill(6)

        h0 = salt_str + pin
        h1 = md5(h0)
        h2 = md5(h1)
        h3 = md5(h2)

        if h3 == target:
            print("PIN ditemukan:", pin)
            print("Salt ditemukan:", salt_str)
            break