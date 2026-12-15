# DEX Screener clients for Crawlora

Official Crawlora client packages for the hosted DEX Screener API. Access 13 API endpoints covering decentralized exchange pairs, multi-chain tokens, profiles, boosts, and orders from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape DEX Screener locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by DEX Screener or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/dexscreener`](javascript/README.md)
- Python: [`crawlora-dexscreener`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-dexscreener`](go.mod)
- Ruby: [`crawlora-dexscreener`](ruby/README.md)
- Java: [`net.crawlora:crawlora-dexscreener:0.1.0`](java/README.md)
- PHP: [`crawlora/dexscreener`](php/README.md)
- Rust: [`crawlora-dexscreener`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 13 selected public DEX Screener API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/dexscreener/ads` | `dexscreener-ads` | List DEX Screener token ads |
| `GET` | `/dexscreener/chains` | `dexscreener-chains` | List DEX Screener chains and DEX venues |
| `GET` | `/dexscreener/community-takeovers` | `dexscreener-community-takeovers` | List DEX Screener community takeovers |
| `GET` | `/dexscreener/metas` | `dexscreener-metas` | List DEX Screener trending metas |
| `GET` | `/dexscreener/metas/{slug}` | `dexscreener-meta` | Get one DEX Screener meta with its pairs |
| `GET` | `/dexscreener/multi-chain/tokens/{token_addresses}` | `dexscreener-tokens-multi-chain` | Get pair data for token addresses across chains |
| `GET` | `/dexscreener/orders/{chain_id}/{token_address}` | `dexscreener-orders` | Get a token's order records |
| `GET` | `/dexscreener/pairs/{chain_id}/{pair_id}` | `dexscreener-pair` | Get DEX Screener pairs |
| `GET` | `/dexscreener/search` | `dexscreener-search` | Search DEX Screener pairs |
| `GET` | `/dexscreener/token-boosts` | `dexscreener-token-boosts` | List DEX Screener boosted tokens |
| `GET` | `/dexscreener/token-pairs/{chain_id}/{token_address}` | `dexscreener-token-pairs` | List pairs for a token |
| `GET` | `/dexscreener/token-profiles` | `dexscreener-token-profiles` | List DEX Screener token profiles |
| `GET` | `/dexscreener/tokens/{chain_id}/{token_addresses}` | `dexscreener-tokens` | Get pair data for token addresses on one chain |

## License

MIT. See [LICENSE](LICENSE).
