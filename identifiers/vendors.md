# Vendor codes

A vendor code is a four-byte name that a client gives to itself. The wiki uses it in several child packets, and in the names of private packet types.

- **V1.** The optional child packet `/LNI/V` carries the four-byte vendor code of the software that runs the sending node (source LNI, revision 85146, section `/LNI/V`).
- **V2.** By convention, the name of a private packet type starts with the vendor code of its owner (source FRAME, section on the namespace).

This page records the codes that G2 clients define as their own, as read from their source.

## Codes at the catalogued commits

The notes below the table belong to it: some codes are defaults, or depend on the build or on the machine.

| Code | Source | Definition | Writer of `/LNI/V` |
|---|---|---|---|
| AGIO | ADAGIO, commit `b9d01e37115c93da8bdc0b6751fb1461075d3272` | `src/g2/adagio-g2.ads`, `Adagio.G2.Vendor_code` | `src/g2/adagio-g2-core.adb`, `Adagio.G2.Core.Create_LNI` |
| ENVY | ENVY, commit `7737356f8054643e56894302a60483b476532aa1` | `Envy/Envy.h`, `VENDOR_CODE` | `Envy/G2Neighbour.cpp`, `CG2Neighbour::CreateLNIPacket` |
| G2CD | G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041` | `G2MainServer.h`, `OWN_VENDOR_CODE` | `G2Packet.c`, `g2_packet_add_LNI` |
| GDNA | GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7` | `GnuCore.cpp`, `CGnuCore::m_ClientCode` | `G2Protocol.cpp`, `CG2Protocol::Encode_LNI` |
| GTKG | GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93` | `src/gtk-gnutella.h`, `GTA_VENDOR_CODE` | `src/core/g2/build.c`, `g2_build_lni` |
| MLDK | MLDONKEY, commit `0d4463568fa6374fec964d139a769c5966bb7599` | `src/networks/gnutella2/g2Proto.ml`, `server_send_lni` | `src/networks/gnutella2/g2Proto.ml`, `server_send_lni` |
| QAZA | QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815` | `Quazaa/quazaaglobals.cpp`, `CQuazaaGlobals::VENDOR_CODE` | `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::sendLNI` |
| QAZB | QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815` | `Quazaa/quazaaglobals.cpp`, `CQuazaaGlobals::VENDOR_CODE` | `Quazaa/NetworkCore/g2node.cpp`, `CG2Node::sendLNI` |
| RAZI | SHAREAZA, commit `82d9562582bbec055311691d4fa8d960382b7e49` | `shareaza/Shareaza.h`, `VENDOR_CODE` | `shareaza/G2Neighbour.cpp`, `CG2Neighbour::CreateLNIPacket` |
| SHLN | SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166` | `src/appdefs.hpp`, `app::vendor` and `app::vid` | `src/g2tools.cpp`, `composeLni` |

- **GDNA** is a default, set in the constructor `CGnuCore::CGnuCore`. GnucDNA is a library, and the application that uses it can set another code through `CDnaCore::SetClientCode` in `DnaCore.cpp`. `CG2Control::GetLocalNodeInfo` and `CG2Control::Send_LNI` in `G2Control.cpp` pass the code to the writer.
- **GTKG** reaches the packet through `g2_build_add_vendor` in the same file as the writer.
- **MLDK** is a literal in the writer, not a named constant. The default configuration in `config/configure.in` leaves Gnutella2 out, and the option `--enable-gnutella2` adds it.
- **QAZA and QAZB** are one client. Quazaa defines `QAZB` when `QT_DEBUG` is defined, and `QAZA` otherwise.
- **RAZI** does not tell one Shareaza fork from another. It replaced `RAZA` in SHAREAZA, commit `64541b5d565147fc01679c83368516fe9590668d` of 2017-10-03, `shareaza/Shareaza.h`, `VENDOR_CODE`. The repository inherited that commit. Another fork with the same history can define the same code. A later commit of SHAREAZA defines `RAZC`, as the [second table](#codes-at-other-commits) shows.
- **SHLN** depends on the byte order of the machine. `NodeImpl::tick` in `src/g2net/node_impl.cpp` passes `app::vid`, a 32-bit integer, to `composeLni`, which writes its bytes as they are in memory. *Inferred*: the four bytes read `SHLN` on a big-endian machine and `NLHS` on a little-endian one.

## What a row says

A row records one client's definition of a code at one commit. It says that the cited source defines the code as the client's own, and that the named function writes the `/LNI/V` child. The notes below the first table say how the code reaches the writer and under which conditions.

A row does not say that a release sent the code or that the network carries it. It gives nobody an exclusive right to a code, and two clients can define the same one. An absent code is not a free one.

A code in this registry has four ASCII capital letters or digits.

## Before you choose a code

To reserve a new code here, open a numbered proposal with a compatibility analysis. To record a code that a client's source already defines, open a pull request with the evidence.

Look for the code in this page first, and then in the lists of known codes that three clients keep, read here at the catalogued commits. These lists are longer, and they also cover clients of other networks. This page does not copy them. No list of codes was found in either wiki export.

- SHAREAZA: `Data/Vendors.xml`, the `vendor` elements
- ENVY: `Data/Vendors.xml`, the `vendor` elements
- GTKG: `src/lib/vendors.c`, `vendor_map`, with the code constants in `src/lib/vendors.h`

The lists are not complete either. At the catalogued commits, none of the three holds `G2CD`.

## Codes at other commits

At the catalogued commit of SHAREAZA, `VENDOR_CODE` is `RAZI`. These commits of the same repository, two earlier and one later, each define a different code.

| Code | Source | Definition | Writer of `/LNI/V` |
|---|---|---|---|
| RAZA | SHAREAZA, commit `98c83e15dce821c5dca4a9e0c897080c5f0fed83` | `shareaza/Shareaza.h`, `VENDOR_CODE` | `shareaza/G2Neighbour.cpp`, `CG2Neighbour::CreateLNIPacket` |
| RAZB | SHAREAZA, commit `620ca9c5cb5d65d9452612a9aa44d80bf9edb077` | `shareaza/Shareaza.h`, `VENDOR_CODE` | `shareaza/G2Neighbour.cpp`, `CG2Neighbour::SendLNI` |
| RAZC | SHAREAZA, commit `99e7964a6a800ae0c5df6372a7e4d62fc85dd1e7` | `shareaza/Shareaza.h`, `VENDOR_CODE` | `shareaza/G2Neighbour.cpp`, `CG2Neighbour::CreateLNIPacket` |

The commit cited for `RAZA` dates from 2013-10-28 and the one for `RAZB` from 2005-10-10. They are examples: the definition changed between the two codes more than once. At the commit cited for `RAZB`, the macro `SHAREAZA_VENDOR_A` in `shareaza/Packet.h` stands between the definition and the writer.

The commit cited for `RAZC` dates from 2026-12-29, and the tag `v2.8.0.0-previ.16` of the repository names it. The code replaced `RAZI` in SHAREAZA, commit `7341b1e3ac8bdf423e12a2a4ad794ef3f94448a9` of 2026-12-21, `shareaza/Shareaza.h`, `VENDOR_CODE`.

## Related pages

[Keeping neighbours informed](../specifications/neighbour-information.md) covers `/LNI`. The [GWebCache page](../specifications/gwebcache.md#what-the-inspected-clients-request) gives the codes that seven clients send in their requests to a cache, as read from their source. The [source catalogue](../sources.md) identifies the clients and the wiki pages.
