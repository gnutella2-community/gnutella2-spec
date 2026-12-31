# Direct TCP exchange record

**Status.** Blank sheet. Create one copy per controlled observation of empty pings and pongs on one TCP connection. Fill in the observed fields only after the run. The page on [ping and pong](../specifications/framing.md#the-bytes-of-an-empty-ping-and-pong) defines the forms F2, F3 and F5.

| Field | Record |
|---|---|
| Run ID and UTC date | Pending |
| Endpoint A, released version, role, architecture | Pending |
| Endpoint B, released version, role, architecture | Pending |
| Local isolation and agreed TCP settings, including compression | Pending |
| Expected observation | A ping with an empty body sent by one endpoint and a pong with an empty body sent by the other, on the established connection |
| Ping: UTC time, direction and form | Pending |
| Pong: UTC time, direction and form | Pending |
| Result and limits | Pending |

Distinguish decoded G2 frames from transport bytes. Record an unexpected encoding as observed. If no pong is observed, record that. Record only pings and pongs with an empty body: this sheet serves that topic only. A run about another topic needs a sheet of its own. Keep raw traffic and peer identifiers outside the report. Assess independence separately before making an interoperability claim.
