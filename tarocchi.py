#!/usr/bin/env python3
"""Lettura dei Tarocchi: Arcani Maggiori, con gli stendimenti piu' noti.

Uso:
    python tarocchi.py                       # menu interattivo
    python tarocchi.py -s croce-celtica -d "Dovrei cambiare lavoro?"
    python tarocchi.py -s tre-carte --no-rovesciate --seed 42
    python tarocchi.py --lista               # elenca gli stendimenti
    python tarocchi.py --arcani              # elenca i 22 arcani
"""
import argparse
import random
import sys
import textwrap

# (numero, nome, parole chiave, significato dritto, significato rovesciato)
ARCANI = [
    (0, "Il Matto", "inizio, libertà, spontaneità",
     "Un nuovo inizio, un salto nel vuoto fatto con fiducia. Leggerezza, spirito d'avventura, apertura all'imprevisto.",
     "Imprudenza, ingenuità, scelte irriflesse. Paura di partire o, al contrario, leggerezza che diventa incoscienza."),
    (1, "Il Mago", "volontà, abilità, iniziativa",
     "Hai gli strumenti per agire: talento, comunicazione, capacità di trasformare l'idea in realtà.",
     "Talento sprecato, manipolazione, inganno o progetti che restano sulla carta."),
    (2, "La Papessa", "intuizione, segreto, interiorità",
     "Ascolta la voce interiore. Conoscenza nascosta, silenzio fertile, attesa e discrezione.",
     "Segreti che pesano, intuizione ignorata, chiusura o informazioni taciute."),
    (3, "L'Imperatrice", "fertilità, abbondanza, cura",
     "Creatività, nutrimento, sensualità, crescita concreta. Un periodo fecondo e accogliente.",
     "Dipendenza, soffocamento, blocco creativo o trascuratezza di sé e degli altri."),
    (4, "L'Imperatore", "struttura, autorità, stabilità",
     "Ordine, solidità, leadership e protezione. Serve disciplina e un piano chiaro.",
     "Rigidità, autoritarismo, controllo eccessivo o, al contrario, mancanza di regole."),
    (5, "Il Papa", "tradizione, insegnamento, valori",
     "Guida, consiglio di un maestro, rispetto delle regole condivise e dei valori.",
     "Dogmatismo, conformismo, ribellione sterile o consigli poco affidabili."),
    (6, "Gli Amanti", "scelta, amore, armonia",
     "Un bivio che coinvolge il cuore e i valori. Unione, attrazione, coerenza tra desiderio e scelta.",
     "Indecisione, squilibrio nella relazione, scelta rimandata o fatta per le ragioni sbagliate."),
    (7, "Il Carro", "vittoria, determinazione, movimento",
     "Successo ottenuto con controllo e determinazione. Direzione chiara, avanzamento.",
     "Perdita di rotta, aggressività, forze contrastanti non governate, ostacoli e ritardi."),
    (8, "La Giustizia", "equilibrio, verità, causa-effetto",
     "Equità e responsabilità. Ogni azione ha conseguenze: decisioni lucide, questioni legali risolte.",
     "Ingiustizia, parzialità, evitare le proprie responsabilità, squilibrio."),
    (9, "L'Eremita", "ricerca, saggezza, solitudine",
     "Momento di ritiro e riflessione. Una luce interiore che guida; maturità e consapevolezza.",
     "Isolamento eccessivo, chiusura, rifiuto di consigli o paura di stare con se stessi."),
    (10, "La Ruota della Fortuna", "ciclo, destino, svolta",
     "Una svolta favorevole, il ciclo che gira. Accetta il cambiamento e cogli l'occasione.",
     "Battuta d'arresto, sfortuna passeggera, resistenza al cambiamento, ciclo che si ripete."),
    (11, "La Forza", "coraggio, pazienza, dominio di sé",
     "Forza gentile: autocontrollo, compassione, resilienza. Si vince con dolcezza, non con la violenza.",
     "Insicurezza, scoppi d'ira, energia dispersa, dubbio su se stessi."),
    (12, "L'Appeso", "sospensione, sacrificio, nuovo sguardo",
     "Pausa necessaria, cambio di prospettiva, resa consapevole. Si guadagna lasciando andare.",
     "Stallo inutile, sacrificio vano, resistenza a lasciar andare, vittimismo."),
    (13, "La Morte", "fine, trasformazione, rinascita",
     "Non morte fisica ma chiusura di un ciclo. Taglio netto che libera spazio al nuovo.",
     "Paura del cambiamento, attaccamento a ciò che è finito, trasformazione lenta e dolorosa."),
    (14, "La Temperanza", "equilibrio, moderazione, guarigione",
     "Armonia, pazienza, giusta misura. Integrazione di opposti, recupero e dialogo.",
     "Eccessi, squilibrio, fretta, mancanza di misura o di visione a lungo termine."),
    (15, "Il Diavolo", "attaccamento, istinto, ombra",
     "Legami che incatenano: passioni, dipendenze, materialismo. Spesso la catena è allentata e si può uscire.",
     "Liberazione, presa di coscienza, rottura di un vincolo, ma anche ricaduta nelle vecchie abitudini."),
    (16, "La Torre", "crollo, rivelazione, liberazione",
     "Crollo improvviso di ciò che era costruito su basi false. Shock che porta verità e libertà.",
     "Disastro evitato o rimandato, paura del crollo, cambiamento imposto che si subisce."),
    (17, "La Stella", "speranza, ispirazione, guarigione",
     "Fiducia nel futuro, serenità dopo la tempesta, ispirazione e rinnovamento.",
     "Sfiducia, scoraggiamento, speranze disilluse, perdita di orientamento."),
    (18, "La Luna", "illusione, inconscio, paura",
     "Ambiguità, sogni, intuizioni confuse. Non tutto è come appare: procedi con cautela.",
     "Il velo si solleva: chiarezza, paure superate; oppure ansia e confusione che persistono."),
    (19, "Il Sole", "gioia, successo, vitalità",
     "Luce, felicità, chiarezza, successo e buona salute. Un esito positivo e visibile.",
     "Gioia offuscata, ottimismo eccessivo, successo ritardato ma non negato."),
    (20, "Il Giudizio", "risveglio, chiamata, bilancio",
     "Rinascita, resa dei conti con il passato, una chiamata a cambiare vita. Perdono e consapevolezza.",
     "Autocritica eccessiva, dubbi, rifiuto di ascoltare la chiamata, rimpianti."),
    (21, "Il Mondo", "completamento, realizzazione, integrazione",
     "Un ciclo si compie con successo. Realizzazione, pienezza, viaggio concluso.",
     "Incompiutezza, ritardi nel traguardo, manca l'ultimo passo per chiudere il cerchio."),
]

# Stendimenti: nome, descrizione, lista di posizioni, [significato dritto/rovescio]
STENDIMENTI = {
    "una-carta": {
        "nome": "Carta del giorno (1 carta)",
        "descr": "Il consiglio o il tema della giornata. Ideale per una risposta rapida.",
        "posizioni": ["Il messaggio del momento"],
    },
    "si-no": {
        "nome": "Sì / No (1 carta)",
        "descr": "Risposta a una domanda chiusa. Il verdetto deriva dalla carta e dal suo verso.",
        "posizioni": ["La risposta"],
    },
    "tre-carte": {
        "nome": "Passato – Presente – Futuro (3 carte)",
        "descr": "Lo stendimento classico: da dove vieni, dove sei, dove stai andando.",
        "posizioni": ["Passato", "Presente", "Futuro"],
    },
    "mente-corpo-spirito": {
        "nome": "Mente – Corpo – Spirito (3 carte)",
        "descr": "Fotografia dello stato interiore su tre piani.",
        "posizioni": ["Mente", "Corpo", "Spirito"],
    },
    "situazione-ostacolo-consiglio": {
        "nome": "Situazione – Ostacolo – Consiglio (3 carte)",
        "descr": "Per una questione concreta: cosa accade, cosa blocca, come agire.",
        "posizioni": ["La situazione", "L'ostacolo", "Il consiglio"],
    },
    "relazione": {
        "nome": "Relazione (5 carte)",
        "descr": "Per rapporti di coppia, amicizia o lavoro.",
        "posizioni": ["Tu", "L'altra persona", "La natura del legame",
                      "Cosa ostacola", "Evoluzione possibile"],
    },
    "bivio": {
        "nome": "Scelta / Bivio (5 carte)",
        "descr": "Per decidere tra due strade.",
        "posizioni": ["Il punto di partenza", "Strada A: sviluppo", "Strada A: esito",
                      "Strada B: sviluppo", "Strada B: esito"],
    },
    "ferro-di-cavallo": {
        "nome": "Ferro di cavallo (7 carte)",
        "descr": "Panoramica di una situazione, con influenze esterne e risultato.",
        "posizioni": ["Passato", "Presente", "Futuro prossimo", "Il consultante",
                      "L'ambiente / gli altri", "Ostacoli", "Esito finale"],
    },
    "croce-celtica": {
        "nome": "Croce Celtica (10 carte)",
        "descr": "Il piu' celebre stendimento: analisi profonda di una questione.",
        "posizioni": ["1. Il presente: il cuore della questione",
                      "2. L'ostacolo / l'influenza che incrocia",
                      "3. La base: le radici, l'inconscio",
                      "4. Il passato recente",
                      "5. La corona: obiettivo o ideale cosciente",
                      "6. Il futuro prossimo",
                      "7. Il consultante: atteggiamento verso la situazione",
                      "8. L'ambiente: influenze esterne e persone intorno",
                      "9. Speranze e timori",
                      "10. Esito finale"],
    },
    "ruota-dell-anno": {
        "nome": "Ruota dell'anno (12 carte)",
        "descr": "Una carta per ciascun mese a venire.",
        "posizioni": ["Mese 1", "Mese 2", "Mese 3", "Mese 4", "Mese 5", "Mese 6",
                      "Mese 7", "Mese 8", "Mese 9", "Mese 10", "Mese 11", "Mese 12"],
    },
}

# Verdetto Sì/No: i numeri sono gli arcani favorevoli, sfavorevoli, ambigui (dritti).
SI = {0, 1, 3, 4, 6, 7, 10, 11, 14, 17, 19, 21, 8}
NO = {13, 15, 16, 12, 9, 5, 2}
# restanti (18 Luna, 20 Giudizio): forse


def verdetto(num, rovesciata):
    if num in SI:
        base = 1
    elif num in NO:
        base = -1
    else:
        return "FORSE: la situazione non è ancora chiara, riformula la domanda."
    if rovesciata:
        base = -base
        qualifica = "con riserva "
    else:
        qualifica = ""
    return ("SÌ " + qualifica if base > 0 else "NO " + qualifica).strip() + "."


def estrai(n, rovesciate, rng):
    mazzo = list(ARCANI)
    rng.shuffle(mazzo)
    return [(c, rovesciate and rng.random() < 0.5) for c in mazzo[:n]]


def wrap(txt, indent="    "):
    return textwrap.fill(txt, width=78, initial_indent=indent, subsequent_indent=indent)


def stampa_lettura(chiave, domanda, rovesciate, rng):
    sp = STENDIMENTI[chiave]
    carte = estrai(len(sp["posizioni"]), rovesciate, rng)
    print()
    print("=" * 78)
    print(sp["nome"].upper())
    print(sp["descr"])
    if domanda:
        print(f'Domanda: "{domanda}"')
    print("=" * 78)

    for pos, ((num, nome, kw, dritto, rovescio), rov) in zip(sp["posizioni"], carte):
        verso = "rovesciata" if rov else "dritta"
        romano = f"{num}" if num else "0"
        print(f"\n▸ {pos}")
        print(f"  [{romano}] {nome} ({verso})")
        print(f"  Parole chiave: {kw}")
        print(wrap(rovescio if rov else dritto))
        if chiave == "si-no":
            print(f"\n  Verdetto: {verdetto(num, rov)}")

    if len(carte) > 1:
        print("\n" + "-" * 78)
        print("SINTESI")
        print(wrap(sintesi(carte), ""))
    print()


def sintesi(carte):
    """Breve sintesi: quantità di rovesciate e presenza di arcani 'forti'."""
    n = len(carte)
    rov = sum(1 for _, r in carte if r)
    nums = {c[0] for c, _ in carte}
    righe = []
    if rov == 0:
        righe.append("Le energie scorrono liberamente: nessuna carta rovesciata.")
    elif rov > n / 2:
        righe.append(f"{rov} carte su {n} sono rovesciate: energie bloccate o interiorizzate, "
                     "momento di revisione piuttosto che di azione.")
    else:
        righe.append(f"{rov} carte su {n} sono rovesciate: alcuni nodi da sciogliere.")
    transiz = nums & {13, 16, 20, 10}
    if transiz:
        righe.append("Presenza di arcani di trasformazione (" +
                     ", ".join(ARCANI[i][1] for i in sorted(transiz)) +
                     "): grandi cambiamenti all'orizzonte.")
    positivi = nums & {17, 19, 21, 3, 14}
    if len(positivi) >= 2:
        righe.append("Diversi arcani luminosi (" +
                     ", ".join(ARCANI[i][1] for i in sorted(positivi)) +
                     "): prospettiva favorevole.")
    ombra = nums & {15, 18, 12, 9}
    if len(ombra) >= 2:
        righe.append("Arcani d'ombra e introspezione (" +
                     ", ".join(ARCANI[i][1] for i in sorted(ombra)) +
                     "): serve lavoro interiore prima di agire.")
    righe.append("Ricorda: i tarocchi offrono uno specchio per riflettere, non una sentenza.")
    return " ".join(righe)


def elenco_stendimenti():
    for k, v in STENDIMENTI.items():
        print(f"  {k:32} {v['nome']}")


def elenco_arcani():
    for num, nome, kw, _, _ in ARCANI:
        print(f"  {num:>2}  {nome:24} {kw}")


def menu(rovesciate, rng):
    chiavi = list(STENDIMENTI)
    while True:
        print("\n✨  TAROCCHI – Arcani Maggiori  ✨\n")
        for i, k in enumerate(chiavi, 1):
            print(f"  {i:>2}) {STENDIMENTI[k]['nome']}")
        print("   a) Elenco degli arcani")
        print("   q) Esci")
        s = input("\nScegli: ").strip().lower()
        if s in ("q", ""):
            return
        if s == "a":
            elenco_arcani()
            continue
        if not s.isdigit() or not 1 <= int(s) <= len(chiavi):
            print("Scelta non valida.")
            continue
        k = chiavi[int(s) - 1]
        domanda = input("Concentrati e scrivi la tua domanda (invio per saltare): ").strip()
        stampa_lettura(k, domanda, rovesciate, rng)
        input("Premi invio per continuare...")


def main():
    for stream in (sys.stdout, sys.stdin):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Lettura dei Tarocchi (Arcani Maggiori).")
    ap.add_argument("-s", "--stendimento", choices=list(STENDIMENTI),
                    help="stendimento da eseguire (senza: menu interattivo)")
    ap.add_argument("-d", "--domanda", default="", help="la tua domanda")
    ap.add_argument("--no-rovesciate", action="store_true",
                    help="usa solo carte dritte")
    ap.add_argument("--seed", type=int, help="seme casuale (per letture riproducibili)")
    ap.add_argument("--lista", action="store_true", help="elenca gli stendimenti")
    ap.add_argument("--arcani", action="store_true", help="elenca i 22 arcani")
    a = ap.parse_args()

    rng = random.Random(a.seed)  # senza seed usa entropia di sistema
    if a.lista:
        return elenco_stendimenti()
    if a.arcani:
        return elenco_arcani()
    if a.stendimento:
        stampa_lettura(a.stendimento, a.domanda, not a.no_rovesciate, rng)
    else:
        menu(not a.no_rovesciate, rng)


if __name__ == "__main__":
    main()
