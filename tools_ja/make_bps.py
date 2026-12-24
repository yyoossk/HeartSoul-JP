# BPS パッチを つくる（32MB の ROM 用。.ips では つくれない。UniPatcher で あてる）
#   python3 tools_ja/make_bps.py <元の ROM> <パッチ後の ROM> <出力.bps>
#   つくった あと、じぶんで あてなおして パッチ後の CRC32 と おなじか たしかめる
import sys, zlib, struct

def vint(n):
    out = bytearray()
    while True:
        x = n & 0x7f; n >>= 7
        if n == 0:
            out.append(0x80 | x); return bytes(out)
        out.append(x); n -= 1

RUN = 24

def make(src, dst):
    out = bytearray(b'BPS1') + vint(len(src)) + vint(len(dst)) + vint(0)
    n = len(dst); ls = len(src); tcur = 0
    def cmd(kind, length): out.extend(vint(((length - 1) << 2) | kind))
    def literal(j, end):
        nonlocal tcur
        while j < end:
            b = dst[j]; k = j
            while k < end and dst[k] == b: k += 1
            if k - j >= RUN:
                # 1バイト かいて、のこりは その 1バイトから くりかえし コピー（TargetCopy）
                cmd(1, 1); out.append(b)
                rel = j - tcur
                cmd(3, k - j - 1); out.extend(vint((abs(rel) << 1) | (1 if rel < 0 else 0)))
                tcur = j + (k - j - 1)
                j = k
            else:
                e = j
                while e < end:
                    b2 = dst[e]; k2 = e
                    while k2 < end and dst[k2] == b2: k2 += 1
                    if k2 - e >= RUN: break
                    e = k2
                cmd(1, e - j); out.extend(dst[j:e]); j = e
    i = 0; lit = None
    while i < n:
        if i < ls and src[i] == dst[i]:
            k = i
            while k < n and k < ls and src[k] == dst[k]: k += 1
            if k - i >= 8:
                if lit is not None: literal(lit, i); lit = None
                cmd(0, k - i); i = k; continue
            if lit is None: lit = i
            i = k; continue
        if lit is None: lit = i
        i += 1
    if lit is not None: literal(lit, n)
    out.extend(struct.pack('<I', zlib.crc32(src) & 0xffffffff))
    out.extend(struct.pack('<I', zlib.crc32(dst) & 0xffffffff))
    out.extend(struct.pack('<I', zlib.crc32(out) & 0xffffffff))
    return bytes(out)

def apply(src, patch):
    assert patch[:4] == b'BPS1'
    assert struct.unpack('<I', patch[-4:])[0] == zlib.crc32(patch[:-4]) & 0xffffffff
    p = 4
    def rd():
        nonlocal p
        data = 0; shift = 1
        while True:
            x = patch[p]; p += 1
            data += (x & 0x7f) * shift
            if x & 0x80: return data
            shift <<= 7; data += shift
    ss = rd(); ts = rd(); ms = rd(); p += ms
    dst = bytearray(ts); o = 0; sr = 0; tr = 0
    end = len(patch) - 12
    while p < end:
        d = rd(); kind = d & 3; ln = (d >> 2) + 1
        if kind == 0:
            dst[o:o + ln] = src[o:o + ln]; o += ln
        elif kind == 1:
            dst[o:o + ln] = patch[p:p + ln]; p += ln; o += ln
        elif kind == 2:
            v = rd(); sr += (-1 if v & 1 else 1) * (v >> 1)
            dst[o:o + ln] = src[sr:sr + ln]; sr += ln; o += ln
        else:
            v = rd(); tr += (-1 if v & 1 else 1) * (v >> 1)
            for _ in range(ln):
                dst[o] = dst[tr]; o += 1; tr += 1
    return bytes(dst)

if __name__ == '__main__':
    src = open(sys.argv[1], 'rb').read(); dst = open(sys.argv[2], 'rb').read()
    pt = make(src, dst)
    open(sys.argv[3], 'wb').write(pt)
    chk = apply(src, pt)
    print('size', len(pt), 'ok', chk == dst, 'crc %08X' % (zlib.crc32(chk) & 0xffffffff))
