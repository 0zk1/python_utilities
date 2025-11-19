def sanitize_input(text: str) -> str:
    """
    Enkel inputsanering.
    Tar bort vissa potentiellt farliga tecken och normaliserar texten.
    
    Parametrar:
        text (str): Textsträngen som ska saneras.
        
    Returnerar:
        str: Sanerad och normaliserad text.
    """
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    cleaned = text.strip()
    cleaned = cleaned.replace(";", "")
    cleaned = cleaned.replace("--", "")
    cleaned = cleaned.replace("'", "")

    return cleaned.lower()