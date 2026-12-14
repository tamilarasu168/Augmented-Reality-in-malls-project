"""ARMall size recommender: suggests a clothing size and fit score from body measurements."""

# Example size chart in centimetres: size -> (chest, waist). Replace with the store's own chart.
SIZE_CHART = {"S": (92, 78), "M": (100, 86), "L": (108, 94), "XL": (116, 102)}


def fit_score(chest, waist, size):
    """Return a score from 0 to 100; 100 means both measurements match the size exactly."""
    size_chest, size_waist = SIZE_CHART[size]
    difference = abs(chest - size_chest) + abs(waist - size_waist)
    return max(0, round(100 - 2.5 * difference))


def recommend(chest, waist):
    """Return (size, score) for the best-fitting size."""
    if not (60 <= chest <= 160 and 50 <= waist <= 150):
        raise ValueError("Chest must be 60-160 cm and waist 50-150 cm.")
    scores = {size: fit_score(chest, waist, size) for size in SIZE_CHART}
    best = min(SIZE_CHART, key=lambda s: abs(chest - SIZE_CHART[s][0]) + abs(waist - SIZE_CHART[s][1]))
    return best, scores[best]


def main():
    try:
        chest = float(input("Chest (cm): "))
        waist = float(input("Waist (cm): "))
        size, score = recommend(chest, waist)
    except ValueError as error:
        print(f"Invalid input: {error}")
        return
    if score < 60:
        print(f"No close match. Nearest size is {size} (fit score {score}/100).")
    else:
        print(f"Recommended size: {size} (fit score {score}/100)")


if __name__ == "__main__":
    main()
