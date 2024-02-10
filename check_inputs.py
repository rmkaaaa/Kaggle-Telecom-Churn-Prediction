from pathlib import Path
from hashlib import sha256

root = Path(__file__).resolve().parent
for line in (root / 'inputs.sha256').read_text().splitlines():
    expected, name = line.split('  ')
    if sha256((root / name).read_bytes()).hexdigest() != expected:
        raise ValueError(f'Unexpected file: {name}')
    print(name, 'OK')
