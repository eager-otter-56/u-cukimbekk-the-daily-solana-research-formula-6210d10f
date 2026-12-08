import os
import stat

ENTRY = (
    "06:00 UTC, SOL gapped overnight: 1) Ingest Pyth (price), Birdeye (volume/liquidity), "
    "Helius webhooks (whale transfers), Jupiter (DEX depth). 2) Flag SOL >5% in 24h, "
    "volume >2x 7d avg, liquidity <$1M, or one wallet net-buying >$250k. 3) Verify on "
    "Dune (holders); keep only signals confirmed by 2+ sources. Operator then gets "
    "critical alerts to Telegram, 08:00 digest to Slack #research; dedup by "
    "token+signal hash, 6h cooldown, max 3/token/day. On 429/outage retry 3x backoff, "
    "fall back Pyth to Birdeye, Helius to SolanaFM, post gap in Slack - so no silent "
    "miss reaches the desk."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    assert 1 <= len(ENTRY) <= 600, f"gate: length {len(ENTRY)} out of 1..600"
    assert ENTRY.strip(), "gate: entry is only whitespace"
    ENTRY.encode("utf-8")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == ENTRY, "read-back mismatch"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    print(f"wrote {path} ({len(ENTRY)} chars, gate OK)")


if __name__ == "__main__":
    main()
