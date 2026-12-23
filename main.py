#!/usr/bin/env python3
"""Beginner kitchen-table Santal-inspired recipe (not Le Labo's formula).

Eight scent ingredients a first-time maker can weigh on a 0.1 g kitchen
scale, plus perfumer's alcohol, for an explicit 100.0 g batch. The
ingredient tuples below are summed and asserted before the entry text is
written, so the printed subtotal, percentage and batch size cannot drift
apart.
"""
import os

# (ingredient, grams) -- one decimal place, kitchen-scale friendly.
SCENT = [
    ("sandalwood EO", 5.0),
    ("cedarwood EO", 2.5),
    ("cardamom EO", 0.8),
    ("iris fragrance oil", 2.0),
    ("violet fragrance oil", 1.5),
    ("ambroxan crystals", 1.0),
    ("leather fragrance oil", 1.2),
    ("cypriol EO (papyrus note)", 0.5),
]
ALCOHOL_G = 85.5


def build_entry():
    scent = round(sum(w for _, w in SCENT), 1)
    total = round(scent + ALCOHOL_G, 1)
    assert scent == 14.5, scent
    assert total == 100.0, total
    assert round(scent / total * 100, 1) == 14.5
    by_name = dict(SCENT)
    assert by_name["sandalwood EO"] == 5.0  # the lead note, by weight
    lines = [
        "Beginner Santal-inspired batch: 100.0g total, 14.5% scent, "
        "4-week cure (not Le Labo's formula)",
        "Kit: 0.1g kitchen scale, amber bottle, funnel.",
        f"Perfumer's alcohol {ALCOHOL_G:.1f}g; sandalwood EO 5.0g; "
        "cedarwood EO 2.5g; cardamom EO 0.8g; iris fragrance oil 2.0g; "
        "violet fragrance oil 1.5g; ambroxan crystals 1.0g; leather "
        "fragrance oil 1.2g; cypriol EO (papyrus note) 0.5g.",
        f"Scent subtotal {scent:.1f}g + alcohol {ALCOHOL_G:.1f}g "
        f"= {total:.1f}g.",
        "1) Alcohol into the bottle, add ambroxan, cap and shake until "
        "dissolved (warm-water bath if slow, never a flame).",
        "2) Add sandalwood, cedar, leather, cypriol; shake. Add iris "
        "and violet; shake. Cardamom last; shake 1 minute.",
        "3) Label/date it. Cure 4 weeks cool and dark, shaking 10 "
        "seconds daily in week 1, then weekly; rest 2 days after "
        "fitting the spray top.",
        "Patch test first: spray a coin-sized patch inside the elbow, "
        "wait 24-48h before wider use; stop if red/itchy. "
        "Flammable; keep from eyes, children and broken skin. Use "
        "cosmetic-grade oils within each supplier's maximum-use rate.",
    ]
    entry = "\n".join(lines)
    # Every weighed figure must appear in the printed recipe verbatim.
    for name, weight in SCENT:
        assert f"{name} {weight:.1f}g" in entry, name
    assert 1 <= len(entry) <= 1000, len(entry)
    return entry


def main():
    entry = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(entry)


if __name__ == "__main__":
    main()
