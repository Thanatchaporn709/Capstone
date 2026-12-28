def grade_quality(
    sharpness: float,
    decoded_text: str,
    bank_used: int | None
) -> str:

    # Error: All banks failed to decode
    if not decoded_text:
        return "Error"

    # Good: Sharp image and primary bank succeeded
    if sharpness >= 100 and bank_used == 1:
        return "Good"

    # Not Good: Decoded successfully, but quality is reduced
    return "Not Good"