# Crawlora DEX Screener API client for Java

The official Java client for Crawlora's hosted DEX Screener API. It exposes 13 endpoints covering decentralized exchange pairs, multi-chain tokens, profiles, boosts, and orders. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-dexscreener</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-java-console) to get an API key.

```java
import net.crawlora.dexscreener.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.chains(Map.of());
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported DEX Screener API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-dexscreener/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-dexscreener)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-java-api-docs)
