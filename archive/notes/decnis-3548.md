# 3548 · Filtering DECNET Task-to-task with DECNIS - How?

`NOTED::DECNIS` · [Original DECnotes topic](https://decnotes.datacellar.net/showtopic.php?conf=38&topic=1073757089)

<a id="note-3548-0"></a>

### 3548.0 · TAV02::SHUKY

18 February 1997, 10:03 · Filtering DECNET Task-to-task with DECNIS - How?

```text
  Is there a way to allow only DECNET traffic from node A on the LAN via DECNIS

  over the FDDI card to node B , based on the "name" of the object 0 ,

  when doing a task to task comm.

  and if YES - how ?

  Thanks,

  Shuky.

```

<a id="note-3548-1"></a>

### 3548.1 · urquel.cxo.dec.com::B_GOODWIN

18 February 1997, 10:24

```text
    I don't know exactly how, but you should look at the DECnis V4
    documentation on "Secure Connections". That should answer your
    question.

    Brad

```

<a id="note-3548-2"></a>

### 3548.2 · MARVIN::MILLS

18 February 1997, 10:41 · You will need the Windows Configurator

```text
>    I don't know exactly how, but you should look at the DECnis V4
>    documentation on "Secure Connections". That should answer your
>    question.
>
>    Brad

As Brad says Secure connections will perform the operation you
require.

You will need the new Windows Configurator for the DECNIS to be able
to configure Secure Connections.

Secure connections allows Phase IV connections to be passed or blocked
based on a TASK name or an Object number (or Application numbers if
filtering OSI connections).
```
