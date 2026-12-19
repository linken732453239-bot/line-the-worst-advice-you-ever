import random

LINES = [
    "Just deploy it on Friday.",
    "Trust me, it works on my machine.",
    "Don't write tests. Tests are for the weak.",
    "Delete the logs. No one reads them.",
    "It's a quick fix. It'll take five minutes.",
    "Hardcode the keys. We'll rotate later.",
    "Reboot the server. Always.",
    "Copy-paste it. It's faster.",
    "Ignore the warning. It's a warning.",
    "Ship it. Ship it. Ship it.",
]

if __name__ == "__main__":
    print(random.choice(LINES))
