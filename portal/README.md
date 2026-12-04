# DEC Notes archive portal

Search Digital’s employee EasyNet conferences and the DECUServe user society’s conferences in one box. The portal runs on your own machine, reads both indexes locally, and requires no DECUServe account.

The archive catalogue also covers earlier DECUS discs, the live service, published transcripts and surviving copies of DECNIS posts. [Archive sources and downloads](archives.md) · [Body counts for every indexed conference](conferences.md)

## Open the portal

From the repository root, run:

```sh
python3 portal/server.py
```

Open [the local portal](http://127.0.0.1:8741/). If it is already running, the command prints its URL and exits. When the command starts a new instance, leave that terminal running and press Ctrl-C there to stop it. If another service is using the port, add `--port 0` to pick a free port and open the URL it prints.

To share the portal with someone on your home network, stop the local instance and run `python3 portal/server.py --lan`. On the other device, open `http://<server-LAN-address>:8741/`.

## Search the collections

| Search | What it finds |
| --- | --- |
| `MARVIN::MILLS` | That exact posting address, then mentions of the address. |
| `::MILLS` | The complete username on any node. Each result preserves its original address. |
| `Grant Mills` | Both words across author addresses, personal names, subjects, or surviving message text. Use the **Search in** filter to narrow the fields. |
| `"Secure Connections"` | That phrase in the searchable fields. Select **Message text** to find it specifically in a note or reply. |

Filter by archive, conference, inclusive dates, and availability of message text. Choose **Oldest first** to trace a discussion over time. Results identify the fields that matched. Personal names are the original user-entered strings, which sometimes contain nicknames or taglines.

Select a result to open its thread at the matching reply. Each numbered reply links to its own local URL. Dates, author strings, message formatting, and original reply numbers are preserved. **Header only** means the snapshot has no body associated with that note. The **Collections** tab also lets you open a conference and browse without entering a search term.

Try [Mills in the DECNIS conference](http://127.0.0.1:8741/?q=%3A%3AMILLS&archive=easynet&conf=noted%3A%3Adecnis&field=person) or [Frank Nagy’s DECnet/DOS reply](http://127.0.0.1:8741/thread?archive=decuserve&conf=DEC_NETWORKING&topic=92&reply=5#n1073742509).

## What is indexed

| Source snapshot | Conferences | Indexed notes and replies | With an archived body |
| --- | ---: | ---: | ---: |
| EasyNet | 2,036 | 9,647,237 | 2,589,660 |
| DECUServe | 36 | 137,165 | 137,103 |

EasyNet follows the public conference listing rules in the snapshot’s `allconferences.php`. The publisher reports 9,564,979 notes using conference summary counters. The downloaded conference data files contain 9,647,319 individual headers in those conferences. The importer resolves 82 repeated per-conference UIDs and indexes 9,647,237 distinct records. For 13 conferences whose body-offset files are missing, it reads the offsets from the length-prefixed text records. [EasyNet archive and published statistics](https://decnotes.datacellar.net/)

DECUServe includes 35 topical conferences and the descriptive `ABOUT_DECUSERVE` conference. The importer follows primary RMS data buckets, expands compressed records, reads pen names and author addresses separately, and joins continuation blocks. Fourteen headers marked hidden by the source are omitted, along with their text. The [DECUServe distribution](https://www.digiater.nl/openvms/decus/decuserve/) includes the native RNOTES reader and its Fortran source.

## Rebuild or verify

The original ZIPs and generated SQLite indexes live in `portal/data/` and are excluded from Git. Together they occupy about 6 GiB. An index rebuild uses temporary space alongside any existing index and replaces that archive’s database when its integrity check passes.

For a fresh checkout, create `portal/data/` and save these three downloads there with the indicated filenames. The tools ZIP is retained as format documentation.

| Filename | Download |
| --- | --- |
| `decnotes-2023-01-14.zip` | [EasyNet offline distribution](https://decnotes.datacellar.net/decnotes-2023-01-14.zip) |
| `decuserve_conf.zip` | [DECUServe conference distribution](https://www.digiater.nl/openvms/decus/decuserve/decuserve_conf.zip) |
| `decuserve_tools.zip` | [DECUServe reader tools](https://www.digiater.nl/openvms/decus/decuserve/tools.zip) |

On macOS or Linux, use Python 3.9 or newer with SQLite FTS5. From the repository root:

```sh
(cd portal && shasum -a 256 -c SHA256SUMS)
python3 portal/build.py
python3 portal/test_archive.py
python3 portal/server.py
```

Pass `easynet` or `decuserve` to `build.py` to rebuild one collection. Restart the server after rebuilding to refresh its conference catalogue.

The integration checks cover the 35 confirmed DECNIS entries under Mills’s three addresses, the eight surviving bodies, name and phrase searches, native compressed records, and a 2,074-line DECUServe reply with a stale continuation pointer. A separate 607-line multipart note matches the independently published WORKSTATIONS 8.0 transcript in full. [Mills’s posting record](../archive/notes/grant-mills.md) · [Published WORKSTATIONS 8.0 transcript](https://www.vaxarchive.org/hardware/vs3100/dsvs3100.html)
