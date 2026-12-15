<?php

declare(strict_types=1);

namespace Crawlora\Dexscreener;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'dexscreener';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 13;
    public const OPERATION_IDS = ["dexscreener-ads", "dexscreener-chains", "dexscreener-community-takeovers", "dexscreener-meta", "dexscreener-metas", "dexscreener-orders", "dexscreener-pair", "dexscreener-search", "dexscreener-token-boosts", "dexscreener-token-pairs", "dexscreener-token-profiles", "dexscreener-tokens", "dexscreener-tokens-multi-chain"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"dexscreener-ads": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-ads", "method": "GET", "params": [], "path": "/dexscreener/ads", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-chains": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-chains", "method": "GET", "params": [], "path": "/dexscreener/chains", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-community-takeovers": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-community-takeovers", "method": "GET", "params": [], "path": "/dexscreener/community-takeovers", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-meta": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-meta", "method": "GET", "params": [{"description": "Meta slug from the metas route", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "cat"}], "path": "/dexscreener/metas/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-metas": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-metas", "method": "GET", "params": [], "path": "/dexscreener/metas", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-orders": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-orders", "method": "GET", "params": [{"description": "DEX Screener chain id", "in": "path", "name": "chain_id", "required": true, "type": "string", "x-example": "solana"}, {"description": "Token address on the selected chain", "in": "path", "name": "token_address", "required": true, "type": "string", "x-example": "So11111111111111111111111111111111111111112"}], "path": "/dexscreener/orders/{chain_id}/{token_address}", "pathParams": ["chain_id", "token_address"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-pair": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-pair", "method": "GET", "params": [{"description": "DEX Screener chain id", "in": "path", "name": "chain_id", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "One to 30 comma-separated pair identifiers on the selected chain", "in": "path", "name": "pair_id", "required": true, "type": "string", "x-example": "0x88e6A0c2dDD26FEEb64F039a2c41296FcB3f5640"}], "path": "/dexscreener/pairs/{chain_id}/{pair_id}", "pathParams": ["chain_id", "pair_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-search": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-search", "method": "GET", "params": [{"description": "Token name, symbol, address, or pair address; at least 2 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "SOL/USDC"}], "path": "/dexscreener/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "dexscreener-token-boosts": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-token-boosts", "method": "GET", "params": [{"description": "Return the top boosted tokens instead of the latest boosts", "in": "query", "name": "top", "type": "boolean", "x-example": false}], "path": "/dexscreener/token-boosts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "top", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "dexscreener-token-pairs": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-token-pairs", "method": "GET", "params": [{"description": "DEX Screener chain id", "in": "path", "name": "chain_id", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "Token address on the selected chain", "in": "path", "name": "token_address", "required": true, "type": "string", "x-example": "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2"}], "path": "/dexscreener/token-pairs/{chain_id}/{token_address}", "pathParams": ["chain_id", "token_address"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-token-profiles": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-token-profiles", "method": "GET", "params": [{"description": "Return profiles by most recent update instead of newest profiles", "in": "query", "name": "recent_updates", "type": "boolean", "x-example": false}], "path": "/dexscreener/token-profiles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "recent_updates", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "dexscreener-tokens": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-tokens", "method": "GET", "params": [{"description": "DEX Screener chain id", "in": "path", "name": "chain_id", "required": true, "type": "string", "x-example": "solana"}, {"description": "One to 30 comma-separated token addresses", "in": "path", "name": "token_addresses", "required": true, "type": "string", "x-example": "So11111111111111111111111111111111111111112"}], "path": "/dexscreener/tokens/{chain_id}/{token_addresses}", "pathParams": ["chain_id", "token_addresses"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-tokens-multi-chain": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-tokens-multi-chain", "method": "GET", "params": [{"description": "One to 30 comma-separated token addresses", "in": "path", "name": "token_addresses", "required": true, "type": "string", "x-example": "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2"}], "path": "/dexscreener/multi-chain/tokens/{token_addresses}", "pathParams": ["token_addresses"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-dexscreener-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function ads(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-ads", $params, $responseType);
    }
    public function chains(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-chains", $params, $responseType);
    }
    public function community_takeovers(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-community-takeovers", $params, $responseType);
    }
    public function metas(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-metas", $params, $responseType);
    }
    public function meta(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-meta", $params, $responseType);
    }
    public function tokens_multi_chain(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-tokens-multi-chain", $params, $responseType);
    }
    public function orders(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-orders", $params, $responseType);
    }
    public function pair(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-pair", $params, $responseType);
    }
    public function search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-search", $params, $responseType);
    }
    public function token_boosts(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-token-boosts", $params, $responseType);
    }
    public function token_pairs(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-token-pairs", $params, $responseType);
    }
    public function token_profiles(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-token-profiles", $params, $responseType);
    }
    public function tokens(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("dexscreener-tokens", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
