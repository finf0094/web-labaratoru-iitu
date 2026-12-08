# 4. UML diagrams of the platform

Eleven UML diagrams (more than the required eight) were written in PlantUML [@plantuml] following UML 2.5.1 [@omg2017uml]: five structural and six behavioural (Table 5). They are based on the real code and the architecture document of the platform [@examrepo2026]. Every diagram was opened in the open-access PlantUML online editor; a screenshot of the whole workspace for each diagram is given in Appendix A, and the links are in Table 6 (Section 4.12).

| No. | Diagram | Kind | What it shows |
|----|----------------|------------|----------------------------------------------|
| 01 | Use case diagram | Behavioural | Actors and functions |
| 02 | Class diagram | Structural | Domain model from the database schema |
| 03 | Component diagram | Structural | Modules and shared packages |
| 04 | Deployment diagram | Structural | Devices, containers, classroom hub |
| 05 | Sequence diagram | Behavioural | Answering during a connection loss |
| 06 | Activity diagram | Behavioural | Server check of the hash chain |
| 07 | State machine diagram | Behavioural | Attempt life cycle and connection states |
| 08 | Object diagram | Structural | One attempt with its hash chain |
| 09 | Package diagram | Structural | Monorepo structure |
| 10 | Timing diagram | Behavioural | Scenario S3 on a time axis |
| 11 | Communication diagram | Behavioural | Examiner capture request |

: Table 5. UML diagrams created for the platform

## 4.1 Use case diagram

![Figure 13. Use case diagram of the exam platform (PlantUML)](figures/uml/01-use-case.png){width=95%}

The use case diagram shows who uses the platform and for what. The student signs in, takes a written exam (also without the Internet, or offline from the start with a start code), takes an oral exam over a video call and sees the result. Taking an exam always *includes* a preflight check of the camera and light and the synchronisation of sealed events. The examiner authors exams, monitors live attempts, reviews the timeline of an attempt and publishes results; the administrator manages users. The student's phone is a separate actor: it streams a second camera.

## 4.2 Class diagram

![Figure 14. Class diagram of the exam platform (PlantUML)](figures/uml/02-class.png){width=95%}

The class diagram is the domain model built from the real database schema: users, exams, questions, participants, attempts, events, answers, markers, decisions and blobs. The central class is Attempt. Each attempt has an ordered list of events (append-only, with seq, prevHash, hash and mac) and answers that are rebuilt from these events. Markers from proctoring and the final decision of the examiner are linked to the attempt, so the decision is always made by a person on the basis of the stored record.

## 4.3 Component diagram

![Figure 15. Component diagram of the exam platform (PlantUML)](figures/uml/03-component.png){width=95%}

The component diagram shows the modules and their interfaces. In the browser, the exam, proctoring and oral modules all write through the offline module (IndexedDB event log, sync loop, chunk upload). The shared packages contracts (Zod schemas) and integrity (JCS, SHA-256 chain, HMAC) are used by both the browser and the server, so both sides compute the hash in exactly the same way. The API is a modular monolith on Fastify; a separate worker does analysis, risk scoring and data retention.

## 4.4 Deployment diagram

![Figure 16. Deployment diagram of the exam platform (PlantUML)](figures/uml/04-deployment.png){width=95%}

The deployment diagram shows where the software runs. The SPA and IndexedDB live in the student's browser; the Flutter app runs on the phone; an optional mini-PC in the classroom (hub) relays synchronisation when the whole building loses the Internet. On the server, Docker Compose runs Caddy (TLS and reverse proxy), the API, the worker, PostgreSQL 17 and the LiveKit media server.

## 4.5 Sequence diagram

![Figure 17. Sequence diagram of the exam platform (PlantUML)](figures/uml/05-sequence.png){width=95%}

The sequence diagram shows the key scenario of the research: answering during a connection loss. The answer is appended to the local log, chained with SHA-256 and signed with HMAC, and saved in one IndexedDB transaction, so the student sees "Answer saved". The sync request fails, and the loop waits with back-off. When the network returns, the browser's online event wakes the loop, which sends the unacknowledged events; the server checks the chain, inserts the events and returns an acknowledgement.

## 4.6 Activity diagram

![Figure 18. Activity diagram of the exam platform (PlantUML)](figures/uml/06-activity.png){width=95%}

The activity diagram shows how the server checks a batch of events. Already accepted events are skipped, a gap in the sequence stops the batch, and each new event must have the correct previous hash, hash and HMAC. A broken chain does not annul the attempt automatically: the attempt is sent to manual review. This is how the principle "a person decides" is put into the algorithm.

## 4.7 State machine diagram

![Figure 19. State machine diagram of the exam platform (PlantUML)](figures/uml/07-state.png){width=95%}

The state machine diagram shows the life of an attempt (active → submitted or terminated → ready for review → decided) and, inside the active state, the connection states online, slow and offline. The thresholds come from the code: a request slower than 800 ms means "slow", three failures in a row mean "offline". In the offline state answers are sealed locally and the risk score is not raised — a network drop is never treated as a violation.

## 4.8 Object diagram

![Figure 20. Object diagram of the exam platform (PlantUML)](figures/uml/08-object.png){width=95%}

The object diagram is a snapshot of one attempt with three events. Each event stores the hash of the previous one, so the objects form a chain: e1 (session started) → e2 (network changed to offline) → e3 (answer B to question 4). The attempt stores the last sequence number and the last hash. The diagram makes the abstract idea of a hash chain concrete.

## 4.9 Package diagram

![Figure 21. Package diagram of the exam platform (PlantUML)](figures/uml/09-package.png){width=95%}

The package diagram shows the structure of the monorepo: apps (web, api, mobile), shared packages (contracts, integrity) and infrastructure. The exam, proctoring and oral packages depend on the offline package, and both web and api import the same contracts and integrity packages. The diagram helps a new developer find where each part of the code lives.

## 4.10 Timing diagram

![Figure 22. Timing diagram of the exam platform (PlantUML)](figures/uml/10-timing.png){width=95%}

The timing diagram shows scenario S3 on a time axis. The network goes down at 20 s and comes back at 80 s. During the outage the client is offline, but the number of locally saved answers keeps growing (from 3 to 8). About 0.3 s after the network returns, the server copy also has 8 answers. The diagram links the UML model to the measured delivery time in Figure 6.

## 4.11 Communication diagram

![Figure 23. Communication diagram of the exam platform (PlantUML)](figures/uml/11-communication.png){width=95%}

The communication diagram shows how an examiner requests a video fragment. The request is stored as a command; the student's sync loop receives it with the next acknowledgement, cuts a fragment from the ring buffer (20 s before and after), uploads the chunks and reports an evidence.fragment event. Because the command travels with the normal sync, it also works after an outage, and no constant video stream is needed.

## 4.12 Links to the online workspace

