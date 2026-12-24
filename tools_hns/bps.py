#!/usr/bin/env python3
"""BPS パッチを作る・当てる。 使い方: bps.py 元.gba 新.gba 出力.bps"""
import sys, zlib

def _enc(n):
    out = bytearray()
    while True:
        x = n & 0x7f; n >>= 7
        if n == 0:
            out.append(0x80 | x); return out
        out.append(x); n -= 1

def _dec(b, i):
    data = 0; shift = 1
    while True:
        x = b[i]; i += 1
        data += (x & 0x7f) * shift
        if x & 0x80: return data, i
        shift <<= 7; data += shift

def create(src, tgt):
    out = bytearray(b'BPS1') + _enc(len(src)) + _enc(len(tgt)) + _enc(0)
    n = len(tgt); i = 0; lit = bytearray()
    def flush():
        nonlocal lit
        if lit:
            out.extend(_enc(((len(lit) - 1) << 2) | 1)); out.extend(lit); lit = bytearray()
    last_rel = 0
    while i < n:
        # SourceRead: 同じ場所が同じなら
        j = i
        while j < n and j < len(src) and src[j] == tgt[j]: j += 1
        if j - i >= 8:
            flush(); out.extend(_enc(((j - i - 1) << 2) | 0)); i = j; continue
        # 同じバイトのくりかえし: TargetCopy
        j = i + 1
        while j < n and tgt[j] == tgt[i]: j += 1
        if j - i >= 32:
            lit.append(tgt[i]); flush()
            # TargetCopy: 1つまえから
            off = (i) - last_rel  # target read pointer relative
            out.extend(_enc(((j - i - 2) << 2) | 3))
            out.extend(_enc((abs(off) << 1) | (1 if off < 0 else 0)))
            last_rel = i + (j - i - 1)
            i = j; continue
        lit.append(tgt[i]); i += 1
    flush()
    out.extend(zlib.crc32(src).to_bytes(4, 'little'))
    out.extend(zlib.crc32(tgt).to_bytes(4, 'little'))
    out.extend(zlib.crc32(out).to_bytes(4, 'little'))
    return bytes(out)

def apply(src, p):
    assert p[:4] == b'BPS1'
    i = 4
    ss, i = _dec(p, i); ts, i = _dec(p, i); ms, i = _dec(p, i); i += ms
    assert ss == len(src) and zlib.crc32(src) == int.from_bytes(p[-12:-8], 'little')
    out = bytearray(ts); o = 0; sr = 0; tr = 0
    end = len(p) - 12
    while i < end:
        d, i = _dec(p, i); cmd = d & 3; L = (d >> 2) + 1
        if cmd == 0:
            out[o:o+L] = src[o:o+L]; o += L
        elif cmd == 1:
            out[o:o+L] = p[i:i+L]; i += L; o += L
        else:
            v, i = _dec(p, i); off = -(v >> 1) if v & 1 else (v >> 1)
            if cmd == 2:
                sr += off; out[o:o+L] = src[sr:sr+L]; sr += L; o += L
            else:
                tr += off
                for k in range(L): out[o] = out[tr]; o += 1; tr += 1
    assert zlib.crc32(out) == int.from_bytes(p[-8:-4], 'little')
    assert zlib.crc32(p[:-4]) == int.from_bytes(p[-4:], 'little')
    return bytes(out)

if __name__ == '__main__':
    s = open(sys.argv[1], 'rb').read(); t = open(sys.argv[2], 'rb').read()
    p = create(s, t); open(sys.argv[3], 'wb').write(p)
    assert apply(s, p) == t
    print('ok', len(p), '%08X' % zlib.crc32(t))
