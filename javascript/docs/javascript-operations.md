# Crawlora DEX Screener JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `13`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| dexscreener | `dexscreener.ads` | `dexscreener-ads` | `GET /dexscreener/ads` | none | `ApiKeyAuth` | `DexscreenerAdsResponse` |  |
| dexscreener | `dexscreener.chains` | `dexscreener-chains` | `GET /dexscreener/chains` | none | `ApiKeyAuth` | `DexscreenerChainsResponse` |  |
| dexscreener | `dexscreener.communityTakeovers` | `dexscreener-community-takeovers` | `GET /dexscreener/community-takeovers` | none | `ApiKeyAuth` | `DexscreenerCommunityTakeoversResponse` |  |
| dexscreener | `dexscreener.metas` | `dexscreener-metas` | `GET /dexscreener/metas` | none | `ApiKeyAuth` | `DexscreenerMetasResponse` |  |
| dexscreener | `dexscreener.meta` | `dexscreener-meta` | `GET /dexscreener/metas/{slug}` | `slug` (path string required) | `ApiKeyAuth` | `DexscreenerMetaResponse` |  |
| dexscreener | `dexscreener.tokensMultiChain` | `dexscreener-tokens-multi-chain` | `GET /dexscreener/multi-chain/tokens/{token_addresses}` | `token_addresses` (path string required) | `ApiKeyAuth` | `DexscreenerTokensMultiChainResponse` |  |
| dexscreener | `dexscreener.orders` | `dexscreener-orders` | `GET /dexscreener/orders/{chain_id}/{token_address}` | `chain_id` (path string required)<br>`token_address` (path string required) | `ApiKeyAuth` | `DexscreenerOrdersResponse` |  |
| dexscreener | `dexscreener.pair` | `dexscreener-pair` | `GET /dexscreener/pairs/{chain_id}/{pair_id}` | `chain_id` (path string required)<br>`pair_id` (path string required) | `ApiKeyAuth` | `DexscreenerPairResponse` |  |
| dexscreener | `dexscreener.search` | `dexscreener-search` | `GET /dexscreener/search` | `q` (query string required) | `ApiKeyAuth` | `DexscreenerSearchResponse` |  |
| dexscreener | `dexscreener.tokenBoosts` | `dexscreener-token-boosts` | `GET /dexscreener/token-boosts` | `top` (query boolean) | `ApiKeyAuth` | `DexscreenerTokenBoostsResponse` |  |
| dexscreener | `dexscreener.tokenPairs` | `dexscreener-token-pairs` | `GET /dexscreener/token-pairs/{chain_id}/{token_address}` | `chain_id` (path string required)<br>`token_address` (path string required) | `ApiKeyAuth` | `DexscreenerTokenPairsResponse` |  |
| dexscreener | `dexscreener.tokenProfiles` | `dexscreener-token-profiles` | `GET /dexscreener/token-profiles` | `recent_updates` (query boolean) | `ApiKeyAuth` | `DexscreenerTokenProfilesResponse` |  |
| dexscreener | `dexscreener.tokens` | `dexscreener-tokens` | `GET /dexscreener/tokens/{chain_id}/{token_addresses}` | `chain_id` (path string required)<br>`token_addresses` (path string required) | `ApiKeyAuth` | `DexscreenerTokensResponse` |  |
