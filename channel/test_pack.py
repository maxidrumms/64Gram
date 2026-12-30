import io
import struct
import unittest
import zipfile
import zstandard
from pack import pack, FILES

class PackageTest(unittest.TestCase):
    def test_roundtrip(self):
        archive = io.BytesIO()
        with zipfile.ZipFile(archive, 'w') as z:
            for name in FILES:
                z.writestr(name, b'MZtest')
        body = pack(archive, 1002019)
        data = zstandard.ZstdDecompressor().decompress(body[4:])
        self.assertEqual(len(data), int.from_bytes(body[:4], 'little'))
        self.assertEqual(struct.unpack('>II', data[:8]), (1002019, 4))
        offset = 8
        for name in FILES:
            size = int.from_bytes(data[offset:offset+4], 'big')
            offset += 4
            self.assertEqual(data[offset:offset+size].decode('utf-16-be'), name)
            offset += size
            self.assertEqual(struct.unpack('>II', data[offset:offset+8]), (6, 6))
            self.assertEqual(data[offset+8:offset+14], b'MZtest')
            offset += 14
        self.assertEqual(offset, len(data))
        with zipfile.ZipFile(archive, 'a') as z:
            z.writestr('tdata/forbidden', b'')
        with self.assertRaises(ValueError):
            pack(archive, 1002019)

if __name__ == '__main__':
    unittest.main()
