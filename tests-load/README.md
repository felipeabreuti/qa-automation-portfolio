# tests-load

**English** | [Português](README.pt-BR.md)

Load test with k6 against [QuickPizza](https://quickpizza.grafana.com).

Each virtual user asks for a pizza recommendation (`POST /api/pizza`) and then reads the ratings (`GET /api/ratings`), with a 1 to 3 second pause between calls.

## Running

You need [k6](https://grafana.com/docs/k6/latest/set-up/install-k6/). CI uses version 2.3.0; the local run on 2026-11-16 used 2.4.0.

```bash
k6 run load-test.js                    # 100 VUs for 5 min
k6 run -e PROFILE=smoke load-test.js   # 5 VUs for ~35s
```

The result goes to `evidence/summary-<profile>.html`. To change the target: `-e BASE_URL=...` and `-e AUTH_TOKEN=...`.

## Profiles

| Profile | Ramp-up | Steady | Ramp-down |
|---|---|---|---|
| `smoke` | 10s up to 5 VUs | 20s | 5s |
| `load` | 30s up to 100 VUs | 4m | 30s |

## Thresholds

| Metric | Limit |
|---|---|
| `http_req_failed` | < 1% |
| `http_req_duration` | p95 < 400 ms, p99 < 800 ms |
| `recommendation_duration` | p95 < 400 ms |
| `ratings_duration` | p95 < 250 ms |
| `checks` | > 99% |

## Last valid full run

2026-10-06 (run 5): 12,460 requests, 0% errors, p95 of 256.9 ms. Passed every threshold.

- [summary-load.html](evidence/summary-load.html), run 5 report
- [ANALYSIS.md](evidence/ANALYSIS.md) (in Portuguese), comparing the six runs

A local run on 2026-11-16 (run 6) failed with 59% connection errors and one request lasting 15h53m, a sign that the machine generating the load stopped halfway. It is recorded in ANALYSIS.md as invalid and does not replace run 5.

Last smoke run (2026-11-16, k6 2.4.0): 32 iterations, 64 requests, 0% failures, 100% checks and p95 of 256.8 ms. [Smoke report](evidence/summary-smoke.html).

## Notes

- I started with p95 < 800 ms, but the system answers in ~250 ms. With that much headroom latency could double without the test failing, so I lowered the limits close to what was measured and added one per endpoint.
- CI runs only the smoke profile. The full run takes 5 minutes against a public environment and can overload the service, so it stays manual (`workflow_dispatch`).
- Body checks only parse JSON when the response is HTTP 200 and has a body. Responses with no body or invalid JSON fail the check without a secondary error in the test. For the ratings GET I check that `ratings` is a list, not just that some body came back.
- The pause between calls is random so the VUs don't get in sync.
- The HTML reporter is pinned to version 3.0.4.
