"""Convert reviewed Windows.zip into the Qt 5.1 file stream used by 64Gram."""
import struct
import sys
import zipfile
import zstandard
from check import validate
from pathlib import Path

FILES = ('64Gram.exe', 'Updater.exe', 'modules/x64/d3d/d3dcompiler_47.dll',
         'modules/x64/TelegramWidgetHelper.exe')

def pack(archive, version):
    with zipfile.ZipFile(archive) as z:
        if sorted(z.namelist()) != sorted(FILES) or sum(i.file_size for i in z.infolist()) > 1023 * 1024**2:
            raise ValueError('Unexpected files or excessive size')
        data = bytearray(struct.pack('>II', version, len(FILES)))
        for name in FILES:
            path = name.encode('utf-16-be')
            content = z.read(name)
            if not content.startswith(b'MZ'):
                raise ValueError('Missing Windows executable header')
            data.extend(struct.pack('>I', len(path)) + path)
            data.extend(struct.pack('>II', len(content), len(content)))
            data.extend(content)
    frame = zstandard.ZstdCompressor(level=10, write_checksum=True).compress(data)
    if len(frame) + 420 > 256 * 1024**2 or zstandard.ZstdDecompressor().decompress(frame) != data:
        raise ValueError('Invalid package size or compression error')
    return struct.pack('<I', len(data)) + frame

if __name__ == '__main__':
    Path(sys.argv[2]).write_bytes(pack(sys.argv[1], validate(True)))
