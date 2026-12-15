# Crawlora DEX Screener API client for PHP (`crawlora/dexscreener`)

This PHP package calls Crawlora's hosted DEX Screener API at `https://api.crawlora.net/api/v1`. It exposes 13 endpoints covering decentralized exchange pairs, multi-chain tokens, profiles, boosts, and orders. It does not call or scrape DEX Screener directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-php-pricing)

## Install

```sh
composer require crawlora/dexscreener
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Dexscreener\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("dexscreener-chains", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 13 API operations.

## Supported DEX Screener API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-dexscreener/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-dexscreener). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-dexscreener/blob/main/docs/usage.md).
