𝗧𝗵𝗲 𝗱𝗮𝘁𝗮𝗯𝗮𝘀𝗲 𝘄𝗮𝘀 𝗱𝗼𝘄𝗻 𝗳𝗼𝗿 𝟰 𝗺𝗶𝗻𝘂𝘁𝗲𝘀. 𝗧𝗵𝗲 𝗼𝘂𝘁𝗮𝗴𝗲 𝗹𝗮𝘀𝘁𝗲𝗱 𝟯 𝗵𝗼𝘂𝗿𝘀.

Tallybird's primary database failed over on February 11. The replica was ready in 4 minutes.

Then 41,300 clients came back at once.

Each one had the same retry policy: five attempts, two seconds apart, no jitter. Polite on its own. A metronome in a crowd.

Every two seconds, the new primary took a synchronized wave of reconnects and fell over again. The failover worked. The retries kept undoing it.

Per Tallybird's own postmortem, it took 3 hours and 12 minutes to stop the clients from helping.

This is the part nobody puts on the architecture diagram. A retry isn't free. It's a loan against the future, and the interest is paid by whoever comes back online next.

The fix was one line: add random jitter.

The expensive part was learning that the "resilience" config was the outage.

When did you last check what your clients do when you come back?

#SRE #Reliability #Postmortem

---
First comment:
Tallybird's postmortem: https://status.tallybird.example/postmortems/2026-02-11
(FICTIONAL DEMO: this company and incident don't exist.)
