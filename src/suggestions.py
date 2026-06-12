"""Sorting guidance for each recognized waste category."""
GUIDE = {
    "plastic": "Rinse and place in the plastic container; check the resin code.",
    "paper": "Keep dry and flatten before placing in the paper bin.",
    "glass": "Rinse and sort by colour; do not mix with ceramics.",
    "metal": "Empty and rinse cans; remove labels where possible.",
    "organic": "Remove packaging and use the compost bin.",
    "electronic": "Take to an e-waste collection point; never bin batteries.",
}


def suggest(category, confidence=1.0):
    advice = GUIDE.get(category, "Check local sorting rules.")
    if confidence < 0.6:
        advice += " Low confidence - verify the material manually."
    return advice
