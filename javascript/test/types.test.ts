import { DexScreenerClient } from "../src/index.js";

const client = new DexScreenerClient({ apiKey: "test-key" });
void client.meta({"slug": "sample"});
void client.request("dexscreener-meta", {"slug": "sample"});
const streamResponse: Promise<Response> = client.request("dexscreener-meta", {"slug": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("dexscreener-meta", {"slug": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.meta({"slug": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("dexscreener-meta", {"slug": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("dexscreener-meta", {"slug": "sample"}, { responseType: "text" });
void rawText;


void client.ads();
void client.request("dexscreener-ads");
// @ts-expect-error The selected operation requires its documented params.
void client.meta();
