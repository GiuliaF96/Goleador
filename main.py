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

def gestione_corsi() -> list[str]:
    lista_corsi: list[str] = []
    while True:
        scelta_menu_corsi = int(input("Vuoi aggiungere un nuovo corso:\n1.SI\n2.No\n3.Stampa lista\nInserisci la tua scelta: "))
        if scelta_menu_corsi == 1 or 3:
            if scelta_menu_corsi == 3:
                print(lista_corsi)
                scelta_menu_corsi = int(input("Vuoi aggiungere un nuovo corso:\n1.SI\n2.No\n3.Stampa lista\nInserisci la tua scelta: "))
            else: 
                nuovo_corso = input("Aggiungi nuovo corso: ")
                lista_corsi.append(nuovo_corso)
        else:
            break
    return lista_corsi

def menu() -> int:
    scelta = int(input("1.Gestione Corsi\n2.Gestione Partecipanti\n3.Assegnazione Goleador\n4.Analytics & Statistiche\nInserisci la tua scelta: "))
    return scelta

def main() -> None:
    scelta = menu()
    print("Scelta menu:", scelta)
    if scelta == 1:
        corsi = gestione_corsi()
        print("Corsi inseriti:", corsi)


if __name__ == "__main__":
    main()

    

