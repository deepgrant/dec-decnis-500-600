"""Read the EasyNet offline distribution. Layouts follow its utility.php."""

import struct

EPOCH = 35067168000000000
U32 = struct.Struct("<I")
U16 = struct.Struct("<H")
NOTE = struct.Struct("<Q7I")


def strings(blob):
    result = {0: ""}
    pos = 0
    while pos < len(blob):
        (key,) = U32.unpack_from(blob, pos)
        end = blob.index(b"\0", pos + 4)
        result[key] = blob[pos + 4 : end].decode("latin1")
        pos = end + 1
    return result


def body_at(data, offset, uid):
    if U32.unpack_from(data, offset)[0] != uid:
        raise ValueError("EasyNet text offset points to another note")
    offset += 4
    lines = []
    while True:
        (size,) = U16.unpack_from(data, offset)
        offset += 2
        if size == 65535:
            return b"\n".join(lines).decode("latin1")
        lines.append(data[offset : offset + size])
        offset += size


def scan_offsets(data):
    """Several late conferences ship text without the separate offset table."""
    offsets = {}
    pos = 0
    while pos < len(data):
        (uid,) = U32.unpack_from(data, pos)
        offsets[uid] = pos
        pos += 4
        while True:
            (length,) = U16.unpack_from(data, pos)
            pos += 2
            if length == 65535:
                break
            pos += length
    return offsets


def note_rows(records, titles, authors, names, data, offsets):
    # Repeated UIDs are revisions; the original reader resolves the last offset.
    last = {row[4]: i for i, row in enumerate(NOTE.iter_unpack(records))}
    for i, (stamp, author, pen, title, uid, parent, lines, tr) in enumerate(
        NOTE.iter_unpack(records)
    ):
        if last[uid] != i:
            continue
        body = body_at(data, offsets[uid], uid) if uid in offsets else None
        yield (
            uid,
            parent or uid,
            tr >> 16,
            tr & 65535,
            (stamp - EPOCH) // 10000000,
            authors.get(author, ""),
            names.get(pen, ""),
            titles.get(title, ""),
            body,
        )


def conferences(archive):
    def read(path):
        return archive.read("decnotes/" + path)

    catalog = read("DATA/cs.dat")
    authors = strings(read("DATA/authors.dat"))
    names = strings(read("DATA/pnames.dat"))
    for number in range(1, len(catalog) // 1612):
        off = number * 1612
        topics, notes = struct.unpack_from("<II", catalog, off + 28)
        (classes,) = U32.unpack_from(catalog, off + 1608)
        # Match the distributed conference catalogue's inclusion rules.
        if not (topics or notes) or classes & 8:
            continue
        name = catalog[off + 1320 : off + 1576].split(b"\0")[0].decode("latin1")
        base = f"DATA/{number:04d}"
        records = read(base + ".data")
        titles = strings(read(base + ".tdata"))
        path = f"NT/{number:04d}.nt"
        data, offsets = b"", {}
        if "decnotes/" + path in archive.NameToInfo:
            data = read(path)
            if "decnotes/" + path + ".idx" in archive.NameToInfo:
                offsets = dict(struct.iter_unpack("<II", read(path + ".idx")))
            else:
                offsets = scan_offsets(data)
        yield (
            str(number),
            name,
            base + ".data",
            note_rows(records, titles, authors, names, data, offsets),
        )
