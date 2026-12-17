# Sources — retry-storm (FICTIONAL DEMO)

| Claim in the post | Source | What the source says |
|---|---|---|
| Failover on February 11, replica ready in 4 minutes | Tallybird postmortem: https://status.tallybird.example/postmortems/2026-02-11 | "Failover completed at 14:06 UTC, four minutes after the primary became unreachable." |
| 41,300 clients reconnected | same | "approximately 41,300 API clients" |
| Retry policy: five attempts, two seconds apart, no jitter | same, appendix B | "max_retries=5, backoff=2s fixed, jitter disabled" |
| 3 hours 12 minutes to recover | same | "Full recovery at 17:14 UTC" |
| Fix: add random jitter | same, remediation | "Enabled full jitter on client retries" |
| "A loan against the future" | Opinion, framed as the author's take | — |
