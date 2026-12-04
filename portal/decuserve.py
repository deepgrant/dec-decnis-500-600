"""Read the primary RMS data-bucket chain and VAX Notes item records.

Note keys, continuation markers and item identifiers follow the distributed
RNOTES reader. This implementation handles the two RMS encodings in this dump.
"""

import struct
from pathlib import PurePosixPath

U16 = struct.Struct("<H")
U32 = struct.Struct("<I")
EPOCH = 35067168000000000


def expand_record(record):
    # The primary four-byte key is stored literally. Each compressed run has
    # a literal length, the literal bytes, and a repeat count for its last byte.
    data = bytearray(record[:4])
    pos = 4
    while pos < len(record):
        (size,) = U16.unpack_from(record, pos)
        pos += 2
        data.extend(record[pos : pos + size])
        pos += size
        data.extend(data[-1:] * record[pos])
        pos += 1
    return bytes(data)


def primary_records(data):
    (bucket,) = U32.unpack_from(data, 84)
    seen = set()
    compressed = bool(data[16] & 128)
    while bucket and bucket not in seen:
        seen.add(bucket)
        offset = (bucket - 1) * 512
        (used,) = U16.unpack_from(data, offset + 4)
        pos = offset + 14
        end = offset + used
        while pos < end:
            flags = data[pos]
            if flags == 10:  # Relocation pointer; target is in the primary chain.
                pos += 9
                continue
            if flags != 2:
                raise ValueError(f"Unexpected RMS flags {flags} in bucket {bucket}")
            (size,) = U16.unpack_from(data, pos + 9)
            pos += 11
            record = data[pos : pos + size]
            pos += size
            yield expand_record(record) if compressed else record
        if pos != end:
            raise ValueError(f"Invalid RMS bucket boundary in {bucket}")
        (bucket,) = U32.unpack_from(data, offset + 8)


def items(data):
    pos = 0
    while pos < len(data):
        tag = data[pos] - 192
        pos += 1
        if tag == 31:
            tag = data[pos]
            pos += 1
        size = data[pos]
        pos += 1
        if size in (129, 130):
            width = size - 128
            size = int.from_bytes(data[pos : pos + width], "little")
            pos += width
        if pos + size > len(data):
            raise ValueError(f"Incomplete Notes item {tag} of length {size}")
        yield tag, data[pos : pos + size]
        pos += size


def plaintext(chunks, uid):
    key = 0x80000000 | ((uid & 0xFFFFFF) << 7)
    if key not in chunks:
        return None
    # A moved note may retain its former number in every text block. The
    # first block is bound by its unique primary key, as in RNOTES.
    owner = chunks[key][0]
    blocks = []
    visited = set()
    while key in chunks and key not in visited:
        visited.add(key)
        record_owner, marker, payload = chunks[key]
        if record_owner != owner:
            raise ValueError(f"Text belongs to another note at {key}")
        blocks.append(payload[4:] if marker else payload)
        key += 1
        if marker:
            # Some exported files renumbered keys without updating the saved
            # pointer. Only follow a block whose secondary note ID also agrees.
            (pointer,) = U32.unpack_from(payload)
            if pointer in chunks and chunks[pointer][0] == owner:
                key = pointer
        if not marker and key % 128 == 0:
            break
    lines = []
    for tag, value in items(b"".join(blocks)):
        if tag == 3:
            return b"\n".join(lines).decode("latin1")
        if tag == 2:
            lines.append(value)
    raise ValueError(f"Missing end of text for {uid}")


def notes(data):
    headers = []
    chunks = {}
    for rec in primary_records(data):
        (uid,) = U32.unpack_from(rec)
        kind = uid >> 24
        if kind == 64:
            reply, topic = struct.unpack_from("<HH", rec, 72)
            fields = dict(items(rec[76:]))
            if int.from_bytes(fields.get(13, b""), "little"):
                continue
            headers.append((uid, topic, reply, fields))
        elif kind >= 128:
            chunks[uid] = U32.unpack_from(rec, 72)[0], rec[68], rec[76:]
    for uid, topic, reply, fields in headers:
        stamp = (int.from_bytes(fields[12], "little") - EPOCH) // 10000000
        author, pen, title = (fields.get(k, b"").decode("latin1") for k in (6, 19, 23))
        yield (
            uid,
            topic,
            topic,
            reply,
            stamp,
            author,
            pen,
            title,
            plaintext(chunks, uid),
        )


def conferences(archive):
    for member in archive.namelist():
        name = PurePosixPath(member).stem.upper()
        yield name, name, member, notes(archive.read(member))
