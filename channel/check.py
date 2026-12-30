from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
FLOOR = 1002018
def validate(release=False):
    version = (ROOT / 'Telegram/SourceFiles/core/version.h').read_text()
    n = int(re.search(r'AppVersion = (\d+);', version)[1])
    if release and n <= FLOOR:
        raise ValueError(f'Blocked release {n}. Need newer upstream sources than {FLOOR}')
    rc = (ROOT / 'Telegram/Resources/winrc/Telegram.rc').read_text()
    major, minor, patch, _ = map(int, re.search(r'FILEVERSION\s+([\d,]+)', rc)[1].split(','))
    if major * 1000000 + minor * 1000 + patch != n:
        raise ValueError('Windows version mismatch')
    return n

if __name__ == '__main__':
    print(validate('--release' in sys.argv))
