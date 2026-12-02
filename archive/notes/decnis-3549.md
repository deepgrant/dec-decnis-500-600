# 3549 · MPC III - flash update area

`NOTED::DECNIS` · [Original DECnotes topic](https://decnotes.datacellar.net/showtopic.php?conf=38&topic=1073757095&userno=1925)

<a id="note-3549-0"></a>

### 3549.0 · RICKER::STRAUB

18 February 1997, 14:57 · MPC III - flash update area

```text
I just swapped an MPC II for an MPC III on my DECNIS running secure connections.
I want to change the rules file by:

show flash (find index for dsg_nis)
delete indexnumber
add dsg_nis host:c:\decrou\clients\area19\area19.dat
ncl> load routing secure connections from file dsg_nis

But when I try to delete indexnumber, I get the following error:

Flash update area must be set first

What do I need to do?

Thanks!

mollie
```

<a id="note-3549-1"></a>

### 3549.1 · MARVIN::GLANVILLE

19 February 1997, 04:56 · set flash update xxxx

```text

    See http://www-engreo.reo.dec.com/ipeg/cdc/REL_V100/dynflash.pdf

    I think you want some thing like:

    	show flash

    	The response should include a line like:

    		flash boot area xxxx

    	Then give the following command with xxxx from above:

    	set flash update xxxx



    Richard.

```

<a id="note-3549-2"></a>

### 3549.2 · MARVIN::RIGBY

19 February 1997, 06:49 · New functionality for MPC-III

```text
This problem is caused by the new functionality available on MPC-III. As the
flash is twice as large as the MPC-II flash and, to-date, no customer has
exhausted the MPC-II flash, the MPC-III flash is considered to be TWO,
independent flash sections, individually modifyable. This allows for on the fly
loading of a new configuration WITHOUT deleting the old one first. This removes
the window that is exposed with MPC-II when the old flash contents have been
deleted and disaster strikes before the new contents have been loaded. If the
DECNIS is not boot-ROM loadable (for example it only has X.25 or FrameRelay
connections to the nearest load host) then this was fatal.

Hence there is now a parameter which controls which flash section you are
dealing with, as described by Richard in .1
```

<a id="note-3549-3"></a>

### 3549.3 · RICKER::STRAUB

19 February 1997, 09:44 · Got it working - but questions about flash update

```text
Hi,

Thanks for the info.  The doc was moved and it took a while to find
it again.  It's not easy to find the doc on the web page as
you roam through www-engreo.reo.dec.com.  I finally found it on
npbwww.hpn.lkg.dec.com/dr/cdc/relnotes.html.  Please let us know
if it moves again.  (I used to find it on
www-engreo.reo.dec.com/ipeg/cdc/rel_v01001/relnotes.html).

I was able to use the commands I used to use once the flash update
area was set.  I'm not clear about the update command.  Suppose
I just want to update dsg_nis.  If I use update, will it just
update dsg_nis, or will it try to update everything in flash?

What would be the best procedure for doing this without wiping
out what is currently in flash with the delete command?

Thanks.

mollie
```

<a id="note-3549-4"></a>

### 3549.4 · MARVIN::HIGGINSON

19 February 1997, 17:30 · update clears a 4M area

```text
Mollie,

The boot and update areas give you pointers to the two areas and then
you can use commands that also work on an MPC-II to update each area
independantly.

(Warning - I believe that if you boot from a load host, it writes into the
 last update area you set, would run that image but then would take script
 files from the load area. So don't mix host loading and areas.)

The update command expects a complete load file as a parameter - eg
a combined file - and will clear the 4M flash area first. If you give
dsg_nis it should fail because the format is wrong.

For individual files within an area you can delete (but you don't
get the space back) and add.

Hope that helps,
Peter

John,

Thanks for the pointer - for some reason notes has stopped telling
me about new notes.

Peter
```

<a id="note-3549-5"></a>

### 3549.5 · RICKER::STRAUB

20 February 1997, 09:35 · Thanks

```text
That's what I wanted to know.  Thanks, Peter.

mollie
```
