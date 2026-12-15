import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class DexScreenerClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-dexscreener-js/0.1.0" });
    this["ads"] = (...args) => this.request("dexscreener-ads", ...args);
    this["chains"] = (...args) => this.request("dexscreener-chains", ...args);
    this["communityTakeovers"] = (...args) => this.request("dexscreener-community-takeovers", ...args);
    this["metas"] = (...args) => this.request("dexscreener-metas", ...args);
    this["meta"] = (...args) => this.request("dexscreener-meta", ...args);
    this["tokensMultiChain"] = (...args) => this.request("dexscreener-tokens-multi-chain", ...args);
    this["orders"] = (...args) => this.request("dexscreener-orders", ...args);
    this["pair"] = (...args) => this.request("dexscreener-pair", ...args);
    this["search"] = (...args) => this.request("dexscreener-search", ...args);
    this["tokenBoosts"] = (...args) => this.request("dexscreener-token-boosts", ...args);
    this["tokenPairs"] = (...args) => this.request("dexscreener-token-pairs", ...args);
    this["tokenProfiles"] = (...args) => this.request("dexscreener-token-profiles", ...args);
    this["tokens"] = (...args) => this.request("dexscreener-tokens", ...args);
  }
}

export { DexScreenerClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default DexScreenerClient;
