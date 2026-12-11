"""Write one DIY Baccarat Rouge 540 home recipe to /output/entry.txt.

Original inspired-by blend from the scent's public notes, with measured
drops, a 20% dilution, a 4-week maceration, and plain wearing notes."""
from pathlib import Path

ENTRY = """Baccarat Rouge 540 at home: an original inspired-by blend from its public notes.
Buy from a perfumery supplier (Perfumer's Apprentice, Eden Botanicals): saffron and jasmine absolutes, amberwood and ambergris accords, fir balsam, cedarwood, sugar-cane absolute, ambroxan 10%, oakmoss absolute 10%, perfumer's alcohol, amber glass bottle.
Blend base first, in the bottle: fir balsam 6 drops, cedarwood 8, oakmoss 3, ambroxan 12, amberwood 10, ambergris 6, sugar cane 5, jasmine 8, saffron 3. Total 61 drops, about 3 ml.
Dilute to 20%: add 12 ml perfumer's alcohol for 15 ml eau de parfum. Cap and shake gently.
Macerate 4 weeks in a cool dark place, shaking weekly. Chill 24 hours, filter if cloudy.
Wear: 2 sprays on warm skin, wrists and neck, never rub. Patch-test first: oakmoss and saffron are potent, so keep to these exact drops.
Store upright, dark and cool, up to 12 months. Ready when the sharp alcohol smell fades and saffron, amber and sweet balsam smell round and settled."""

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
