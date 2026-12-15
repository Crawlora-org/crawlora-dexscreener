# Crawlora DEX Screener Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `13`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dexscreener | `dexscreener.ads` | `dexscreener-ads` | `GET /dexscreener/ads` | none | `ApiKeyAuth` | `DexscreenerAdsResponse` |  |
| dexscreener | `dexscreener.chains` | `dexscreener-chains` | `GET /dexscreener/chains` | none | `ApiKeyAuth` | `DexscreenerChainsResponse` |  |
| dexscreener | `dexscreener.community_takeovers` | `dexscreener-community-takeovers` | `GET /dexscreener/community-takeovers` | none | `ApiKeyAuth` | `DexscreenerCommunityTakeoversResponse` |  |
| dexscreener | `dexscreener.metas` | `dexscreener-metas` | `GET /dexscreener/metas` | none | `ApiKeyAuth` | `DexscreenerMetasResponse` |  |
| dexscreener | `dexscreener.meta` | `dexscreener-meta` | `GET /dexscreener/metas/{slug}` | `slug` (path String required) | `ApiKeyAuth` | `DexscreenerMetaResponse` |  |
| dexscreener | `dexscreener.tokens_multi_chain` | `dexscreener-tokens-multi-chain` | `GET /dexscreener/multi-chain/tokens/{token_addresses}` | `token_addresses` (path String required) | `ApiKeyAuth` | `DexscreenerTokensMultiChainResponse` |  |
| dexscreener | `dexscreener.orders` | `dexscreener-orders` | `GET /dexscreener/orders/{chain_id}/{token_address}` | `chain_id` (path String required)<br>`token_address` (path String required) | `ApiKeyAuth` | `DexscreenerOrdersResponse` |  |
| dexscreener | `dexscreener.pair` | `dexscreener-pair` | `GET /dexscreener/pairs/{chain_id}/{pair_id}` | `chain_id` (path String required)<br>`pair_id` (path String required) | `ApiKeyAuth` | `DexscreenerPairResponse` |  |
| dexscreener | `dexscreener.search` | `dexscreener-search` | `GET /dexscreener/search` | `q` (query String required) | `ApiKeyAuth` | `DexscreenerSearchResponse` |  |
| dexscreener | `dexscreener.token_boosts` | `dexscreener-token-boosts` | `GET /dexscreener/token-boosts` | `top` (query bool) | `ApiKeyAuth` | `DexscreenerTokenBoostsResponse` |  |
| dexscreener | `dexscreener.token_pairs` | `dexscreener-token-pairs` | `GET /dexscreener/token-pairs/{chain_id}/{token_address}` | `chain_id` (path String required)<br>`token_address` (path String required) | `ApiKeyAuth` | `DexscreenerTokenPairsResponse` |  |
| dexscreener | `dexscreener.token_profiles` | `dexscreener-token-profiles` | `GET /dexscreener/token-profiles` | `recent_updates` (query bool) | `ApiKeyAuth` | `DexscreenerTokenProfilesResponse` |  |
| dexscreener | `dexscreener.tokens` | `dexscreener-tokens` | `GET /dexscreener/tokens/{chain_id}/{token_addresses}` | `chain_id` (path String required)<br>`token_addresses` (path String required) | `ApiKeyAuth` | `DexscreenerTokensResponse` |  |
