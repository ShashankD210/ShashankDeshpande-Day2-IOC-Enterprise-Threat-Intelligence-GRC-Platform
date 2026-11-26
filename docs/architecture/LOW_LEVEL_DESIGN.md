# Low-Level Design (LLD)

## Initial CLI sequence
1. Parse arguments and configuration.
2. Read UTF-8 IOC file; ignore blank lines and comments.
3. Validate and canonicalise each address; reject non-global addresses.
4. Deduplicate while preserving input order.
5. For each IOC, call OTX general endpoint over HTTPS.
6. Apply request timeout and bounded retry on 429/transient 5xx/network errors.
7. Extract country and pulse count; calculate `min(100, pulse_count * 10)`.
8. Record failures as `Lookup failed` / `N/A`; do not silently omit failed indicators.
9. Render Markdown; write only to user-selected output path.

## Normalised record (target schema)
- `indicator`: canonical IP string
- `indicator_type`: `ipv4` or `ipv6`
- `provider`: provider identifier
- `country`: provider-reported country or unknown
- `provider_observation_count`: integer
- `score`: integer or null
- `score_method`: explicit method/version
- `confidence`: provider-supplied value only, otherwise null
- `first_seen`, `last_seen`, `queried_at`: UTC timestamps
- `request_status`: success, rate_limited, error
- `source_reference`: provider pulse/reference IDs where permitted

## Error policy
Authentication failures stop repeated retries. 429 honours `Retry-After` with a 60-second cap. 5xx/network failures use bounded exponential backoff. Invalid JSON and schema changes are surfaced. Avoid logging API keys, full request headers, or sensitive raw payloads.

## Future API design
If a REST API is introduced, use authenticated endpoints, strict request schemas, pagination, per-user quotas, request IDs, CSRF protection for browser sessions, and explicit authorization checks. Never expose provider API keys to browser clients.
