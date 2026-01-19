"""Il programma deve presentare un menu interattivo con le seguenti opzioni:
Gestione Corsi:
Permettere l'inserimento di un nuovo corso (es: "Python Junior", "Web Design").
Gestione Partecipanti:
Iscrivere una partecipante a un corso esistente inserendo Nome, Cognome e Nome Corso.
Assegnazione Goleador:
Registrare una vincita di caramelle per una partecipante. Il sistema deve salvare:
Quante Goleador sono state vinte.
La data e l'ora automatica dell'assegnazione (timestamp).
Analytics & Statistiche:
Visualizzare il totale di Goleador vinte per ogni corso.
Identificare la "Top Scorer" (chi ha vinto più caramelle in assoluto).
(Opzionale) Integrare Gemini AI per generare un commento motivazionale basato
 sull'andamento della classe."""

import json

def assegnazione_goleador() -> None:
    nome = input("Nome partecipante: ")
    goleador = int(input("Quante Goleador assegnare: "))

    try:
        with open("partecipanti.txt", "r", encoding="utf-8") as f:
            partecipanti = json.load(f)
    except FileNotFoundError:
        print("Nessun partecipante registrato.")
        return

    for p in partecipanti:
        if p["Nome"] == nome:
            p["Goleador"] += goleador
            break
    else:
        print("Partecipante non trovato.")
        return

    with open("partecipanti.txt", "w", encoding="utf-8") as f:
        json.dump(partecipanti, f, indent=2)

    print("Goleador assegnate correttamente.")



def inserimento_partecipante() -> dict:
    nome = input("Inserisci nome partecipante: ")
    cognome = input("Inserisci cognome partecipante: ")
    corso = input("Inserisci corso partecipante: ")
    goleador = int(input("Inserisci Goleador iniziali: "))

    return {
        "Nome": nome,
        "Cognome": cognome,
        "Corso": corso,
        "Goleador": goleador
    }


    

def gestione_partecipanti() -> list[dict[str, str]]:
    partecipanti: list[dict[str, str]] = []

    scelta = int(input("1.Inserisci partecipante\n2.Visualizza partecipanti\n3:Menu\nScelta: "))

    if scelta == 1:
        with open("partecipanti.txt", 'w') as f:
            f.write(str(partecipanti)) 
        partecipanti = inserimento_partecipante()
       

    elif scelta == 2:
        try:
            with open("partecipanti.txt", "r") as f:
                for riga in f:
                    print(riga.strip())
        except FileNotFoundError:
            print("Nessun partecipante registrato.")
    elif scelta == 3:
        menu()
   
    return partecipanti
    

def gestione_corsi() -> list[str]:
    lista_corsi: list[str] = []

    while True:
        scelta = int(input(
            "\nMenu corsi:\n"
            "1. Aggiungi nuovo corso\n"
            "2. Stampa lista corsi\n"
            "3. Esci\n"
            "Inserisci la tua scelta: "
        ))

        if scelta == 1:
            nuovo_corso = input("Aggiungi nuovo corso: ")
            lista_corsi.append(nuovo_corso)

        elif scelta == 2:
            if not lista_corsi:
                print("Nessun corso registrato.")
            else:
                print("Corsi registrati:", lista_corsi)

        elif scelta == 3:
            print("Uscita dal programma.")
            menu() 
            


        else:
            print("Scelta non valida.")



def menu() -> int:
    return int(input(
        "1.Gestione Corsi\n"
        "2.Gestione Partecipanti\n"
        "3.Assegnazione Goleador\n"
        "4.Analytics & Statistiche\n"
        "Inserisci la tua scelta: "
    ))

def main() -> None:
    scelta = menu()

    if scelta == 1:
        corsi = gestione_corsi()
        print("Corsi inseriti: ", corsi)

    elif scelta == 2:
        partecipanti = gestione_partecipanti()
        print("Partecipanti: ", partecipanti)
    elif scelta == 3:
        goleador = assegnazione_goleador()
        print("Goleador: ", goleador)

if __name__ == "__main__":
    main()

    

