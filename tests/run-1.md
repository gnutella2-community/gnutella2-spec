# Direct TCP exchange record: run 1

**Status.** Recorded. One controlled observation, 2026-12-18. Copied from [`run.md`](run.md). The page on [ping and pong](../specifications/framing.md#the-bytes-of-an-empty-ping-and-pong) defines the forms F2 and F3.

| Field | Record |
|---|---|
| Run ID and UTC date | Run 1, 2026-12-18. The connection was established at 21:22:53 UTC and closed by the operator at 21:29 UTC. Observation window: 21:24 UTC to the close |
| Endpoint A, released version, role, architecture | Shareaza 2.7.11.10, the `v2.7.11.10-previ.15` release of `Prev-I/Shareaza`, x64 installer. Role: G2 hub, set as a forced hub. Windows, x86-64 |
| Endpoint B, released version, role, architecture | gtk-gnutella 1.3.2, built from the `v1.3.2` release tag with the project's `build.sh` and `--disable-dbus`. Role: G2 leaf. Linux, x86-64 |
| Local isolation and agreed TCP settings, including compression | A and B ran on one computer. B ran in a network namespace that held only a loopback interface. Its only route out was a TCP relay to A, which also logged the bytes. A host firewall rule blocked A from every network outside that computer. Both endpoints had every network other than Gnutella2 off. B connected to A. Compression was off on both endpoints, and neither handshake announced a content encoding |
| Expected observation | A ping with an empty body sent by one endpoint and a pong with an empty body sent by the other, on the established connection |
| Ping: UTC time, direction and form | A to B: 21:24:04.941, 21:25:13.449, 21:26:24.185, 21:27:34.953 and 21:28:43.584, each in form F3, `48 00 50 49`. B to A: none observed |
| Pong: UTC time, direction and form | B to A: 21:24:04.941, 21:25:13.450, 21:26:24.185, 21:27:34.955 and 21:28:43.586, each in form F2, `08 50 4F`. A to B: none observed |
| Result and limits | In the observation window, A sent empty pings in form F3 and B sent empty pongs in form F2. Neither endpoint closed the connection before the operator did. One run of two released builds shows what those builds did under these settings. It does not show which form other builds, roles or directions use. B sent no ping during the run, so a ping from B to A and a pong from A to B are untested. An earlier connection, at 21:19 UTC, was ended after 10 seconds by a fault in the test relay and is not part of this record |

Times come from the relay log, which recorded the bytes as they passed. The forms come from decoding the G2 frames in that log within the observation window. The raw log and the peer identifiers stay outside this record.
