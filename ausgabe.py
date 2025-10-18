woerter = {
    "Germany": "Deutschland",
    "Spain": "Spanien",
    "France": "Frankreich",
    "Italy": "Italien",
    "Portugal": "Portugal"
}

with open("laender.txt", "w", encoding="utf-8") as datei:
    for englisch in woerter:
        deutsch = woerter[englisch]
        datei.write(f"{englisch} = {deutsch}\n")
