# bps.py make SRC DST OUT / apply SRC PATCH OUT
import sys, zlib
def enc(n):
    out = bytearray()
    while True:
        x = n & 0x7f; n >>= 7
        if n == 0: out.append(0x80 | x); break
        out.append(x); n -= 1
    return bytes(out)
def dec(b, i):
    data = 0; shift = 1
    while True:
        x = b[i]; i += 1
        data += (x & 0x7f) * shift
        if x & 0x80: return data, i
        shift <<= 7; data += shift
def make(src, dst):
    out = bytearray(b'BPS1') + enc(len(src)) + enc(len(dst)) + enc(0)
    i = 0; n = len(dst)
    while i < n:
        same = i < len(src) and src[i] == dst[i]
        j = i
        while j < n and (j < len(src) and src[j] == dst[j]) == same: j += 1
        L = j - i
        if same: out += enc(((L - 1) << 2) | 0)
        else: out += enc(((L - 1) << 2) | 1) + dst[i:j]
        i = j
    out += zlib.crc32(src).to_bytes(4, 'little') + zlib.crc32(dst).to_bytes(4, 'little')
    out += zlib.crc32(out).to_bytes(4, 'little')
    return bytes(out)
def apply(src, p):
    assert p[:4] == b'BPS1'
    i = 4; ss, i = dec(p, i); ts, i = dec(p, i); ms, i = dec(p, i); i += ms
    assert zlib.crc32(src) == int.from_bytes(p[-12:-8], 'little'), 'source crc'
    out = bytearray(); end = len(p) - 12
    while i < end:
        d, i = dec(p, i); L = (d >> 2) + 1; m = d & 3
        if m == 0: out += src[len(out):len(out) + L]
        elif m == 1: out += p[i:i + L]; i += L
        else: raise Exception('unsupported')
    assert zlib.crc32(out) == int.from_bytes(p[-8:-4], 'little')
    return bytes(out)
if __name__ == '__main__':
    if sys.argv[1] == 'make':
        open(sys.argv[4], 'wb').write(make(open(sys.argv[2], 'rb').read(), open(sys.argv[3], 'rb').read()))
    else:
        open(sys.argv[4], 'wb').write(apply(open(sys.argv[2], 'rb').read(), open(sys.argv[3], 'rb').read()))
