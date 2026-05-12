# Archivist Examples

Example API clients and integration snippets for [Archivist GeoBrief](https://archivistgeo.com).

Archivist generates source-aware GeoBrief reports for locations using open environmental, hazard, infrastructure, exposure, and humanitarian data. Every response labels which sources ran live, which were cached, and which were unavailable. Reports are deterministic, not AI-generated.

- **Website:** [archivistgeo.com](https://archivistgeo.com)
- **API Reference:** [archivistgeo.com/api-reference](https://archivistgeo.com/api-reference)
- **Pricing:** [archivistgeo.com/pricing](https://archivistgeo.com/pricing)
- **Playground:** [archivistgeo.com/playground](https://archivistgeo.com/playground)

> **Important:** Archivist is not an official emergency authority. Reports are source-aware intelligence summaries based on open data and modeled context. They should not replace official warnings, local emergency services, or professional site assessment. Always follow local official guidance during active incidents.

---

## Quick Start

1. **Create an API key** from the [Archivist Dashboard](https://archivistgeo.com/dashboard)
2. **Set your key:**
   ```bash
   export ARCHIVIST_API_KEY=YOUR_ARCHIVIST_API_KEY
   ```
3. **Run an example:**

```bash
# curl
bash examples/curl/generate-report.sh

# JavaScript (Node 18+)
node examples/javascript/generate-report.js

# Python
python examples/python/generate_report.py
```

All examples request a **STANDARD** GeoBrief for Istanbul, Türkiye. Edit the query and mode to explore other locations and profiles.

---

## Quick curl

```bash
curl "https://archivistgeo.com/api/report?query=Istanbul%2C+Turkiye&mode=standard" \
  -H "Authorization: Bearer $ARCHIVIST_API_KEY"
```

---

## Report Profiles

| Profile | Description | Plan |
|---------|-------------|------|
| `basic` | Weather, terrain, translation, source health | Free |
| `standard` | Adds air quality, seismic, infrastructure, official alerts, country context, correlation | Free |
| `full` | All layers — fire, population, marine, land cover, ESA satellite context, baseline hazards, earth observation, NASA POWER, volcano | Pro / Business |
| `custom` | Specify individual layers via the `layers=` parameter | Free (limited) / Pro |

See [profiles.md](docs/profiles.md) for detailed layer descriptions.

---

## Plan Quotas

| Plan | API Requests / Month | Playground / Day | FULL Access |
|------|---------------------|-------------------|-------------|
| Free | 100 | 10 | — |
| Pro | 2,500 | 100 | ✓ |
| Business | 10,000 | 300 | ✓ |
| Enterprise | Custom | Custom | ✓ |

Quota enforcement is server-side. API responses include `meta.quota` with current usage state.

---

## Example Response

See [`docs/api-response-example.json`](docs/api-response-example.json) for a full sample GeoBrief response.

---

## Limitations

Understanding what Archivist can and cannot tell you is essential. See [`docs/limitations.md`](docs/limitations.md) for the full list. Key points:

- **Not an emergency authority** — reports complement, not replace, official guidance
- **CLEAR official alerts** means configured sources found no nearby events — not that all hazards are absent
- **Model-derived signals** (weather, marine, flood, air quality) are approximations
- **Source freshness varies** — every response labels live, cached, stale, skipped, and unavailable states

---

## Environment Variables

| Variable | Required | Default |
|----------|----------|---------|
| `ARCHIVIST_API_KEY` | Yes | — |
| `ARCHIVIST_BASE_URL` | No | `https://archivistgeo.com` |

---

## License

MIT — see [LICENSE](LICENSE).

Copyright (c) 2026 Archivist Geo
