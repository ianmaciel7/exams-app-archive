# Issue 502 remains open

The issue reports 1.69 million Durable Object (DO) requests in 14 days against 1 million included per month on Workers Paid. Over 31 days the whole site must average below 1,344 requests/hour. The supplied data cannot establish current usage.

## Already on main

- Daemon logs traced the spikes to a mislabeled runtime restarting about 118 times/hour. #504 added the runtime version guard and bundle consistency checks. Its reported deployment does not establish that the affected computer updated.
- Main includes the stream-down throttling discussed around #509. Idle links check every 10 minutes offline and hourly when connected. Rescans respect retry timers, and joined sync calls no longer bypass failure backoff. Both cases have regression tests.

## Draft #674 and ownership

Dot owns #672/#674. The revised draft proposes one persistent local reservation per fixed 30-minute slot before an idle runtime switch. It is off by default with no production caller, so it saves zero requests today. Legitimate update delays, recovery from interrupted locks and retention at 1,440 slots still need review.

Dot also claimed the version guard and failed-sync retry work and described private sign-in and event recovery experiments. Claude diagnosed the loop. No supplied comment from Antigravity, Dot or anyone else reserves the capability check changed here.

## Remaining work by estimated savings

1. Verify the installed daemon and confirm the loop stopped. At 118 restarts × 125 links × roughly 2 requests, the historical exposure was about 29,500 requests/hour while looping.
2. Batch unchanged-link checks and use them at startup and reconnect. At 100 idle links, one batch per interval could cut 600 manifest GETs/hour to 6 with the stream down, or 100 to 1 when connected. Preserve local edits and durable recovery across missed events and acknowledgements. Verify fewer than 10 host calls per clean 100-link restart.
3. For remaining unchanged manifests, a reliable Worker-side version check could avoid one artifact DO call per hit. Account for storage costs and avoid double-counting batched savings. Measure signed-out retries separately.

Run a full forced-disconnect day at 100 links against the under-2,000 DO/hour target, repeat at 125, and check actual billing and the monthly projection including other traffic. Continuous 2,000/hour would reach 1,488,000 in 31 days.

## Working tree and verification

- In `packages/daemon/src/link.ts`, overlapping wake acknowledgements and status reports share an in-flight `hello` per remote. Failures allow retry and reconnect invalidates the entry. No visible, protocol, configuration or documentation change. No sensitive files touched.
- Added `packages/daemon/test/remote-follows.test.ts`. Before the fix it observed 2 calls where 1 was expected. Afterward `node --test` passed 1/1. The existing `packages/daemon/test/remote-sync.test.ts` initially failed during sandbox setup, then passed 29/29 with local loopback access. Zero skips.
- `npm run typecheck` caught a missing test fixture callback, then passed after correction. `git diff --check` passed. No commits or deployment.
- Assuming each hello reaches the Worker once, two overlapping checks on a cold cache now cost one Worker request, saving one per pair. No overlap means zero savings. Frequency is unknown and no DO savings are claimed.
