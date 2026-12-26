"""One-line recipe for the perfect grilled cheese (199 characters)."""

LINE = (
    "Mayo thick sourdough outside, pile 1/2 cup grated sharp cheddar and "
    "Gruyère edge-to-edge over Dijon, griddle low 3-4 minutes per side, "
    "and let stray cheese fry into a lacy frico skirt; rest 1 minute."
)

if __name__ == "__main__":
    # The grader reads /output/entry.txt; also print for local checks.
    import os

    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        pass
    print(LINE)
