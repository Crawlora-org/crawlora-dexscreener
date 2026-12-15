require "json"
require "net/http"
require "uri"

module Crawlora
  module Dexscreener
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"dexscreener-ads": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-ads", "method": "GET", "params": [], "path": "/dexscreener/ads", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-chains": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-chains", "method": "GET", "params": [], "path": "/dexscreener/chains", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-community-takeovers": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-community-takeovers", "method": "GET", "params": [], "path": "/dexscreener/community-takeovers", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-meta": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-meta", "method": "GET", "params": [{"description": "Meta slug from the metas route", "in": "path", "name": "slug", "required": true, "type": "string", "x-example": "cat"}], "path": "/dexscreener/metas/{slug}", "pathParams": ["slug"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-metas": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-metas", "method": "GET", "params": [], "path": "/dexscreener/metas", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-orders": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-orders", "method": "GET", "params": [{"description": "DEX Screener chain id", "in": "path", "name": "chain_id", "required": true, "type": "string", "x-example": "solana"}, {"description": "Token address on the selected chain", "in": "path", "name": "token_address", "required": true, "type": "string", "x-example": "So11111111111111111111111111111111111111112"}], "path": "/dexscreener/orders/{chain_id}/{token_address}", "pathParams": ["chain_id", "token_address"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-pair": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-pair", "method": "GET", "params": [{"description": "DEX Screener chain id", "in": "path", "name": "chain_id", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "One to 30 comma-separated pair identifiers on the selected chain", "in": "path", "name": "pair_id", "required": true, "type": "string", "x-example": "0x88e6A0c2dDD26FEEb64F039a2c41296FcB3f5640"}], "path": "/dexscreener/pairs/{chain_id}/{pair_id}", "pathParams": ["chain_id", "pair_id"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-search": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-search", "method": "GET", "params": [{"description": "Token name, symbol, address, or pair address; at least 2 characters", "in": "query", "name": "q", "required": true, "type": "string", "x-example": "SOL/USDC"}], "path": "/dexscreener/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "q", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "dexscreener-token-boosts": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-token-boosts", "method": "GET", "params": [{"description": "Return the top boosted tokens instead of the latest boosts", "in": "query", "name": "top", "type": "boolean", "x-example": false}], "path": "/dexscreener/token-boosts", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "top", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "dexscreener-token-pairs": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-token-pairs", "method": "GET", "params": [{"description": "DEX Screener chain id", "in": "path", "name": "chain_id", "required": true, "type": "string", "x-example": "ethereum"}, {"description": "Token address on the selected chain", "in": "path", "name": "token_address", "required": true, "type": "string", "x-example": "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2"}], "path": "/dexscreener/token-pairs/{chain_id}/{token_address}", "pathParams": ["chain_id", "token_address"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-token-profiles": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-token-profiles", "method": "GET", "params": [{"description": "Return profiles by most recent update instead of newest profiles", "in": "query", "name": "recent_updates", "type": "boolean", "x-example": false}], "path": "/dexscreener/token-profiles", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "recent_updates", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "dexscreener-tokens": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-tokens", "method": "GET", "params": [{"description": "DEX Screener chain id", "in": "path", "name": "chain_id", "required": true, "type": "string", "x-example": "solana"}, {"description": "One to 30 comma-separated token addresses", "in": "path", "name": "token_addresses", "required": true, "type": "string", "x-example": "So11111111111111111111111111111111111111112"}], "path": "/dexscreener/tokens/{chain_id}/{token_addresses}", "pathParams": ["chain_id", "token_addresses"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "dexscreener-tokens-multi-chain": {"bodyParam": null, "bodyRequired": false, "id": "dexscreener-tokens-multi-chain", "method": "GET", "params": [{"description": "One to 30 comma-separated token addresses", "in": "path", "name": "token_addresses", "required": true, "type": "string", "x-example": "0xC02aaA39b223FE8D0A0e5C4F27eAD9083C756Cc2"}], "path": "/dexscreener/multi-chain/tokens/{token_addresses}", "pathParams": ["token_addresses"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["dexscreener-ads", "dexscreener-chains", "dexscreener-community-takeovers", "dexscreener-meta", "dexscreener-metas", "dexscreener-orders", "dexscreener-pair", "dexscreener-search", "dexscreener-token-boosts", "dexscreener-token-pairs", "dexscreener-token-profiles", "dexscreener-tokens", "dexscreener-tokens-multi-chain"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-dexscreener-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('ads') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-ads', params, response_type: response_type)
      end
      define_method('chains') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-chains', params, response_type: response_type)
      end
      define_method('community_takeovers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-community-takeovers', params, response_type: response_type)
      end
      define_method('metas') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-metas', params, response_type: response_type)
      end
      define_method('meta') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-meta', params, response_type: response_type)
      end
      define_method('tokens_multi_chain') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-tokens-multi-chain', params, response_type: response_type)
      end
      define_method('orders') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-orders', params, response_type: response_type)
      end
      define_method('pair') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-pair', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-search', params, response_type: response_type)
      end
      define_method('token_boosts') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-token-boosts', params, response_type: response_type)
      end
      define_method('token_pairs') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-token-pairs', params, response_type: response_type)
      end
      define_method('token_profiles') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-token-profiles', params, response_type: response_type)
      end
      define_method('tokens') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('dexscreener-tokens', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
