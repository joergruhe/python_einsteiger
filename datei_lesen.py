from operator import le


woerter = {}
words = {}
with open("/Users/ruhej/python_entwicklung/python_einsteiger/woerterbuch.txt", "r") as fobj:
    for line in fobj:
        line = line.strip()
        zuordnung = line.split(" ")
        if len(zuordnung) == 2:
            print("ZUordnung 1" ,  zuordnung[1], "ZUordnung 0", zuordnung[0])
            woerter[zuordnung[0]] = zuordnung[1]
            words[zuordnung[1]] = zuordnung[0]
    while True:
        eingabe = input("Geben Sie ein Wort ein (oder 'exit' zum Beenden): ")
        if eingabe.lower() == 'exit':
            break
        bedeutung = woerter.get(eingabe)
        if bedeutung:
            print(f"Die Bedeutung von '{eingabe}' ist: {bedeutung}")
        elif eingabe in words:
            print(f"Die Bedeutung von '{eingabe}' ist: {words[eingabe]}")
        else:
            print(f"Das Wort '{eingabe}' wurde nicht im Wörterbuch gefunden.")
