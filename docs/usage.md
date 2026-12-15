# DEX Screener API endpoint reference and client usage

This reference lists all 13 public DEX Screener API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/dexscreener`, `crawlora-dexscreener`, and `crawlora-dexscreener` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape DEX Screener locally; Crawlora is independent from and not endorsed by DEX Screener or its owners.

The package tracks the public API contract revision `sha256:4d9da55c269493987c1a2c1797af6678a6b64476d0803b4c043abcef49b3d7ad` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `dexscreener`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `ads` | `ads` | `dexscreener.ads` | `GET /dexscreener/ads` | — | List DEX Screener token ads |
| `chains` | `chains` | `dexscreener.chains` | `GET /dexscreener/chains` | — | List DEX Screener chains and DEX venues |
| `communityTakeovers` | `community_takeovers` | `dexscreener.community_takeovers` | `GET /dexscreener/community-takeovers` | — | List DEX Screener community takeovers |
| `meta` | `meta` | `dexscreener.meta` | `GET /dexscreener/metas/{slug}` | `slug` (path, required) | Get one DEX Screener meta with its pairs |
| `metas` | `metas` | `dexscreener.metas` | `GET /dexscreener/metas` | — | List DEX Screener trending metas |
| `orders` | `orders` | `dexscreener.orders` | `GET /dexscreener/orders/{chain_id}/{token_address}` | `chain_id` (path, required), `token_address` (path, required) | Get a token's order records |
| `pair` | `pair` | `dexscreener.pair` | `GET /dexscreener/pairs/{chain_id}/{pair_id}` | `chain_id` (path, required), `pair_id` (path, required) | Get DEX Screener pairs |
| `search` | `search` | `dexscreener.search` | `GET /dexscreener/search` | `q` (query, required) | Search DEX Screener pairs |
| `tokenBoosts` | `token_boosts` | `dexscreener.token_boosts` | `GET /dexscreener/token-boosts` | `top` (query, optional) | List DEX Screener boosted tokens |
| `tokenPairs` | `token_pairs` | `dexscreener.token_pairs` | `GET /dexscreener/token-pairs/{chain_id}/{token_address}` | `chain_id` (path, required), `token_address` (path, required) | List pairs for a token |
| `tokenProfiles` | `token_profiles` | `dexscreener.token_profiles` | `GET /dexscreener/token-profiles` | `recent_updates` (query, optional) | List DEX Screener token profiles |
| `tokens` | `tokens` | `dexscreener.tokens` | `GET /dexscreener/tokens/{chain_id}/{token_addresses}` | `chain_id` (path, required), `token_addresses` (path, required) | Get pair data for token addresses on one chain |
| `tokensMultiChain` | `tokens_multi_chain` | `dexscreener.tokens_multi_chain` | `GET /dexscreener/multi-chain/tokens/{token_addresses}` | `token_addresses` (path, required) | Get pair data for token addresses across chains |

## Client forms

- JavaScript: import `DexScreenerClient` (also exported as `Client`) from `@crawlora-org/dexscreener`; use `new DexScreenerClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `DexScreenerClient` (also exported as `Client`) from `crawlora_dexscreener`; use `with DexScreenerClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncDexScreenerClient`, used with `async with` and `await`.
- Rust: add `crawlora-dexscreener` with Cargo; import `Client` and the generated operation parameter struct, then call `client.dexscreener.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-dexscreener/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
