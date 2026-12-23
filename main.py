"""Write the Santal 33 inspired kitchen-perfumery formula to /output/entry.txt."""

import os

ENTRY = """Santal 33-Inspired Kitchen Perfume (personal use only)
Concentrate 10.00 g; weigh on a 0.01 g scale into amber glass.
Top: cardamom essential oil 0.35 g; violet leaf absolute, 10% in DPG, 0.30 g.
Heart: orris butter 0.25 g; cypriol (nagarmotha) oil 0.45 g; Atlas cedarwood oil 1.15 g.
Base: sandalwood oil 3.80 g; Iso E Super 1.60 g; ambroxan 0.95 g; labdanum absolute 0.35 g; rectified birch tar, 10% in DPG, 0.10 g; vanillin 0.20 g; benzyl benzoate 0.50 g.
Method: blend base, heart, then top (set the ambroxan/vanillin crystals aside), stir, cap, rest 48 hours. Dissolve the crystals in 40.00 g perfumer's alcohol (96% ethanol/SDA 40B), add the oils: 50.00 g at 20%, eau de parfum strength. Macerate sealed, dark and cool 3-4 weeks, shaking daily the first week; chill and paper-filter if cloudy, then bottle.
Safety: patch-test one spray inside the elbow, wait 24 hours, stop if irritated. Check suppliers' IFRA limits/SDS; avoid eyes/broken skin; keep from children and flames (flammable)."""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    print(f"wrote {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
