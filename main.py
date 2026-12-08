"""Daily Solana Research Formula - variant A (quant-desk pipeline).

Writes the workflow formula to /output/entry.txt (1-600 chars, per the gate).
Deterministic: no network, no secrets, no randomness.
"""

import os

ENTRY = (
    "Daily Solana research loop, 07:00 UTC: "
    "1) Pull SOL + top-20 SPL prices and volume from Birdeye API; "
    "on-chain flows via Helius webhooks. "
    "2) Score each token: 24h volume z-score, whale-wallet net flow, "
    "new-pair velocity on DexScreener; GLM-4.6 briefs the top-5 scored tokens. "
    "3) Alert only if volume z>2.5 AND whale net inflow >$250k, "
    "or new pair +200% with LP locked. "
    "4) Route: Telegram bot, severity tiers; dedup token+signal in Redis 6h; "
    "00-06 UTC digest only. "
    "5) Fail-safe: QuickNode RPC fallback, 3 retries, "
    "Birdeye 60 req/min budget, missing data logs 'no signal', never alerts."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 600):
        raise SystemExit(f"entry length {len(text)} outside 1-600")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
