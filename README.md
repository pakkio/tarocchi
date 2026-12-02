# Tarocchi

Lettura degli arcani maggiori, in tre versioni.

| Cartella | Cosa è | Come si avvia |
|---|---|---|
| `tarocchi.py` | Versione da terminale in Python, senza dipendenze | `python tarocchi.py` |
| `tarocchi-rs/` | Stessa cosa in Rust, senza dipendenze | `cargo run --release -- -s croce-celtica` |
| `web/` | App grafica animata: carte distribuite a passi, più mazzi storici, galleria dei 22 arcani con note storiche | vedi sotto |

Stendimenti: carta del giorno, sì/no, passato-presente-futuro, mente-corpo-spirito, situazione-ostacolo-consiglio, relazione, bivio, ferro di cavallo, Croce Celtica, ruota dell'anno.

## App web

```
cd web
python -m http.server 8000
```

Poi apri http://localhost:8000. Le immagini sono in `web/img/<mazzo>/<carta>.jpg`.

### Scaricare o rigenerare le immagini dei mazzi

Le immagini vengono da Wikimedia Commons. Se mancano, su un altro PC:

```
pip install pillow
python scripts/fetch_decks.py web/img     # Rider-Waite-Smith, Dodal, Conver
python scripts/fetch_decks2.py web/img    # Wirth, Ben-Dov, Renault, Lequart
```

Wikimedia limita le richieste: gli script aspettano e riprovano da soli, quindi possono richiedere qualche minuto. Gli script saltano i file già presenti.

## Licenze delle immagini

- Dominio pubblico: Rider-Waite-Smith (1909), Jean Dodal, Renault, Lequart, Oswald Wirth.
- Nicolas Conver 1760: scansioni CC BY-SA 4.0.
- Yoav Ben-Dov: CC BY 3.0, attribuzione a Dr. Yoav Ben-Dov.

I tarocchi sono uno specchio per riflettere, non una sentenza.
