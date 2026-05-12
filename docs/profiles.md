# Report Profiles

Archivist supports four report profiles, selected via the `mode` query parameter.

## BASIC

Essential location and hazard context. Fast and low-cost.

**Layers:** Geocoding, weather, terrain, translation, and source health metadata.

**Use for:** Quick location checks, lightweight integrations, status dashboards.

**Plan:** Free.

## STANDARD

Broader source-aware report with infrastructure and alert context. Recommended for most developer use cases.

**Layers:** Basic plus air quality, seismic activity, infrastructure, official alerts, country context, and signal correlation.

**Use for:** Situational awareness, field planning, integration into preparedness tools.

**Plan:** Free.

## FULL

Advanced layers and richer GeoBrief context.

**Layers:** All available — adds fire detection, population exposure, humanitarian context, marine conditions, land cover, satellite land-cover classification (ESA WorldCover), baseline hazard screening, earth observation, and environmental context (NASA POWER).

**Use for:** Comprehensive location analysis, research, humanitarian and disaster-response planning.

**Plan:** Pro or Business.

## CUSTOM

Specify individual layers via the `layers` parameter.

**Example:** `layers=weather,flood,fire`

Core layers (geocoding, source health, translation) are always included. Up to 8 optional layers may be specified. Protected layers (fire, population, humanitarian context, earth observation) are limited to 2 for Free-tier requests.

**Plan:** Free (limited) or Pro / Business.

## Plan Quotas

| Plan | API Requests / Month |
|------|---------------------|
| Free | 100 |
| Pro | 2,500 |
| Business | 10,000 |
| Enterprise | Custom |

Layer availability may depend on account plan, source availability, and deployment configuration. Skipped or unavailable layers are labeled in the response — Archivist does not hide failures.
