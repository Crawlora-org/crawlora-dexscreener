from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelDexscreenerResponseDoc = TypedDict('ModelDexscreenerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'msg': NotRequired[str],
}, total=False)

ModelDexscreenerChainsResponseDoc = TypedDict('ModelDexscreenerChainsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelDexscreenerChainInventory],
    'msg': NotRequired[str],
}, total=False)

ModelDexscreenerChainInventory = TypedDict('ModelDexscreenerChainInventory', {
    'chain_count': NotRequired[int],
    'chains': NotRequired[list[ModelDexscreenerChainValue]],
    'degraded': NotRequired[bool],
    'degraded_sources': NotRequired[list[str]],
    'dex_count': NotRequired[int],
    'dexes': NotRequired[list[ModelDexscreenerDexValue]],
    'sources': NotRequired[list[str]],
    'stale_sources': NotRequired[list[str]],
}, total=False)

ModelDexscreenerDexValue = TypedDict('ModelDexscreenerDexValue', {
    'dex_id': NotRequired[str],
    'rows': NotRequired[int],
}, total=False)

ModelDexscreenerChainValue = TypedDict('ModelDexscreenerChainValue', {
    'chain_id': NotRequired[str],
    'observed': NotRequired[bool],
    'rows': NotRequired[int],
    'sample_token_address': NotRequired[str],
}, total=False)

DexscreenerAdsResponse = ModelDexscreenerResponseDoc
DexscreenerAdsParams = TypedDict('DexscreenerAdsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DexscreenerChainsResponse = ModelDexscreenerChainsResponseDoc
DexscreenerChainsParams = TypedDict('DexscreenerChainsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DexscreenerCommunityTakeoversResponse = ModelDexscreenerResponseDoc
DexscreenerCommunityTakeoversParams = TypedDict('DexscreenerCommunityTakeoversParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DexscreenerMetasResponse = ModelDexscreenerResponseDoc
DexscreenerMetasParams = TypedDict('DexscreenerMetasParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

DexscreenerMetaResponse = ModelDexscreenerResponseDoc
DexscreenerMetaParams = TypedDict('DexscreenerMetaParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'slug': Required[str],
}, total=False)

DexscreenerTokensMultiChainResponse = ModelDexscreenerResponseDoc
DexscreenerTokensMultiChainParams = TypedDict('DexscreenerTokensMultiChainParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'token_addresses': Required[str],
}, total=False)

DexscreenerOrdersResponse = ModelDexscreenerResponseDoc
DexscreenerOrdersParams = TypedDict('DexscreenerOrdersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain_id': Required[str],
    'token_address': Required[str],
}, total=False)

DexscreenerPairResponse = ModelDexscreenerResponseDoc
DexscreenerPairParams = TypedDict('DexscreenerPairParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain_id': Required[str],
    'pair_id': Required[str],
}, total=False)

DexscreenerSearchResponse = ModelDexscreenerResponseDoc
DexscreenerSearchParams = TypedDict('DexscreenerSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'q': Required[str],
}, total=False)

DexscreenerTokenBoostsResponse = ModelDexscreenerResponseDoc
DexscreenerTokenBoostsParams = TypedDict('DexscreenerTokenBoostsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'top': NotRequired[bool],
}, total=False)

DexscreenerTokenPairsResponse = ModelDexscreenerResponseDoc
DexscreenerTokenPairsParams = TypedDict('DexscreenerTokenPairsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain_id': Required[str],
    'token_address': Required[str],
}, total=False)

DexscreenerTokenProfilesResponse = ModelDexscreenerResponseDoc
DexscreenerTokenProfilesParams = TypedDict('DexscreenerTokenProfilesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'recent_updates': NotRequired[bool],
}, total=False)

DexscreenerTokensResponse = ModelDexscreenerResponseDoc
DexscreenerTokensParams = TypedDict('DexscreenerTokensParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'chain_id': Required[str],
    'token_addresses': Required[str],
}, total=False)

class DexscreenerGroup:
    @overload
    def ads(self, **params: Unpack[DexscreenerAdsStreamParams]) -> BinaryIO: ...
    @overload
    def ads(self, **params: Unpack[DexscreenerAdsTextResponseParams]) -> str: ...
    @overload
    def ads(self, **params: Unpack[DexscreenerAdsDefaultParams]) -> DexscreenerAdsResponse: ...
    @overload
    def chains(self, **params: Unpack[DexscreenerChainsStreamParams]) -> BinaryIO: ...
    @overload
    def chains(self, **params: Unpack[DexscreenerChainsTextResponseParams]) -> str: ...
    @overload
    def chains(self, **params: Unpack[DexscreenerChainsDefaultParams]) -> DexscreenerChainsResponse: ...
    @overload
    def community_takeovers(self, **params: Unpack[DexscreenerCommunityTakeoversStreamParams]) -> BinaryIO: ...
    @overload
    def community_takeovers(self, **params: Unpack[DexscreenerCommunityTakeoversTextResponseParams]) -> str: ...
    @overload
    def community_takeovers(self, **params: Unpack[DexscreenerCommunityTakeoversDefaultParams]) -> DexscreenerCommunityTakeoversResponse: ...
    @overload
    def metas(self, **params: Unpack[DexscreenerMetasStreamParams]) -> BinaryIO: ...
    @overload
    def metas(self, **params: Unpack[DexscreenerMetasTextResponseParams]) -> str: ...
    @overload
    def metas(self, **params: Unpack[DexscreenerMetasDefaultParams]) -> DexscreenerMetasResponse: ...
    @overload
    def meta(self, **params: Unpack[DexscreenerMetaStreamParams]) -> BinaryIO: ...
    @overload
    def meta(self, **params: Unpack[DexscreenerMetaTextResponseParams]) -> str: ...
    @overload
    def meta(self, **params: Unpack[DexscreenerMetaDefaultParams]) -> DexscreenerMetaResponse: ...
    @overload
    def tokens_multi_chain(self, **params: Unpack[DexscreenerTokensMultiChainStreamParams]) -> BinaryIO: ...
    @overload
    def tokens_multi_chain(self, **params: Unpack[DexscreenerTokensMultiChainTextResponseParams]) -> str: ...
    @overload
    def tokens_multi_chain(self, **params: Unpack[DexscreenerTokensMultiChainDefaultParams]) -> DexscreenerTokensMultiChainResponse: ...
    @overload
    def orders(self, **params: Unpack[DexscreenerOrdersStreamParams]) -> BinaryIO: ...
    @overload
    def orders(self, **params: Unpack[DexscreenerOrdersTextResponseParams]) -> str: ...
    @overload
    def orders(self, **params: Unpack[DexscreenerOrdersDefaultParams]) -> DexscreenerOrdersResponse: ...
    @overload
    def pair(self, **params: Unpack[DexscreenerPairStreamParams]) -> BinaryIO: ...
    @overload
    def pair(self, **params: Unpack[DexscreenerPairTextResponseParams]) -> str: ...
    @overload
    def pair(self, **params: Unpack[DexscreenerPairDefaultParams]) -> DexscreenerPairResponse: ...
    @overload
    def search(self, **params: Unpack[DexscreenerSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[DexscreenerSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[DexscreenerSearchDefaultParams]) -> DexscreenerSearchResponse: ...
    @overload
    def token_boosts(self, **params: Unpack[DexscreenerTokenBoostsStreamParams]) -> BinaryIO: ...
    @overload
    def token_boosts(self, **params: Unpack[DexscreenerTokenBoostsTextResponseParams]) -> str: ...
    @overload
    def token_boosts(self, **params: Unpack[DexscreenerTokenBoostsDefaultParams]) -> DexscreenerTokenBoostsResponse: ...
    @overload
    def token_pairs(self, **params: Unpack[DexscreenerTokenPairsStreamParams]) -> BinaryIO: ...
    @overload
    def token_pairs(self, **params: Unpack[DexscreenerTokenPairsTextResponseParams]) -> str: ...
    @overload
    def token_pairs(self, **params: Unpack[DexscreenerTokenPairsDefaultParams]) -> DexscreenerTokenPairsResponse: ...
    @overload
    def token_profiles(self, **params: Unpack[DexscreenerTokenProfilesStreamParams]) -> BinaryIO: ...
    @overload
    def token_profiles(self, **params: Unpack[DexscreenerTokenProfilesTextResponseParams]) -> str: ...
    @overload
    def token_profiles(self, **params: Unpack[DexscreenerTokenProfilesDefaultParams]) -> DexscreenerTokenProfilesResponse: ...
    @overload
    def tokens(self, **params: Unpack[DexscreenerTokensStreamParams]) -> BinaryIO: ...
    @overload
    def tokens(self, **params: Unpack[DexscreenerTokensTextResponseParams]) -> str: ...
    @overload
    def tokens(self, **params: Unpack[DexscreenerTokensDefaultParams]) -> DexscreenerTokensResponse: ...

OperationId = Literal[
    'dexscreener-ads',
    'dexscreener-chains',
    'dexscreener-community-takeovers',
    'dexscreener-metas',
    'dexscreener-meta',
    'dexscreener-tokens-multi-chain',
    'dexscreener-orders',
    'dexscreener-pair',
    'dexscreener-search',
    'dexscreener-token-boosts',
    'dexscreener-token-pairs',
    'dexscreener-token-profiles',
    'dexscreener-tokens',
]

class CrawloraClient:
    dexscreener: DexscreenerGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-ads'],
        params: DexscreenerAdsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerAdsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-chains'],
        params: DexscreenerChainsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerChainsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-community-takeovers'],
        params: DexscreenerCommunityTakeoversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerCommunityTakeoversResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-metas'],
        params: DexscreenerMetasParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerMetasResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-meta'],
        params: DexscreenerMetaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerMetaResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-tokens-multi-chain'],
        params: DexscreenerTokensMultiChainParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerTokensMultiChainResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-orders'],
        params: DexscreenerOrdersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerOrdersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-pair'],
        params: DexscreenerPairParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerPairResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-search'],
        params: DexscreenerSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-token-boosts'],
        params: DexscreenerTokenBoostsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerTokenBoostsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-token-pairs'],
        params: DexscreenerTokenPairsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerTokenPairsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-token-profiles'],
        params: DexscreenerTokenProfilesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerTokenProfilesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['dexscreener-tokens'],
        params: DexscreenerTokensParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerTokensResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-ads'],
        params: DexscreenerAdsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerAdsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-chains'],
        params: DexscreenerChainsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerChainsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-community-takeovers'],
        params: DexscreenerCommunityTakeoversParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerCommunityTakeoversResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-metas'],
        params: DexscreenerMetasParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerMetasResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-meta'],
        params: DexscreenerMetaParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerMetaResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-tokens-multi-chain'],
        params: DexscreenerTokensMultiChainParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerTokensMultiChainResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-orders'],
        params: DexscreenerOrdersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerOrdersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-pair'],
        params: DexscreenerPairParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerPairResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-search'],
        params: DexscreenerSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-token-boosts'],
        params: DexscreenerTokenBoostsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerTokenBoostsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-token-pairs'],
        params: DexscreenerTokenPairsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerTokenPairsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-token-profiles'],
        params: DexscreenerTokenProfilesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerTokenProfilesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['dexscreener-tokens'],
        params: DexscreenerTokensParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> DexscreenerTokensResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class DexScreenerClient(CrawloraClient):
    def __enter__(self) -> DexScreenerClient: ...
    @overload
    def ads(self, **params: Unpack[DexscreenerAdsStreamParams]) -> BinaryIO: ...
    @overload
    def ads(self, **params: Unpack[DexscreenerAdsTextResponseParams]) -> str: ...
    @overload
    def ads(self, **params: Unpack[DexscreenerAdsDefaultParams]) -> DexscreenerAdsResponse: ...
    @overload
    def chains(self, **params: Unpack[DexscreenerChainsStreamParams]) -> BinaryIO: ...
    @overload
    def chains(self, **params: Unpack[DexscreenerChainsTextResponseParams]) -> str: ...
    @overload
    def chains(self, **params: Unpack[DexscreenerChainsDefaultParams]) -> DexscreenerChainsResponse: ...
    @overload
    def community_takeovers(self, **params: Unpack[DexscreenerCommunityTakeoversStreamParams]) -> BinaryIO: ...
    @overload
    def community_takeovers(self, **params: Unpack[DexscreenerCommunityTakeoversTextResponseParams]) -> str: ...
    @overload
    def community_takeovers(self, **params: Unpack[DexscreenerCommunityTakeoversDefaultParams]) -> DexscreenerCommunityTakeoversResponse: ...
    @overload
    def metas(self, **params: Unpack[DexscreenerMetasStreamParams]) -> BinaryIO: ...
    @overload
    def metas(self, **params: Unpack[DexscreenerMetasTextResponseParams]) -> str: ...
    @overload
    def metas(self, **params: Unpack[DexscreenerMetasDefaultParams]) -> DexscreenerMetasResponse: ...
    @overload
    def meta(self, **params: Unpack[DexscreenerMetaStreamParams]) -> BinaryIO: ...
    @overload
    def meta(self, **params: Unpack[DexscreenerMetaTextResponseParams]) -> str: ...
    @overload
    def meta(self, **params: Unpack[DexscreenerMetaDefaultParams]) -> DexscreenerMetaResponse: ...
    @overload
    def tokens_multi_chain(self, **params: Unpack[DexscreenerTokensMultiChainStreamParams]) -> BinaryIO: ...
    @overload
    def tokens_multi_chain(self, **params: Unpack[DexscreenerTokensMultiChainTextResponseParams]) -> str: ...
    @overload
    def tokens_multi_chain(self, **params: Unpack[DexscreenerTokensMultiChainDefaultParams]) -> DexscreenerTokensMultiChainResponse: ...
    @overload
    def orders(self, **params: Unpack[DexscreenerOrdersStreamParams]) -> BinaryIO: ...
    @overload
    def orders(self, **params: Unpack[DexscreenerOrdersTextResponseParams]) -> str: ...
    @overload
    def orders(self, **params: Unpack[DexscreenerOrdersDefaultParams]) -> DexscreenerOrdersResponse: ...
    @overload
    def pair(self, **params: Unpack[DexscreenerPairStreamParams]) -> BinaryIO: ...
    @overload
    def pair(self, **params: Unpack[DexscreenerPairTextResponseParams]) -> str: ...
    @overload
    def pair(self, **params: Unpack[DexscreenerPairDefaultParams]) -> DexscreenerPairResponse: ...
    @overload
    def search(self, **params: Unpack[DexscreenerSearchStreamParams]) -> BinaryIO: ...
    @overload
    def search(self, **params: Unpack[DexscreenerSearchTextResponseParams]) -> str: ...
    @overload
    def search(self, **params: Unpack[DexscreenerSearchDefaultParams]) -> DexscreenerSearchResponse: ...
    @overload
    def token_boosts(self, **params: Unpack[DexscreenerTokenBoostsStreamParams]) -> BinaryIO: ...
    @overload
    def token_boosts(self, **params: Unpack[DexscreenerTokenBoostsTextResponseParams]) -> str: ...
    @overload
    def token_boosts(self, **params: Unpack[DexscreenerTokenBoostsDefaultParams]) -> DexscreenerTokenBoostsResponse: ...
    @overload
    def token_pairs(self, **params: Unpack[DexscreenerTokenPairsStreamParams]) -> BinaryIO: ...
    @overload
    def token_pairs(self, **params: Unpack[DexscreenerTokenPairsTextResponseParams]) -> str: ...
    @overload
    def token_pairs(self, **params: Unpack[DexscreenerTokenPairsDefaultParams]) -> DexscreenerTokenPairsResponse: ...
    @overload
    def token_profiles(self, **params: Unpack[DexscreenerTokenProfilesStreamParams]) -> BinaryIO: ...
    @overload
    def token_profiles(self, **params: Unpack[DexscreenerTokenProfilesTextResponseParams]) -> str: ...
    @overload
    def token_profiles(self, **params: Unpack[DexscreenerTokenProfilesDefaultParams]) -> DexscreenerTokenProfilesResponse: ...
    @overload
    def tokens(self, **params: Unpack[DexscreenerTokensStreamParams]) -> BinaryIO: ...
    @overload
    def tokens(self, **params: Unpack[DexscreenerTokensTextResponseParams]) -> str: ...
    @overload
    def tokens(self, **params: Unpack[DexscreenerTokensDefaultParams]) -> DexscreenerTokensResponse: ...

class AsyncDexScreenerClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncDexScreenerClient: ...
    dexscreener: _AsyncDexscreenerGroup
    @overload
    async def ads(self, **params: Unpack[DexscreenerAdsStreamParams]) -> BinaryIO: ...
    @overload
    async def ads(self, **params: Unpack[DexscreenerAdsTextResponseParams]) -> str: ...
    @overload
    async def ads(self, **params: Unpack[DexscreenerAdsDefaultParams]) -> DexscreenerAdsResponse: ...
    @overload
    async def chains(self, **params: Unpack[DexscreenerChainsStreamParams]) -> BinaryIO: ...
    @overload
    async def chains(self, **params: Unpack[DexscreenerChainsTextResponseParams]) -> str: ...
    @overload
    async def chains(self, **params: Unpack[DexscreenerChainsDefaultParams]) -> DexscreenerChainsResponse: ...
    @overload
    async def community_takeovers(self, **params: Unpack[DexscreenerCommunityTakeoversStreamParams]) -> BinaryIO: ...
    @overload
    async def community_takeovers(self, **params: Unpack[DexscreenerCommunityTakeoversTextResponseParams]) -> str: ...
    @overload
    async def community_takeovers(self, **params: Unpack[DexscreenerCommunityTakeoversDefaultParams]) -> DexscreenerCommunityTakeoversResponse: ...
    @overload
    async def metas(self, **params: Unpack[DexscreenerMetasStreamParams]) -> BinaryIO: ...
    @overload
    async def metas(self, **params: Unpack[DexscreenerMetasTextResponseParams]) -> str: ...
    @overload
    async def metas(self, **params: Unpack[DexscreenerMetasDefaultParams]) -> DexscreenerMetasResponse: ...
    @overload
    async def meta(self, **params: Unpack[DexscreenerMetaStreamParams]) -> BinaryIO: ...
    @overload
    async def meta(self, **params: Unpack[DexscreenerMetaTextResponseParams]) -> str: ...
    @overload
    async def meta(self, **params: Unpack[DexscreenerMetaDefaultParams]) -> DexscreenerMetaResponse: ...
    @overload
    async def tokens_multi_chain(self, **params: Unpack[DexscreenerTokensMultiChainStreamParams]) -> BinaryIO: ...
    @overload
    async def tokens_multi_chain(self, **params: Unpack[DexscreenerTokensMultiChainTextResponseParams]) -> str: ...
    @overload
    async def tokens_multi_chain(self, **params: Unpack[DexscreenerTokensMultiChainDefaultParams]) -> DexscreenerTokensMultiChainResponse: ...
    @overload
    async def orders(self, **params: Unpack[DexscreenerOrdersStreamParams]) -> BinaryIO: ...
    @overload
    async def orders(self, **params: Unpack[DexscreenerOrdersTextResponseParams]) -> str: ...
    @overload
    async def orders(self, **params: Unpack[DexscreenerOrdersDefaultParams]) -> DexscreenerOrdersResponse: ...
    @overload
    async def pair(self, **params: Unpack[DexscreenerPairStreamParams]) -> BinaryIO: ...
    @overload
    async def pair(self, **params: Unpack[DexscreenerPairTextResponseParams]) -> str: ...
    @overload
    async def pair(self, **params: Unpack[DexscreenerPairDefaultParams]) -> DexscreenerPairResponse: ...
    @overload
    async def search(self, **params: Unpack[DexscreenerSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[DexscreenerSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[DexscreenerSearchDefaultParams]) -> DexscreenerSearchResponse: ...
    @overload
    async def token_boosts(self, **params: Unpack[DexscreenerTokenBoostsStreamParams]) -> BinaryIO: ...
    @overload
    async def token_boosts(self, **params: Unpack[DexscreenerTokenBoostsTextResponseParams]) -> str: ...
    @overload
    async def token_boosts(self, **params: Unpack[DexscreenerTokenBoostsDefaultParams]) -> DexscreenerTokenBoostsResponse: ...
    @overload
    async def token_pairs(self, **params: Unpack[DexscreenerTokenPairsStreamParams]) -> BinaryIO: ...
    @overload
    async def token_pairs(self, **params: Unpack[DexscreenerTokenPairsTextResponseParams]) -> str: ...
    @overload
    async def token_pairs(self, **params: Unpack[DexscreenerTokenPairsDefaultParams]) -> DexscreenerTokenPairsResponse: ...
    @overload
    async def token_profiles(self, **params: Unpack[DexscreenerTokenProfilesStreamParams]) -> BinaryIO: ...
    @overload
    async def token_profiles(self, **params: Unpack[DexscreenerTokenProfilesTextResponseParams]) -> str: ...
    @overload
    async def token_profiles(self, **params: Unpack[DexscreenerTokenProfilesDefaultParams]) -> DexscreenerTokenProfilesResponse: ...
    @overload
    async def tokens(self, **params: Unpack[DexscreenerTokensStreamParams]) -> BinaryIO: ...
    @overload
    async def tokens(self, **params: Unpack[DexscreenerTokensTextResponseParams]) -> str: ...
    @overload
    async def tokens(self, **params: Unpack[DexscreenerTokensDefaultParams]) -> DexscreenerTokensResponse: ...

class _AsyncDexscreenerGroup:
    @overload
    async def ads(self, **params: Unpack[DexscreenerAdsStreamParams]) -> BinaryIO: ...
    @overload
    async def ads(self, **params: Unpack[DexscreenerAdsTextResponseParams]) -> str: ...
    @overload
    async def ads(self, **params: Unpack[DexscreenerAdsDefaultParams]) -> DexscreenerAdsResponse: ...
    @overload
    async def chains(self, **params: Unpack[DexscreenerChainsStreamParams]) -> BinaryIO: ...
    @overload
    async def chains(self, **params: Unpack[DexscreenerChainsTextResponseParams]) -> str: ...
    @overload
    async def chains(self, **params: Unpack[DexscreenerChainsDefaultParams]) -> DexscreenerChainsResponse: ...
    @overload
    async def community_takeovers(self, **params: Unpack[DexscreenerCommunityTakeoversStreamParams]) -> BinaryIO: ...
    @overload
    async def community_takeovers(self, **params: Unpack[DexscreenerCommunityTakeoversTextResponseParams]) -> str: ...
    @overload
    async def community_takeovers(self, **params: Unpack[DexscreenerCommunityTakeoversDefaultParams]) -> DexscreenerCommunityTakeoversResponse: ...
    @overload
    async def metas(self, **params: Unpack[DexscreenerMetasStreamParams]) -> BinaryIO: ...
    @overload
    async def metas(self, **params: Unpack[DexscreenerMetasTextResponseParams]) -> str: ...
    @overload
    async def metas(self, **params: Unpack[DexscreenerMetasDefaultParams]) -> DexscreenerMetasResponse: ...
    @overload
    async def meta(self, **params: Unpack[DexscreenerMetaStreamParams]) -> BinaryIO: ...
    @overload
    async def meta(self, **params: Unpack[DexscreenerMetaTextResponseParams]) -> str: ...
    @overload
    async def meta(self, **params: Unpack[DexscreenerMetaDefaultParams]) -> DexscreenerMetaResponse: ...
    @overload
    async def tokens_multi_chain(self, **params: Unpack[DexscreenerTokensMultiChainStreamParams]) -> BinaryIO: ...
    @overload
    async def tokens_multi_chain(self, **params: Unpack[DexscreenerTokensMultiChainTextResponseParams]) -> str: ...
    @overload
    async def tokens_multi_chain(self, **params: Unpack[DexscreenerTokensMultiChainDefaultParams]) -> DexscreenerTokensMultiChainResponse: ...
    @overload
    async def orders(self, **params: Unpack[DexscreenerOrdersStreamParams]) -> BinaryIO: ...
    @overload
    async def orders(self, **params: Unpack[DexscreenerOrdersTextResponseParams]) -> str: ...
    @overload
    async def orders(self, **params: Unpack[DexscreenerOrdersDefaultParams]) -> DexscreenerOrdersResponse: ...
    @overload
    async def pair(self, **params: Unpack[DexscreenerPairStreamParams]) -> BinaryIO: ...
    @overload
    async def pair(self, **params: Unpack[DexscreenerPairTextResponseParams]) -> str: ...
    @overload
    async def pair(self, **params: Unpack[DexscreenerPairDefaultParams]) -> DexscreenerPairResponse: ...
    @overload
    async def search(self, **params: Unpack[DexscreenerSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def search(self, **params: Unpack[DexscreenerSearchTextResponseParams]) -> str: ...
    @overload
    async def search(self, **params: Unpack[DexscreenerSearchDefaultParams]) -> DexscreenerSearchResponse: ...
    @overload
    async def token_boosts(self, **params: Unpack[DexscreenerTokenBoostsStreamParams]) -> BinaryIO: ...
    @overload
    async def token_boosts(self, **params: Unpack[DexscreenerTokenBoostsTextResponseParams]) -> str: ...
    @overload
    async def token_boosts(self, **params: Unpack[DexscreenerTokenBoostsDefaultParams]) -> DexscreenerTokenBoostsResponse: ...
    @overload
    async def token_pairs(self, **params: Unpack[DexscreenerTokenPairsStreamParams]) -> BinaryIO: ...
    @overload
    async def token_pairs(self, **params: Unpack[DexscreenerTokenPairsTextResponseParams]) -> str: ...
    @overload
    async def token_pairs(self, **params: Unpack[DexscreenerTokenPairsDefaultParams]) -> DexscreenerTokenPairsResponse: ...
    @overload
    async def token_profiles(self, **params: Unpack[DexscreenerTokenProfilesStreamParams]) -> BinaryIO: ...
    @overload
    async def token_profiles(self, **params: Unpack[DexscreenerTokenProfilesTextResponseParams]) -> str: ...
    @overload
    async def token_profiles(self, **params: Unpack[DexscreenerTokenProfilesDefaultParams]) -> DexscreenerTokenProfilesResponse: ...
    @overload
    async def tokens(self, **params: Unpack[DexscreenerTokensStreamParams]) -> BinaryIO: ...
    @overload
    async def tokens(self, **params: Unpack[DexscreenerTokensTextResponseParams]) -> str: ...
    @overload
    async def tokens(self, **params: Unpack[DexscreenerTokensDefaultParams]) -> DexscreenerTokensResponse: ...

DexscreenerAdsDefaultParams = TypedDict('DexscreenerAdsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DexscreenerAdsTextResponseParams = TypedDict('DexscreenerAdsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DexscreenerAdsStreamParams = TypedDict('DexscreenerAdsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DexscreenerChainsDefaultParams = TypedDict('DexscreenerChainsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DexscreenerChainsTextResponseParams = TypedDict('DexscreenerChainsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DexscreenerChainsStreamParams = TypedDict('DexscreenerChainsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DexscreenerCommunityTakeoversDefaultParams = TypedDict('DexscreenerCommunityTakeoversDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DexscreenerCommunityTakeoversTextResponseParams = TypedDict('DexscreenerCommunityTakeoversTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DexscreenerCommunityTakeoversStreamParams = TypedDict('DexscreenerCommunityTakeoversStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DexscreenerMetasDefaultParams = TypedDict('DexscreenerMetasDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

DexscreenerMetasTextResponseParams = TypedDict('DexscreenerMetasTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

DexscreenerMetasStreamParams = TypedDict('DexscreenerMetasStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

DexscreenerMetaDefaultParams = TypedDict('DexscreenerMetaDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'slug': Required[str],
}, total=False)

DexscreenerMetaTextResponseParams = TypedDict('DexscreenerMetaTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'slug': Required[str],
}, total=False)

DexscreenerMetaStreamParams = TypedDict('DexscreenerMetaStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'slug': Required[str],
}, total=False)

DexscreenerTokensMultiChainDefaultParams = TypedDict('DexscreenerTokensMultiChainDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'token_addresses': Required[str],
}, total=False)

DexscreenerTokensMultiChainTextResponseParams = TypedDict('DexscreenerTokensMultiChainTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'token_addresses': Required[str],
}, total=False)

DexscreenerTokensMultiChainStreamParams = TypedDict('DexscreenerTokensMultiChainStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'token_addresses': Required[str],
}, total=False)

DexscreenerOrdersDefaultParams = TypedDict('DexscreenerOrdersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain_id': Required[str],
    'token_address': Required[str],
}, total=False)

DexscreenerOrdersTextResponseParams = TypedDict('DexscreenerOrdersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain_id': Required[str],
    'token_address': Required[str],
}, total=False)

DexscreenerOrdersStreamParams = TypedDict('DexscreenerOrdersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain_id': Required[str],
    'token_address': Required[str],
}, total=False)

DexscreenerPairDefaultParams = TypedDict('DexscreenerPairDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain_id': Required[str],
    'pair_id': Required[str],
}, total=False)

DexscreenerPairTextResponseParams = TypedDict('DexscreenerPairTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain_id': Required[str],
    'pair_id': Required[str],
}, total=False)

DexscreenerPairStreamParams = TypedDict('DexscreenerPairStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain_id': Required[str],
    'pair_id': Required[str],
}, total=False)

DexscreenerSearchDefaultParams = TypedDict('DexscreenerSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'q': Required[str],
}, total=False)

DexscreenerSearchTextResponseParams = TypedDict('DexscreenerSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'q': Required[str],
}, total=False)

DexscreenerSearchStreamParams = TypedDict('DexscreenerSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'q': Required[str],
}, total=False)

DexscreenerTokenBoostsDefaultParams = TypedDict('DexscreenerTokenBoostsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'top': NotRequired[bool],
}, total=False)

DexscreenerTokenBoostsTextResponseParams = TypedDict('DexscreenerTokenBoostsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'top': NotRequired[bool],
}, total=False)

DexscreenerTokenBoostsStreamParams = TypedDict('DexscreenerTokenBoostsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'top': NotRequired[bool],
}, total=False)

DexscreenerTokenPairsDefaultParams = TypedDict('DexscreenerTokenPairsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain_id': Required[str],
    'token_address': Required[str],
}, total=False)

DexscreenerTokenPairsTextResponseParams = TypedDict('DexscreenerTokenPairsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain_id': Required[str],
    'token_address': Required[str],
}, total=False)

DexscreenerTokenPairsStreamParams = TypedDict('DexscreenerTokenPairsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain_id': Required[str],
    'token_address': Required[str],
}, total=False)

DexscreenerTokenProfilesDefaultParams = TypedDict('DexscreenerTokenProfilesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'recent_updates': NotRequired[bool],
}, total=False)

DexscreenerTokenProfilesTextResponseParams = TypedDict('DexscreenerTokenProfilesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'recent_updates': NotRequired[bool],
}, total=False)

DexscreenerTokenProfilesStreamParams = TypedDict('DexscreenerTokenProfilesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'recent_updates': NotRequired[bool],
}, total=False)

DexscreenerTokensDefaultParams = TypedDict('DexscreenerTokensDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'chain_id': Required[str],
    'token_addresses': Required[str],
}, total=False)

DexscreenerTokensTextResponseParams = TypedDict('DexscreenerTokensTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'chain_id': Required[str],
    'token_addresses': Required[str],
}, total=False)

DexscreenerTokensStreamParams = TypedDict('DexscreenerTokensStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'chain_id': Required[str],
    'token_addresses': Required[str],
}, total=False)
