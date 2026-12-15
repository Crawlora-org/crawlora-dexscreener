use crawlora_dexscreener::{Client, DexscreenerChainsParams, ModelDexscreenerChainsResponseDoc};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client.dexscreener.chains(Default::default()).await?;
    let data: ModelDexscreenerChainsResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
