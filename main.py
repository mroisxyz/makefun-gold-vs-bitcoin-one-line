import os

ENTRY = (
    "Bitcoin: fixed issuance and compounding ETF demand beat gold unless real yields spike; "
    "that risk is real, so it's a bet, not a cult."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, "gate: 1 to 140 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
