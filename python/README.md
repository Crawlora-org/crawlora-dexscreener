# crawlora-dexscreener — DEX Screener API client for Python

Python client for Crawlora's hosted DEX Screener API. It exposes 13 API endpoints covering decentralized exchange pairs, multi-chain tokens, profiles, boosts, and orders. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-python-homepage); the package does not run a browser or scrape
DEX Screener locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
DEX Screener or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-python-pricing)

## Install

```sh
python -m pip install crawlora-dexscreener
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=dexscreener-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_dexscreener import DexScreenerClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with DexScreenerClient(api_key=api_key) as client:
    result_1 = client.chains()
    print(result_1)
    result_2 = client.search(q='SOL/USDC')
    print(result_2)
```

The package also exports `Client` as an alias for `DexScreenerClient`. Operation
methods are available directly in snake_case and through the `dexscreener`
group. The async package client is `AsyncDexScreenerClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-dexscreener/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-dexscreener/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_dexscreener import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.chains()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-dexscreener/blob/main/examples/python.py) for a complete usage example.

## Supported DEX Screener API endpoints

This package exposes every route below through direct snake_case methods and the `dexscreener` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-dexscreener/blob/main/docs/usage.md) for complete input details.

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

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
