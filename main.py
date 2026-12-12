import os

ENTRY = "I dropped your final interview at 'my greatest strength is—': 18 devices were on me, so I rebooted and let HR conclude your weakness was honesty."

OUT = os.environ.get('MAKEFUN_OUT', '/output')
os.makedirs(OUT, exist_ok=True)
for name in os.listdir(OUT):
    path = os.path.join(OUT, name)
    if os.path.isfile(path):
        os.remove(path)

assert 1 <= len(ENTRY) <= 200
assert '\n' not in ENTRY

with open(os.path.join(OUT, 'entry.txt'), 'w', encoding='utf-8', newline='') as f:
    f.write(ENTRY)
