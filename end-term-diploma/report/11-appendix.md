# APPENDIX A. Event types of the local event log

Every action of the student and of the system during an attempt is recorded as an event of the local log. Each event has a sequence number, a type, data, the time on the device, the hash of the previous event, its own hash (SHA-256 of the previous hash and the canonical JSON of the event) and an HMAC with the key of the attempt [@examrepo2026; @rfc8785].

| Event type | When it is created | Main data |
|----------------------|--------------------------------------------|--------------------------|
| session.started | The student starts the attempt (online or with a start code) | exam, device, start time |
| session.resumed | The page is reopened or reloaded | reason |
| answer | The student chooses or changes an answer | question, value |
| network.changed | The connection state changes | from, to (online / slow / offline) |
| proctor.signal | The on-device detector notices something (no face, second face, gaze away, voice, tab switch) | signal type, strength |
| risk.changed | The risk score of the attempt changes | new score, reason |
| hint.shown | A hint is shown to the student (for example, "move closer to the camera") | hint |
| evidence.fragment | A video or audio fragment is cut from the ring buffer | time range, chunk hashes |
| command.received | A command from the examiner arrives with the sync acknowledgement | command type |
| proctoring.mode | The proctoring mode changes (for example, by device capability) | mode |
| session.submitted | The student submits the attempt | submit time |

: Table A.1 – Event types of the local event log

```{=openxml}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

# APPENDIX B. Architecture of the proposed system (UML)

![Figure B.1 – Deployment diagram of the proposed system](../pw-11-data-visualization/figures/uml/04-deployment.png){width=80%}

![Figure B.2 – Sequence diagram: answering during a connection loss](../pw-11-data-visualization/figures/uml/05-sequence.png){width=100%}

![Figure B.3 – State machine diagram of an attempt and of the connection](../pw-11-data-visualization/figures/uml/07-state.png){width=75%}
