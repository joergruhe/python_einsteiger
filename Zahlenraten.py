Geheimniss = 44
Versuch = -1
Zaehler = 0
while Versuch != Geheimniss:
    Versuch = int(input("Geben Sie eine Zahl zwischen 1 und 100 ein: "))
    Zaehler += 1
    if Versuch < Geheimniss:
        print("Die gesuchte Zahl ist größer.")
    elif Versuch > Geheimniss:
        print("Die gesuchte Zahl ist kleiner.")
    else:
        print(f"Herzlichen Glückwunsch! Sie haben die Zahl {Geheimniss} in {Zaehler} Versuchen erraten.")