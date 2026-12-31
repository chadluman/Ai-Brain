---
status: draft
owner: vault-owner
created: 2026-12-31
last_verified: 2026-12-31
review_by: 2027-03-31
risk: R0
tags: [skill, reference, web, mobile, maps, geocoding]
sources:
  - https://operations.osmfoundation.org/policies/tiles/
  - https://operations.osmfoundation.org/policies/nominatim/
  - https://www.openstreetmap.org/copyright
  - https://developers.google.com/maps/api-security-best-practices
  - https://developers.google.com/maps/documentation/geocoding/policies
  - https://maplibre.org/maplibre-gl-js/docs/
  - https://www.rfc-editor.org/rfc/rfc7946.html
  - https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html
---

# Maps and Geocoding Integration

Verified 2026-12-31 against public official documentation. Use with [Third-Party Service Evaluation](../SKILL.md) when a web or mobile feature displays maps or converts addresses to coordinates (geocoding), or coordinates to addresses (reverse geocoding). Collecting a device's location is covered separately in [Location Permissions and Location Data](../../mobile-security-privacy/references/location-permissions-and-data.md). Provider terms, prices, and quotas must be rechecked for the selected plan and region.

## Choose the Scope

Record which capabilities are actually needed: showing one address, an interactive map, address search, autocomplete, reverse geocoding, routing, or offline maps. Each may use a different service and license.

- If showing a business address is enough, consider a text address and a link that opens the user's map application. This avoids embedding a map and sending requests to a map provider on page load; it is an engineering recommendation.
- Compare a hosted commercial platform, a hosted OpenStreetMap-derived provider, and self-hosted tiles or geocoding. The [OpenStreetMap Foundation tile policy](https://operations.osmfoundation.org/policies/tiles/) lists these OpenStreetMap-based alternatives.
- Separate the rendering library from the data provider. [MapLibre GL JS](https://maplibre.org/maplibre-gl-js/docs/) is a TypeScript library that renders vector tiles in a browser using WebGL and a style document; MapLibre Native covers Android, iOS, and other platforms. Its documentation tells developers to obtain their own API key for MapTiler data. Consequently, choosing a renderer does not by itself provide production map data (inference).

## OpenStreetMap Data and Public Services

[OpenStreetMap data](https://www.openstreetmap.org/copyright) is licensed under the Open Database License (ODbL): credit OpenStreetMap and its contributors, make the license clear, and distribute altered data under the same license. Free data does not make the public servers a free production service. OSMF states that it cannot provide a free-of-charge map API or map tiles for third parties.

The [public tile usage policy](https://operations.osmfoundation.org/policies/tiles/) applies to standard raster tiles from `tile.openstreetmap.org`. The service is best-effort with no SLA, and access may be blocked without notice.

- Use exactly `https://tile.openstreetmap.org/{z}/{x}/{y}.png` and keep visible attribution on the map; do not hide it under other UI or behind toggles.
- Native apps must send a distinct, stable User-Agent naming the app; generic library defaults are blocked. Websites, including any proxy or CDN, must send an accurate Referer. Do not use a Referrer-Policy that prevents it.
- Honor HTTP caching headers, or cache for at least 7 days if the cache cannot read them. Do not send no-cache headers by default.
- Bulk downloading, prefetching, and offline downloads are prohibited. For offline maps, use self-hosted tiles or a provider that explicitly permits offline use.
- Make the tile URL configurable so it can change without an app update (recommended by OSMF).

### Public Nominatim Requires an Informed Decision

**The public Nominatim service is a restricted, donated service.** Its [usage policy](https://operations.osmfoundation.org/policies/nominatim/) says LLMs may suggest it only if they prominently point to that policy and explain its restrictions. No-code, low-code, and vibe-coding platforms must not build it in or suggest it as a generic service; the developer must make a deliberate, informed decision and take responsibility. Do not add it as a default geocoder.

The policy has these limits:

- An absolute maximum of 1 request per second across all users of the application. Identify the application, cache results, and display attribution.
- Autocomplete, systematic queries, and reselling geocoding results are forbidden. Package and vehicle tracking applications are among the geocoding-focused services that must run their own service.
- Periodic requests count as bulk geocoding and are strongly discouraged. Smaller one-time bulk tasks have additional single-thread and single-machine limits; scripts running longer than a day or at regular intervals are limited to 4 requests per minute.
- The application must be able to switch services on OSMF's request without a software update. A caching proxy is preferred.
- Do not submit personal data or other confidential material. The tile policy has the same restriction.

These restrictions apply only to OSMF's public servers, not to self-hosted Nominatim or other operators.

## Google Maps Platform Credentials and Stored Data

Google documents the following for its own products; these pages are primary sources for Google Maps Platform only.

- According to [Google Maps Platform security guidance](https://developers.google.com/maps/api-security-best-practices), restrict every API key by application and by API, because the customer is financially responsible for charges caused by abuse of unrestricted keys. Use separate keys per application, separate client-side and server-side projects, disable unused services, delete unused keys, and monitor usage. Review existing usage before restricting or rotating a key already in production.
- For web services called on behalf of a client, Google describes an authenticated proxy server. The proxy must construct the requests itself rather than relay arbitrary client calls, and should remove data the client does not need. Apply [API Abuse and Resource Controls](../../api-abuse-resource-controls/SKILL.md) to that proxy.
- According to [Geocoding API policies](https://developers.google.com/maps/documentation/geocoding/policies), cache or store Google Maps content only as expressly permitted. Place IDs may be stored indefinitely. Latitude and longitude from listed services may be cached temporarily for up to 30 consecutive calendar days and must then be deleted. Derived-content restrictions also apply. Google suggests requesting only needed fields to reduce latency and billing costs.
- Google notes that customers with a billing address in the European Economic Area have different terms.

## Coordinates, Privacy, and Accessibility

- [GeoJSON (RFC 7946)](https://www.rfc-editor.org/rfc/rfc7946.html) orders coordinates as longitude, then latitude, using WGS 84 decimal degrees. Use named fields for internal latitude and longitude and test an asymmetric coordinate at every conversion boundary (engineering recommendation). GeoJSON itself provides no privacy or integrity protection, and the RFC warns that obscuring locations may not prevent re-identification.
- Record where each stored address and coordinate came from and which provider terms govern it. Keep user-entered addresses separate from provider-returned content so caching, deletion, and provider migration rules can be applied to each.
- Let users confirm an ambiguous or low-confidence geocoding result and enter an address manually. Render place names and popup content as text, not as trusted HTML.
- [WCAG 2.2 success criterion 2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) requires a single-pointer alternative to dragging, unless dragging is essential or determined by the user agent. Its examples include a map with buttons to move the view. Also provide an equivalent list or text view of the places shown (engineering recommendation).

## Workflow and Verification

1. Record the decision and exit path in a [Technology ADR](../../../60-Templates/Technology%20ADR.md) when the choice is material. Estimate cost from map loads, searches, autocomplete requests, and bulk jobs using the provider's current pricing.
2. Complete exact-version reviews for every map SDK and library. Creating provider accounts, accepting terms, enabling billing, or sending real user addresses is R3 and requires explicit authorization.
3. Test with synthetic addresses and dummy locations: map loads, attribution remains visible on small screens, keyboard and non-dragging controls work, manual address entry works, and an outage or exceeded quota leaves a usable text fallback.
4. Confirm that provider switching works without a new release when the selected service requires it, and that expired or provider-restricted cached data is deleted.
5. For OSMF public tiles, inspect the headers actually sent by the deployed site or released app and any proxy; OSMF notes that reading source code alone is insufficient.

## Sources and Boundaries

| Source | Publisher | Version or date | Use |
|---|---|---|---|
| [Tile Usage Policy](https://operations.osmfoundation.org/policies/tiles/) | OpenStreetMap Foundation | Living policy | Public raster tile requirements and alternatives |
| [Nominatim Usage Policy](https://operations.osmfoundation.org/policies/nominatim/) | OpenStreetMap Foundation | Living policy | Public geocoding restrictions |
| [Copyright and License](https://www.openstreetmap.org/copyright) | OpenStreetMap | Living page | ODbL and attribution |
| [Google Maps Platform security guidance](https://developers.google.com/maps/api-security-best-practices) | Google for Developers | Updated 2026-12-29 UTC; CC BY 4.0 text | API key restrictions and proxies |
| [Policies and attributions for Geocoding API](https://developers.google.com/maps/documentation/geocoding/policies) | Google for Developers | Updated 2026-12-19 UTC | Storage and caching restrictions |
| [MapLibre GL JS](https://maplibre.org/maplibre-gl-js/docs/) | MapLibre | Living page | Renderer and data separation |
| [RFC 7946](https://www.rfc-editor.org/rfc/rfc7946.html) | IETF | August 2016 | GeoJSON coordinates and privacy |
| [Understanding SC 2.5.7](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html) | W3C WAI | Living explanatory page | Non-dragging alternatives |

Except where stated, reuse licenses were not recorded; this note only summarizes and links to the sources. Apple MapKit, Mapbox, routing services, and provider pricing were not reviewed. Re-check when a provider, its terms, or its usage policy changes. This reference has not been exercised in a project.
