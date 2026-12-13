"""Bitcoin Next Friday: One Number, One Reason.

The call, made Saturday 2026-12-12 with BTC near $47,800 after
nine straight weekly declines and a Fear & Greed print of 7:
next Friday (2026-12-18) Bitcoin prints $49,420.

Reasoning in one breath: positioning, not mood. Nine down weeks
have crowded shorts into extreme fear while open interest is
already rebuilding, so thin pre-holiday liquidity turns the
first push through Saturday's $48,288 high into a short squeeze
rather than a fade. ETF outflows are the known headwind, which
is why the number sits only about 3% above spot instead of
chasing a round $50,000.
"""

import os

ENTRY = (
    "Bitcoin on Friday Dec 18: $49,420. Nine down weeks crowded "
    "shorts into extreme fear, so thin holiday liquidity squeezes "
    "them through $48,288."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
