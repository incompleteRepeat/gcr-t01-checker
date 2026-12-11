# terms.py: ICD 203 likelihood bands and GCR banned hedges

BANDS = {
    "almost no chance": (1, 5),
    "very unlikely": (5, 20),
    "unlikely": (20, 45),
    "roughly even chance": (45, 55),
    "likely": (55, 80),
    "very likely": (80, 95),
    "almost certain": (95, 99),
    "almost certainly": (95, 99),
}

CONFIDENCE = ("low", "moderate", "high")

HEDGES = {
    "probably": "likely (55-80%)",
    "probable": "likely (55-80%)",
    "may": "an ICD 203 term with (NN%)",
    "might": "an ICD 203 term with (NN%)",
    "could": "an ICD 203 term with (NN%)",
    "possibly": "an ICD 203 term with (NN%)",
    "perhaps": "an ICD 203 term with (NN%)",
    # add as they come
}


