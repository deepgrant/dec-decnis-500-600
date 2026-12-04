# DECNIS 500/600 archive

Grant Mills worked on Digital Equipment Corporation’s DEC Network Integration Server (DECNIS) as a graduate engineer from 1994 to 1998. During an earlier internship at Digital in 1992, he used the engineering clusters `FORTY2` and `VOGON` under the username `MILLS`. His later DECNIS replies appear under `MARVIN::MILLS`, `HOOPY::MILLS` and `KRIKIT::MILLS`. He started this archive to bring the product manuals, the Windows Configurator and the engineering team’s surviving NOTES discussions back together.

Mills, Colin Bradbury and Stevie Gray were in the same computer science class at college. Mills and Bradbury interned together at Digital and both worked on DECNIS and related products. As graduate engineers, all three were supervised by Steve Welch. Mills remembers both Gray and Welch as friends. [Classmates and colleagues](archive/notes/grant-mills.md#classmates-and-colleagues)

Mills recalls working on the Secure Connections code, writing both the user interface and the backend for Secure Connections in the clearVISN Windows Configurator, and co-authoring the VMS Network Control Language (NCL) code for the feature. His routing work included Integrated IS-IS (I-ISIS), the IP GateD code for OSPF and RIP, and some BGP support. Much of his later DECNIS work involved supporting code written by Jitu Patel, Mike Shand, Jed Ellerby and Tony Hart. [Mills’s engineering recollections and NOTES record](archive/notes/grant-mills.md)

Mills also recalls working with Tony Hart and Jitu Patel on the Digital Trace Facility (DTF). It let engineers turn on tracing in a running DECNIS and watch packets pass through its protocol layers. In March 1997, Mills posted DTF output showing the RIP metrics a router advertised on three circuits. [Mills’s trace, reply 3028.7](archive/notes/decnis-3028.md#note-3028-7) · [DTF User Guide, §1.2](archive/manuals/AA-R85DA-TE-digital-trace-facility.pdf#page=7)

The repository also houses a separate collection on Digital Equipment Corporation, including employee publications and material about working life at Digital. [Browse the Digital history archive](archive/digital-history/README.md)

Search EasyNet and DECUServe together by name, DECnet address, subject, or surviving message text. The local portal opens each result in its original thread. [Run the DEC Notes archive portal](portal/README.md) · [Find DEC Notes archives and downloads](portal/archives.md) · [Browse all 2,072 indexed conferences](portal/conferences.md)

## Start with Secure Connections

For the operator’s view, start with Chapter 4 of the *clearVISN DECNIS Configurator User Guide*, printed pages 4-1 through 4-12 (PDF pages 29–40). It opens with a network split into Red and Blue divisions and asks a practical question. How do you let one division reach the other during office hours, or let mail pass only between two named systems? [Read Chapter 4](archive/manuals/AA-R2M6C-TE-clearvisn-decnis-configurator.pdf#page=29)

For the engineering view, two field-support replies survive in Grant’s own words. On 18 February 1997 he explained how to filter DECnet task-to-task connections. On 10 April he described what shipped with DECNIS V4.0, gave a worked IP rule, and explained how the Windows Configurator delivered it to the router. [February reply, 3548.2](archive/notes/decnis-3548.md#note-3548-2) · [April reply, 3595.1](archive/notes/decnis-3595.md#note-3595-1) · [Index of Grant’s 35 DECNIS notes](archive/notes/grant-mills.md)

### What the router could filter

The 500 and 600 combined a multiprotocol router, a bridge and an X.25 gateway. Secure Connections applied policy to connection requests routed through the DECNIS. Operators could group addresses, circuits, applications and users into security domains. Once a rules file was loaded, a connection needed an explicit permit rule to pass. DEC also called the feature *Secure Connection Firewall* and *Secure Connection Manager*. [V4.0 Introduction, §2.10.3](archive/manuals/AA-PNKLH-TE-introduction-v4.0.pdf#page=40) · [V4.1 Software Product Description, p. 7](archive/publications/SPD-36.05.11-decnis-software-v4.1.pdf#page=7) · [Permit and deny rules, §4.2.5](archive/manuals/AA-R2M6C-TE-clearvisn-decnis-configurator.pdf#page=32)

| Traffic | What an operator could match |
| --- | --- |
| IP | Source and destination addresses, TCP or UDP port numbers, or ICMP message numbers. |
| DECnet Phase IV | Source and destination DECnet addresses, object number or task name, and user name. |
| DECnet Phase V / OSI | Source and destination NSAP addresses, Phase V application number or task name, and user name. |

All three rule types could use incoming and outgoing circuits, days of the week and hours of the day. In the PC Configurator, an operator could describe a sample connection, state whether it should pass, and test that expectation before loading the rules. The Configurator compiled the policy into a file that could be loaded at boot or replaced while the router was running. A February 1997 field discussion records the flash filename `DSG_NIS` and the NCL command used to load it. [Rule criteria, §§4.2.2–4.2.4](archive/manuals/AA-R2M6C-TE-clearvisn-decnis-configurator.pdf#page=31) · [Testing, §4.5.1](archive/manuals/AA-R2M6C-TE-clearvisn-decnis-configurator.pdf#page=37) · [Loading, §4.8](archive/manuals/AA-R2M6C-TE-clearvisn-decnis-configurator.pdf#page=39) · [Field note 3549](archive/notes/decnis-3549.md)

## Document catalogue

Each title opens a local PDF. DEC order numbers identify editions and can also be used to look for printed copies. PDF page numbers count the cover as page 1.

| Local document | Edition or order number | Where to look | Source copy |
| --- | --- | --- | --- |
| [clearVISN DECNIS Configurator User Guide](archive/manuals/AA-R2M6C-TE-clearvisn-decnis-configurator.pdf) | AA-R2M6C-TE · April 1998 | Configurator V3.0 for DECNIS V4.1. Chapter 4 covers policy, tests and loading. | [Compaq mirror](https://ftp.zx.net.nz/pub/archive/ftp.compaq.com/pub/archives/networks/winconf.pdf) |
| [DTF (DIGITAL Trace Facility) User Guide](archive/manuals/AA-R85DA-TE-digital-trace-facility.pdf) | AA-R85DA-TE · DTF V2.5, August 1997 | Chapter 1 explains live and recorded traces, tracepoints and events. | [Compaq mirror](https://ftp.zx.net.nz/pub/archive/ftp.compaq.com/pub/archives/networks/dtf-ug.pdf) |
| [Introduction and Glossary](archive/manuals/AA-PNKLH-TE-introduction-v4.0.pdf) | AA-PNKLH-TE · V4.0, October 1996 | §2.10.3, printed p. 2–22 (PDF p. 40), describes domains and the firewall. | [Compaq mirror](https://ftp.zx.net.nz/pub/archive/ftp.compaq.com/pub/archives/networks/pnklh-te.pdf) |
| [Introduction and Glossary](archive/manuals/AA-PNKLJ-TE-introduction-v4.1.pdf) | AA-PNKLJ-TE · V4.1, September 1997 | The same section moves to printed p. 2–23 (PDF p. 41). | [Compaq mirror](https://ftp.zx.net.nz/pub/archive/ftp.compaq.com/pub/archives/networks/intro.pdf) |
| [Management](archive/manuals/AA-PNKMH-TE-management-v4.0.pdf) | AA-PNKMH-TE · V4.0, October 1996 | §6.7.3, printed p. 6–5 (PDF p. 161), describes setting up Secure Connections. | [Compaq mirror](https://ftp.zx.net.nz/pub/archive/ftp.compaq.com/pub/archives/networks/pnkmh-te.pdf) |
| [Management, Volume 1](archive/manuals/AA-R84QA-TE-management-vol1-v4.1.pdf) | AA-R84QA-TE · V4.1, September 1997 | §6.7, printed p. 6–5 (PDF p. 131), covers system-level setup. | [Compaq mirror](https://ftp.zx.net.nz/pub/archive/ftp.compaq.com/pub/archives/networks/mgt_vol1.pdf) |
| [Management, Volume 2](archive/manuals/AA-R84RA-TE-management-vol2-v4.1a.pdf) | AA-R84RA-TE · V4.1a, April 1998 | Companion volume on data links, routing and network management. | [Compaq mirror](https://ftp.zx.net.nz/pub/archive/ftp.compaq.com/pub/archives/networks/mgt_vol2.pdf) |
| [Installation and Configuration for OpenVMS and DIGITAL UNIX](archive/manuals/AA-Q61BE-TE-installation-and-configuration.pdf) | AA-Q61BE-TE · V4.1, September 1997 | Load-host installation. Appendix C names the OpenVMS release-notes file on PDF p. 162. | [Compaq mirror](https://ftp.zx.net.nz/pub/archive/ftp.compaq.com/pub/archives/networks/install.pdf) |
| [DEC Network Integration Server Software, Version 4.1](archive/publications/SPD-36.05.11-decnis-software-v4.1.pdf) | SPD 36.05.11 · September 1997 | The formal product description covers IP packet filtering and Secure Connection Firewall under separate headings on p. 7. | [HP mirror](https://www.zx.net.nz/mirror/digital/old-stuff/Software%20Product%20Descriptions/h18000.www1.hp.com/info/SP3605/SP3605PF.PDF) |
| [DEC Network Integration Server 600 Installation and Service Manual](archive/manuals/EK-A0543-IN.001-decnis-600-installation-and-service.pdf) | EK-A0543-IN.001 · March 1992 | Chassis, processor and interface cards, startup displays and service procedures. | [VAXhaven](https://www.vaxhaven.com/images/7/7e/EK-A0543-IN-001.pdf) |
| [Digital Technical Journal, Vol. 5, No. 1](archive/publications/digital-technical-journal-v05-n01-1993.pdf) | Winter 1993 | Stewart F. Bryant and David L. A. Brash describe the bridge/router design on printed pp. 84–98 (PDF pp. 86–100). | [Mrynet](https://mrynet.com/FTP/os/DEC/dtj_v05-01_1993.pdf) |
| [DECNIS product highlights](archive/publications/decnis-product-highlights.pdf) | Early 500/600 ordering sheet | Model codes, two interface slots on the 500 and seven on the 600, software options and documentation kits. | [SUPSI](https://lastin.dti.supsi.ch/VET/net/DECnis/HIGHLIGHTS.pdf) |
| [DECNIS 500/600 Migration Whitepaper](archive/publications/decnis-500-600-migration-v1.2.pdf) | V1.2 · Alice Hassey and Gary Holland, 20 October 1998 | P. 2 records the end of new orders on 16 October. §8, p. 15, lists the security functions with no migration path at that time. The original carries the marking *Company Confidential*. | [Compaq mirror](https://ftp.zx.net.nz/pub/archive/ftp.compaq.com/pub/archives/networks/decnis.pdf) |
| [VMS Consolidated Software Distribution Disc User’s Guide](archive/publications/AA-MN64R-RE-vms-distribution-guide-1993-01.pdf) | AA-MN64R-RE · January 1993 | The master index lists DEC SecurityGate for VMS V1.1 on disc 7 under `[NSG011]` (PDF p. 25). | [Bitsavers](https://bitsavers.trailing-edge.com/bits/DEC/vax/vms/CD/199301_VMS_5.5/AA-MN64R-RE_VMS_Condist_UG_199301.pdf) |

## Software and engineering records

- **clearVISN DECNIS Configurator V3.0.** The Windows distribution survives under the filename `NISV300.EXE` given in the guide. DEC says it contains both the Configurator and the DECNIS V4.1 image. This archive preserves the original installer bytes. [Archived installer](archive/software/nisv300.exe) · [Installation guide, §2.3.2](archive/manuals/AA-R2M6C-TE-clearvisn-decnis-configurator.pdf#page=15) · [Compaq mirror](https://ftp.zx.net.nz/pub/archive/ftp.compaq.com/pub/archives/networks/nisv300.exe)
- **V3.1 maintenance bulletin.** The 1997 NIS3112 engineering change order lists a fix for loading Secure Connections files via BOOTP/TFTP. The local text preserves the bulletin from the support page. [Read the ECO summary](archive/publications/NIS3112-eco-summary.txt) · [Digital support mirror](https://ftp.zx.net.nz/pub/archive/ftp.digital.com/public/Readmes/dos/nis3112.html)
- **DEC NOTES.** The `NOTED::DECNIS` index records 3,660 topics and 15,082 notes, with 510 message bodies retained. The local topic transcripts preserve the surviving text and identify entries for which only headers remain. In topic 3537, a writer working on the next Configurator manual pointed field support to Chapter 4. [February 1997 documentation exchange](archive/notes/decnis-3537.md) · [Local conference index](archive/notes/decnis-conference.html) · [Live DECnotes index](https://decnotes.datacellar.net/showconf.php?conf=38)

## SecurityGate and open questions

A July 1996 reply subject from `MARVIN::MILLS` uses “DSG on DECNIS” for work spanning IP, OSI and DECnet Phase IV. The 1998 migration paper names both Secure Firewall Connections and DEC Security Gateway. These give a contemporary link between the names. Whether the DECNIS feature shared source code with SecurityGate for VMS remains open. [July 1996 note, 3287.1](archive/notes/decnis-3287.md#note-3287-1) · [Migration issues, §8](archive/publications/decnis-500-600-migration-v1.2.pdf#page=15) · [VMS distribution index](archive/publications/AA-MN64R-RE-vms-distribution-guide-1993-01.pdf#page=25)

- The `ATPS::DSG` conference index lists a 1994 SecurityGate cookbook (topic 176) and a move to `NSG2::DSG` (topic 177). Its 849 entries survive as metadata. A 1995 Jülich report also describes the OpenVMS product on printed p. 81 (PDF p. 89). The report is an external reference. [Local SecurityGate index](archive/notes/dec-securitygate-conference.html) · [Live DECnotes index](https://decnotes.datacellar.net/showconf.php?conf=241) · [Jülich report](https://juser.fz-juelich.de/record/810625/files/ib-9522.pdf#page=89)
- The early ordering sheet identifies the printed *DECNIS Problem Solving Guide* as AA-PNKUA-TE. Material still sought includes that edition, the original V3.1 and V4.0 release notes, the Secure Connections design specifications, the NCL entity definitions and the compiled rules-file layout. These could establish where the firmware evaluated rules and what connection state it retained. [Ordering sheet, p. 3](archive/publications/decnis-product-highlights.pdf#page=3)
- In May 1997 a field engineer who already had the DECNIS Configurator guide asked specifically for the *Secure Connection Manager Installation and User’s Guide for OpenVMS*. The request supplies another title to search for. [Field note 3647](archive/notes/decnis-3647.md)
- Other leads in the DECNIS conference include the technical sales guide (641), early security features (644), and the IP filter mechanisms (3465). [Topic 641](https://decnotes.datacellar.net/showtopic.php?conf=38&topic=1073745055) · [Topic 644](https://decnotes.datacellar.net/showtopic.php?conf=38&topic=1073745066) · [Topic 3465](https://decnotes.datacellar.net/showtopic.php?conf=38&topic=1073756760)

## Provenance and verification

The catalogue links identify the source of each PDF. The PDFs, installer and two HTML conference indexes preserve the downloaded bytes. The Markdown NOTES transcripts preserve the original wording and identify each author and date. The project began with a search for Secure Connections manuals. [Original research chat](https://chatgpt.com/share/6b0f673d-5840-83ea-b670-5e360694cae6) · [Compaq networking archive](https://ftp.zx.net.nz/pub/archive/ftp.compaq.com/pub/archives/networks/)

To verify the archived files from the repository root, run `shasum -a 256 -c SHA256SUMS` on macOS or `sha256sum -c SHA256SUMS` on Linux. [SHA-256 manifest](SHA256SUMS)

The repository’s Apache 2.0 license covers original project material. Archived publications, software and contributed NOTES messages retain their respective copyrights and terms. [Repository license](LICENSE)
