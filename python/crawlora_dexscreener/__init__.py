"""Typed DEX Screener client for the Crawlora hosted API."""

from .platform import DexScreenerClient, AsyncDexScreenerClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = DexScreenerClient
AsyncClient = AsyncDexScreenerClient
__version__ = '0.1.0'
DISPLAY_NAME = 'DEX Screener'
PLATFORM = 'dexscreener'
CONTRACT_REVISION = 'sha256:4d9da55c269493987c1a2c1797af6678a6b64476d0803b4c043abcef49b3d7ad'

__all__ = [
    "DexScreenerClient", "AsyncDexScreenerClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
