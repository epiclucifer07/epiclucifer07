from pathlib import Path


CARD_DIR = Path("assets/profile-cards")
PALETTE = {
    "#0d1117": "#F5EBDD",  # warm cream canvas
    "#151b23": "#FFF9F0",  # card surfaces
    "#161b22": "#F1E4D2",
    "#1f2328": "#644A35",  # subtle shadows
    "#3d444d": "#D2BFA6",  # borders
    "#262c34": "#E8D9C4",
    "#f0f6fc": "#3E2C20",  # primary text
    "#9198a1": "#80664E",  # secondary text
    "#4493f8": "#765238",  # brown accent
    "#0f8ef1": "#A77B52",
    "#22385f": "#E9DCC9",
    "#024386": "#D4B995",
    "#205a9f": "#BE9A70",
    "#0876ca": "#A57C55",
    "#579ee4": "#886242",
    "#70b7ff": "#68482F",
    "#15191f": "#FFF9F0",
    "#23272e": "#EDE0CF",
    "#1c2026": "#E5D4BE",
    "#182d54": "#E1CFB5",
    "#0a1e43": "#D2B692",
    "#0b82dd": "#BB936B",
    "#0170c2": "#A47A52",
    "#64aaf1": "#8B6545",
    "#5197dd": "#76553A",
    "#124e92": "#5E422F",
    "#003d7d": "#4A3324",
}


def main() -> None:
    cards = sorted(CARD_DIR.glob("*.dark.svg"))
    if not cards:
        raise SystemExit(f"No generated SVG cards found in {CARD_DIR}")

    for path in cards:
        svg = path.read_text(encoding="utf-8")
        if "#0d1117" not in svg or "#4493f8" not in svg:
            raise SystemExit(f"Unexpected card palette in {path}; expected the pinned blue theme.")

        original = svg
        for source, target in PALETTE.items():
            svg = svg.replace(source, target)

        if svg == original:
            raise SystemExit(f"No palette colors were changed in {path}")
        path.write_text(svg, encoding="utf-8")
        print(f"Applied cream and brown colors to {path}")


if __name__ == "__main__":
    main()
