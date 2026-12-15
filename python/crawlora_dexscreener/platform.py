"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class DexScreenerClient(CrawloraClient):
    """Synchronous DEX Screener API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-dexscreener-python/0.1.0')
        super().__init__(*args, **kwargs)

    def ads(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-ads', params, response_type=response_type, timeout=timeout, headers=headers)

    def chains(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-chains', params, response_type=response_type, timeout=timeout, headers=headers)

    def community_takeovers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-community-takeovers', params, response_type=response_type, timeout=timeout, headers=headers)

    def metas(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-metas', params, response_type=response_type, timeout=timeout, headers=headers)

    def meta(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-meta', params, response_type=response_type, timeout=timeout, headers=headers)

    def tokens_multi_chain(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-tokens-multi-chain', params, response_type=response_type, timeout=timeout, headers=headers)

    def orders(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-orders', params, response_type=response_type, timeout=timeout, headers=headers)

    def pair(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-pair', params, response_type=response_type, timeout=timeout, headers=headers)

    def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def token_boosts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-token-boosts', params, response_type=response_type, timeout=timeout, headers=headers)

    def token_pairs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-token-pairs', params, response_type=response_type, timeout=timeout, headers=headers)

    def token_profiles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-token-profiles', params, response_type=response_type, timeout=timeout, headers=headers)

    def tokens(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('dexscreener-tokens', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncDexScreenerClient(AsyncCrawloraClient):
    """Asynchronous DEX Screener API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-dexscreener-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def ads(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-ads', params, response_type=response_type, timeout=timeout, headers=headers)

    async def chains(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-chains', params, response_type=response_type, timeout=timeout, headers=headers)

    async def community_takeovers(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-community-takeovers', params, response_type=response_type, timeout=timeout, headers=headers)

    async def metas(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-metas', params, response_type=response_type, timeout=timeout, headers=headers)

    async def meta(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-meta', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tokens_multi_chain(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-tokens-multi-chain', params, response_type=response_type, timeout=timeout, headers=headers)

    async def orders(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-orders', params, response_type=response_type, timeout=timeout, headers=headers)

    async def pair(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-pair', params, response_type=response_type, timeout=timeout, headers=headers)

    async def search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def token_boosts(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-token-boosts', params, response_type=response_type, timeout=timeout, headers=headers)

    async def token_pairs(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-token-pairs', params, response_type=response_type, timeout=timeout, headers=headers)

    async def token_profiles(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-token-profiles', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tokens(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('dexscreener-tokens', params, response_type=response_type, timeout=timeout, headers=headers)
