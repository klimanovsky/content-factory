# Fact-check — retry-storm (FICTIONAL DEMO)

| # | Claim (as written) | Verdict | Source | Note / fix |
|---|---|---|---|---|
| 1 | "failed over on February 11", "ready in 4 minutes" | ✅ | postmortem, timeline | — |
| 2 | "41,300 clients" | ⚠️ | postmortem, summary | Source says "approximately 41,300". Write "about 41,300", or keep the exact number only if the appendix has it |
| 3 | "five attempts, two seconds apart, no jitter" | ✅ | postmortem, appendix B | — |
| 4 | "3 hours and 12 minutes" | ⚠️ | postmortem, timeline | Primary failed 14:02, recovery 17:14: that's 3h 12m from the *failure*, not from the failover. The post's framing ("took 3 hours and 12 minutes to stop the clients") counts from 14:06, which gives 3h 08m. Pick one start point and say it |
| 5 | "The fix was one line" | ❓ | postmortem, remediation | The postmortem lists the jitter change plus a connection-rate limiter. "One line" overstates it. Suggest: "The main fix was a single setting: random jitter." |
| 6 | "a loan against the future" | — | opinion | Clearly framed as opinion. OK |

**Verdict: ready after fixes** — rows 2, 4, 5.
