# Source Limitations

Archivist provides source-aware location intelligence from open data. Understanding what the data can and cannot tell you is essential.

## Not an Official Emergency Authority

Archivist is not an official emergency authority. Reports are intelligence summaries based on open data and modeled context. Always follow local official guidance during active incidents.

## Official Alerts

- Official alert coverage depends on configured providers and their regional availability.
- **CLEAR** means configured sources were checked and returned no nearby active events — it does **not** mean all hazards are absent.
- Local municipal alerts and alerts from unconfigured sources are not represented.
- Archivist is not the issuing authority for any official alert.

## Model-Derived Signals

Several layers use modeled data rather than direct physical measurements:

- **Weather and air quality** are model-derived, not physical station readings.
- **Marine conditions** are modeled grid data, not buoy observations or official marine warnings. Marine availability does not confirm coastal flooding.
- **Flood / river discharge** is modeled data, not an official flood warning. It may not capture flash flooding or urban drainage.
- **Fire / thermal anomaly** detections are satellite-derived and may include false positives. Urban detections without corroborating evidence are downgraded.

## Open-Data Freshness

- Source freshness varies by provider. Reports label live, cached, stale, skipped, and unavailable source states explicitly.
- Cached reports may be served from an in-TTL cache. Check `meta.cache` for the cache status and age.
- Static demo reports are pre-built samples — they do not reflect current live conditions.

## Geographic Coverage

- Mapped infrastructure data depends on OpenStreetMap volunteer coverage, which varies by region.
- Geocoding resolves place names using open registries. Ambiguous names may require country hints for precision.
- Coastal relevance classification is derived from available signals, not official shoreline geometry.

## Plan Limits

- API requests are subject to monthly plan quotas. Over-limit requests return `429 MONTHLY_QUOTA_EXCEEDED`.
- Playground report generation has daily limits per plan.
- Burst rate limits apply per IP or API key.

## Professional Assessment

Archivist reports should complement, not replace:
- Local emergency services and official warnings
- Professional site assessment and engineering evaluation
- Authoritative hazard maps and climate data
- Certified meteorological, seismological, or hydrological sources
