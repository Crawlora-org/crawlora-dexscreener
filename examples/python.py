import os

from crawlora_dexscreener import DexScreenerClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with DexScreenerClient(api_key=api_key) as client:
    chains = client.chains()
    print('chains', chains)
    search = client.search(q='SOL/USDC')
    print('search', search)
