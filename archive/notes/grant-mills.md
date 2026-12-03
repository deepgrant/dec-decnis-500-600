# Grant Mills in the DECNIS NOTES conference

Grant Mills confirmed that he posted to `NOTED::DECNIS` as `MARVIN::MILLS` (32 entries), `HOOPY::MILLS` (two) and `KRIKIT::MILLS` (one). The three author indexes together record 35 contributions. Eight survive in full. The other 27 retain their dates, note numbers and any recorded subjects. [MARVIN author index](https://decnotes.datacellar.net/showuser.php?user=59207#conf38) · [HOOPY author index](https://decnotes.datacellar.net/showuser.php?user=266482#conf38) · [KRIKIT author index](https://decnotes.datacellar.net/showuser.php?user=269062#conf38)

## Engineering recollections, 1994–1998

Mills recalls working on the DECNIS Secure Connections code. He wrote the feature’s user interface and backend in the clearVISN Configurator for Windows and co-authored its Network Control Language (NCL) code on VMS. Two field-support replies show how he explained the feature to colleagues. In February 1997 he described filtering DECnet Phase IV connections by task name or object number. In April he gave a worked IP rule and explained how the Configurator’s rules file reached the router. [February reply, 3548.2](decnis-3548.md#note-3548-2) · [April reply, 3595.1](decnis-3595.md#note-3595-1)

On the routing side, Mills recalls working on Integrated IS-IS (I-ISIS), the IP GateD code for OSPF and RIP, and some BGP support. In reply 3562.1 he explained how to propagate routes learned through IS-IS on a Frame Relay circuit into RIP on Ethernet, then check which metrics the router advertised. [IS-IS and RIP, 3562.1](decnis-3562.md#note-3562-1) · [V4.1 Software Product Description, IP routing](../publications/SPD-36.05.11-decnis-software-v4.1.pdf#page=1)

Mills recalls working with Tony Hart and Jitu Patel on the Digital Trace Facility (DTF), which let engineers activate tracepoints on a running DECNIS and inspect the resulting events live. His 11 March 1997 reply preserves a working example. The `ripTx` records show the router sending RIP updates on three circuits, with a timestamp, a circuit identifier and the advertised route metrics in each record. [DTF output, 3028.7](decnis-3028.md#note-3028-7) · [DTF V2.5 User Guide, chapter 1](../manuals/AA-R85DA-TE-digital-trace-facility.pdf#page=7)

Mills remembers spending much of his later time on DECNIS supporting code that Jitu Patel, Mike Shand, Jed Ellerby and Tony Hart had written.

### Classmates and colleagues

Mills remembers Neil Abbey as the intern at Digital in 1991, the year before his own internship. Abbey’s DECnet username is still unknown.

Mills recalls that Colin Bradbury (`MARVIN::BRADBURY`) and Stevie Gray were in his computer science class at college. Bradbury and Mills were fellow interns at Digital in 1992 and worked on DECNIS and related products. Gray was a fellow graduate engineer and a good friend. Steve Welch (`MARVIN::WELCH`) supervised Mills, Gray and Bradbury when they were graduate engineers. Mills also remembers Welch as a friend.

Two exchanges preserve Bradbury’s and Welch’s own words. On 10 February 1997, Bradbury explained the Windows Configurator’s platform support and why Integrated IS-IS used DECnet routing on the DECNIS. On 11 April, in the same Secure Connections discussion where Mills had posted a worked rule, Welch explained how a large rule set could affect processor load. The conference index also names Welch as moderator. [Bradbury’s author index](https://decnotes.datacellar.net/showuser.php?user=212556) · [Bradbury’s reply, 3536.1](decnis-3536.md#note-3536-1) · [Welch’s reply, 3595.3](decnis-3595.md#note-3595-3) · [DECNIS conference index](decnis-conference.html)

## Posting record

Dates and subjects follow the NOTES index. A dash indicates a blank reply subject. Linked note numbers open the locally archived discussion.

| Date | Posting address | Note | Discussion | Reply subject | Surviving record |
| --- | --- | --- | --- | --- | --- |
| 1995-07-26 | `MARVIN::MILLS` | 2.283 | Who's Listening? | Grant Mills | Index |
| 1995-08-16 | `MARVIN::MILLS` | 2639.1 | NSC WWW home page | NSC - Network Systems Corporaton | Index |
| 1996-01-15 | `MARVIN::MILLS` | 2934.1 | Frame Relay as secondary circuit, unstable line | Backup Circuits | Index |
| 1996-03-22 | `MARVIN::MILLS` | 3083.1 | GUI SNMP Manager? | DECNIS GUI configurator on the way! | Index |
| 1996-03-25 | `MARVIN::MILLS` | 3083.3 | GUI SNMP Manager? | SNMP Configured only. | Index |
| 1996-04-10 | `MARVIN::MILLS` | 3124.1 | Exchange MPC cards between two DECnis ? | Yes | Index |
| 1996-04-25 | `MARVIN::MILLS` | 3153.1 | NT as bind server and load host ??? | Yes and No. | Index |
| 1996-04-26 | `MARVIN::MILLS` | [3158.1](decnis-3158.md#note-3158-1) | 4.0 and security features | Secure Connections in DECNIS v4.0 | Index |
| 1996-04-26 | `MARVIN::MILLS` | 3159.1 | Beginner IP port filtering question ... | — | Index |
| 1996-05-07 | `MARVIN::MILLS` | 3171.4 | Will 4.0 be GUI based. | — | Index |
| 1996-05-08 | `MARVIN::MILLS` | 3171.7 | Will 4.0 be GUI based. | No DECNET | Index |
| 1996-05-13 | `MARVIN::MILLS` | 3183.1 | Problem on controlling access of areas | In DECNIS v4.0 | Index |
| 1996-07-08 | `MARVIN::MILLS` | [3287.1](decnis-3287.md#note-3287-1) | Decnet/IP filter of ext customer to Easynet? | IP/OSI and DECNET Phase IV all working together for DSG on DECNIS. | Index |
| 1996-07-08 | `MARVIN::MILLS` | [3287.3](decnis-3287.md#note-3287-3) | Decnet/IP filter of ext customer to Easynet? | September/October hopefully. | Index |
| 1996-07-09 | `MARVIN::MILLS` | 3281.5 | DECrou fails with DE450 | No. | Index |
| 1996-07-12 | `MARVIN::MILLS` | 3293.1 | To trace a decnis from AXP system | DTF might do the trick. | Index |
| 1996-09-13 | `HOOPY::MILLS` | [3377.2](decnis-3377.md#note-3377-2) | how to catch a dump? | Looks possible. | Index |
| 1996-09-23 | `HOOPY::MILLS` | [3391.1](decnis-3391.md#note-3391-1) | RIP: back to the good route!?!? | More configuration info needed. | Index |
| 1996-10-14 | `KRIKIT::MILLS` | [3404.1](decnis-3404.md#note-3404-1) | Broadcast RIP pb | — | Index |
| 1996-11-09 | `MARVIN::MILLS` | [3437.1](decnis-3437.md#note-3437-1) | pc configurator and secure connections | — | Index |
| 1996-11-11 | `MARVIN::MILLS` | [3437.3](decnis-3437.md#note-3437-3) | pc configurator and secure connections | — | Index |
| 1996-11-11 | `MARVIN::MILLS` | [3437.5](decnis-3437.md#note-3437-5) | pc configurator and secure connections | — | Index |
| 1996-11-14 | `MARVIN::MILLS` | [3437.8](decnis-3437.md#note-3437-8) | pc configurator and secure connections | It can be done. | Index |
| 1996-11-14 | `MARVIN::MILLS` | [3437.10](decnis-3437.md#note-3437-10) | pc configurator and secure connections | No. | Index |
| 1996-11-14 | `MARVIN::MILLS` | [3437.11](decnis-3437.md#note-3437-11) | pc configurator and secure connections | An MPC3 can do what you want. | Index |
| 1996-12-04 | `MARVIN::MILLS` | 3463.1 | GUI notes file | MARVIN::DECNIS_GUI | Index |
| 1997-01-06 | `MARVIN::MILLS` | 3493.1 | IP Sources - PC Configurator | More Info please Mollie. | Index |
| 1997-01-29 | `MARVIN::MILLS` | [3525.1](decnis-3525.md#note-3525-1) | Problems booting via MOP | The NIS can not find the Load Host | Full text |
| 1997-02-18 | `MARVIN::MILLS` | [3548.2](decnis-3548.md#note-3548-2) | Filtering DECNET Task-to-task with DECNIS - How? | You will need the Windows Configurator | Full text |
| 1997-02-27 | `MARVIN::MILLS` | [3562.1](decnis-3562.md#note-3562-1) | RIP to IS-IS Decoding | No RIP tunneling over ISIS on the DECNIS | Full text |
| 1997-03-11 | `MARVIN::MILLS` | [3028.6](decnis-3028.md#note-3028-6) | V3.1-4 RIP problem with parallel routers | Mmmmm? | Full text |
| 1997-03-11 | `MARVIN::MILLS` | [3028.7](decnis-3028.md#note-3028-7) | V3.1-4 RIP problem with parallel routers | It works for me. | Full text |
| 1997-03-12 | `MARVIN::MILLS` | [3028.9](decnis-3028.md#note-3028-9) | V3.1-4 RIP problem with parallel routers | Same Routing Code in each image. | Full text |
| 1997-04-10 | `MARVIN::MILLS` | [3595.1](decnis-3595.md#note-3595-1) | Help with IP packet filtering approach | Wait for the V1.1 release of the DECNIS Configurator. | Full text |
| 1997-05-20 | `MARVIN::MILLS` | [3643.1](decnis-3643.md#note-3643-1) | cVISN DECnis loading problem | A buffer shortage for NIS500s | Full text |

## Internship engineering clusters

Mills confirmed that he used `FORTY2::MILLS` and `VOGON::MILLS` on Digital’s engineering clusters during his 1992 internship. DECnotes preserves one header for each address in other conferences. Both message bodies are missing from the index.

| Posting address | Date in DECnotes | Conference and entry |
| --- | --- | --- |
| [VOGON::MILLS](https://decnotes.datacellar.net/showuser.php?user=163529) | 15 November 1991 | `ATPS::WINDSURF` reply 918.5, “A Dry Visit” |
| [FORTY2::MILLS](https://decnotes.datacellar.net/showuser.php?user=197616) | 25 November 1992 | `GALVIA::VAXNOTES_BUGS` topic 1541.0, an access violation when including a text file in a reply |

## Other DECnet systems

Mills remembers using several systems, many named after *The Hitchhiker’s Guide to the Galaxy*. Four names he recalls are `WIKKIT`, `HOWZAT`, `RODEN` and `RDGENG`. Exact DECnotes author searches for `::MILLS` on each of those nodes returned zero entries. The archive does record seven contributions from `MARVIN::MILLS` to the conference hosted at `RDGENG::READING`. The results describe what the surviving index captured. [WIKKIT lookup](https://decnotes.datacellar.net/?search=WIKKIT%3A%3AMILLS) · [HOWZAT lookup](https://decnotes.datacellar.net/?search=HOWZAT%3A%3AMILLS) · [RODEN lookup](https://decnotes.datacellar.net/?search=RODEN%3A%3AMILLS) · [RDGENG lookup](https://decnotes.datacellar.net/?search=RDGENG%3A%3AMILLS) · [READING conference entries](https://decnotes.datacellar.net/showuser.php?user=59207#conf1228)
