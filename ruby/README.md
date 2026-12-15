# Crawlora DEX Screener API client for Ruby (`crawlora-dexscreener`)

This Ruby gem calls Crawlora's hosted DEX Screener API at `https://api.crawlora.net/api/v1`. It exposes 13 endpoints covering decentralized exchange pairs, multi-chain tokens, profiles, boosts, and orders; it does not call or scrape DEX Screener directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-ruby-pricing)

## Install

```ruby
gem "crawlora-dexscreener"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/dexscreener"

client = Crawlora::Dexscreener::Client.new
result = client.request("dexscreener-chains", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 13 API operations.

```ruby
client = Crawlora::Dexscreener::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported DEX Screener API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-dexscreener/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-dexscreener) for account setup, the API operation reference, and release history.
