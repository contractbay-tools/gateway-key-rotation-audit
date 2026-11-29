import os

KEYS_FILE = os.environ.get("KEYS_FILE", "/etc/gateway/keys")

def load():
    with open(KEYS_FILE) as f:
        return [l.strip() for l in f if l.strip()]

if __name__ == "__main__":
    print({"keys": len(load())})
