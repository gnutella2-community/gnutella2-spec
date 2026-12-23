# Direct TCP exchange record

**Status.** Pending. Create one copy per controlled observation. Fill in the observed fields only after the run. The [framing page](../specifications/framing.md#f1--reading-the-historical-description) defines the forms F2 and F3.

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

Distinguish decoded G2 frames from transport bytes. Record an unexpected encoding as observed. If no pong is observed, record that. This sheet serves the framing topic, which covers pings and pongs with an empty body on one TCP connection. Record those only. Each later topic brings its own sheet. Keep raw traffic and peer identifiers outside the report. Assess independence separately before making an interoperability claim.
