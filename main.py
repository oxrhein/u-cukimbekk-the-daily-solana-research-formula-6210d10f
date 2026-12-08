"""The Daily Solana Research Formula — writes the formula to entry.txt."""

import os

FORMULA = (
    "DAILY SOL RESEARCH LOOP (07:00 UTC): 1) Prices: Birdeye API for SOL + top-20 SPL; "
    "Jupiter quote API checks slippage before any size. 2) On-chain: Helius webhook flags "
    "new pairs; Solscan verifies mint authority revoked and LP locked. 3) Sentiment: "
    "DexScreener trending + X search for catalyst. TRIGGERS: 1h move +/-8%, volume 3x "
    "7-day median, new-pair liquidity <$50k = flag. ALERTS: Telegram bot; dedup key "
    "mint+signal, 24h cooldown; critical routes to desk channel. FAIL-SAFE: retry 3x, "
    "30s backoff; data >15 min stale flagged; any fetch failure pages loudly, never silent."
)


def main() -> None:
    # Gate: bounty requires 1-600 chars; keep the formula in the 500-590 band.
    assert 1 <= len(FORMULA) <= 600, f"formula length {len(FORMULA)} out of range"
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    print(f"Wrote {len(FORMULA)} chars to {path}")


if __name__ == "__main__":
    main()
