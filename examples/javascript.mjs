import { DexScreenerClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new DexScreenerClient({ apiKey });

  const chains = await client.chains({  });
  console.log("chains", chains);
  const search = await client.search({ q: "SOL/USDC" });
  console.log("search", search);
