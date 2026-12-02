//! Lettura dei Tarocchi: Arcani Maggiori, con gli stendimenti piu' noti.
//! Nessuna dipendenza esterna.

use std::collections::hash_map::RandomState;
use std::env;
use std::hash::{BuildHasher, Hasher};
use std::io::{self, Write};
use std::process;
use std::time::{SystemTime, UNIX_EPOCH};

struct Arcano {
    num: u8,
    nome: &'static str,
    kw: &'static str,
    dritto: &'static str,
    rovescio: &'static str,
}

const fn a(
    num: u8,
    nome: &'static str,
    kw: &'static str,
    dritto: &'static str,
    rovescio: &'static str,
) -> Arcano {
    Arcano { num, nome, kw, dritto, rovescio }
}

static ARCANI: [Arcano; 22] = [
    a(0, "Il Matto", "inizio, libertà, spontaneità",
      "Un nuovo inizio, un salto nel vuoto fatto con fiducia. Leggerezza, spirito d'avventura, apertura all'imprevisto.",
      "Imprudenza, ingenuità, scelte irriflesse. Paura di partire o, al contrario, leggerezza che diventa incoscienza."),
    a(1, "Il Mago", "volontà, abilità, iniziativa",
      "Hai gli strumenti per agire: talento, comunicazione, capacità di trasformare l'idea in realtà.",
      "Talento sprecato, manipolazione, inganno o progetti che restano sulla carta."),
    a(2, "La Papessa", "intuizione, segreto, interiorità",
      "Ascolta la voce interiore. Conoscenza nascosta, silenzio fertile, attesa e discrezione.",
      "Segreti che pesano, intuizione ignorata, chiusura o informazioni taciute."),
    a(3, "L'Imperatrice", "fertilità, abbondanza, cura",
      "Creatività, nutrimento, sensualità, crescita concreta. Un periodo fecondo e accogliente.",
      "Dipendenza, soffocamento, blocco creativo o trascuratezza di sé e degli altri."),
    a(4, "L'Imperatore", "struttura, autorità, stabilità",
      "Ordine, solidità, leadership e protezione. Serve disciplina e un piano chiaro.",
      "Rigidità, autoritarismo, controllo eccessivo o, al contrario, mancanza di regole."),
    a(5, "Il Papa", "tradizione, insegnamento, valori",
      "Guida, consiglio di un maestro, rispetto delle regole condivise e dei valori.",
      "Dogmatismo, conformismo, ribellione sterile o consigli poco affidabili."),
    a(6, "Gli Amanti", "scelta, amore, armonia",
      "Un bivio che coinvolge il cuore e i valori. Unione, attrazione, coerenza tra desiderio e scelta.",
      "Indecisione, squilibrio nella relazione, scelta rimandata o fatta per le ragioni sbagliate."),
    a(7, "Il Carro", "vittoria, determinazione, movimento",
      "Successo ottenuto con controllo e determinazione. Direzione chiara, avanzamento.",
      "Perdita di rotta, aggressività, forze contrastanti non governate, ostacoli e ritardi."),
    a(8, "La Giustizia", "equilibrio, verità, causa-effetto",
      "Equità e responsabilità. Ogni azione ha conseguenze: decisioni lucide, questioni legali risolte.",
      "Ingiustizia, parzialità, evitare le proprie responsabilità, squilibrio."),
    a(9, "L'Eremita", "ricerca, saggezza, solitudine",
      "Momento di ritiro e riflessione. Una luce interiore che guida; maturità e consapevolezza.",
      "Isolamento eccessivo, chiusura, rifiuto di consigli o paura di stare con se stessi."),
    a(10, "La Ruota della Fortuna", "ciclo, destino, svolta",
      "Una svolta favorevole, il ciclo che gira. Accetta il cambiamento e cogli l'occasione.",
      "Battuta d'arresto, sfortuna passeggera, resistenza al cambiamento, ciclo che si ripete."),
    a(11, "La Forza", "coraggio, pazienza, dominio di sé",
      "Forza gentile: autocontrollo, compassione, resilienza. Si vince con dolcezza, non con la violenza.",
      "Insicurezza, scoppi d'ira, energia dispersa, dubbio su se stessi."),
    a(12, "L'Appeso", "sospensione, sacrificio, nuovo sguardo",
      "Pausa necessaria, cambio di prospettiva, resa consapevole. Si guadagna lasciando andare.",
      "Stallo inutile, sacrificio vano, resistenza a lasciar andare, vittimismo."),
    a(13, "La Morte", "fine, trasformazione, rinascita",
      "Non morte fisica ma chiusura di un ciclo. Taglio netto che libera spazio al nuovo.",
      "Paura del cambiamento, attaccamento a ciò che è finito, trasformazione lenta e dolorosa."),
    a(14, "La Temperanza", "equilibrio, moderazione, guarigione",
      "Armonia, pazienza, giusta misura. Integrazione di opposti, recupero e dialogo.",
      "Eccessi, squilibrio, fretta, mancanza di misura o di visione a lungo termine."),
    a(15, "Il Diavolo", "attaccamento, istinto, ombra",
      "Legami che incatenano: passioni, dipendenze, materialismo. Spesso la catena è allentata e si può uscire.",
      "Liberazione, presa di coscienza, rottura di un vincolo, ma anche ricaduta nelle vecchie abitudini."),
    a(16, "La Torre", "crollo, rivelazione, liberazione",
      "Crollo improvviso di ciò che era costruito su basi false. Shock che porta verità e libertà.",
      "Disastro evitato o rimandato, paura del crollo, cambiamento imposto che si subisce."),
    a(17, "La Stella", "speranza, ispirazione, guarigione",
      "Fiducia nel futuro, serenità dopo la tempesta, ispirazione e rinnovamento.",
      "Sfiducia, scoraggiamento, speranze disilluse, perdita di orientamento."),
    a(18, "La Luna", "illusione, inconscio, paura",
      "Ambiguità, sogni, intuizioni confuse. Non tutto è come appare: procedi con cautela.",
      "Il velo si solleva: chiarezza, paure superate; oppure ansia e confusione che persistono."),
    a(19, "Il Sole", "gioia, successo, vitalità",
      "Luce, felicità, chiarezza, successo e buona salute. Un esito positivo e visibile.",
      "Gioia offuscata, ottimismo eccessivo, successo ritardato ma non negato."),
    a(20, "Il Giudizio", "risveglio, chiamata, bilancio",
      "Rinascita, resa dei conti con il passato, una chiamata a cambiare vita. Perdono e consapevolezza.",
      "Autocritica eccessiva, dubbi, rifiuto di ascoltare la chiamata, rimpianti."),
    a(21, "Il Mondo", "completamento, realizzazione, integrazione",
      "Un ciclo si compie con successo. Realizzazione, pienezza, viaggio concluso.",
      "Incompiutezza, ritardi nel traguardo, manca l'ultimo passo per chiudere il cerchio."),
];

struct Stendimento {
    chiave: &'static str,
    nome: &'static str,
    descr: &'static str,
    posizioni: &'static [&'static str],
}

static STENDIMENTI: [Stendimento; 10] = [
    Stendimento {
        chiave: "una-carta",
        nome: "Carta del giorno (1 carta)",
        descr: "Il consiglio o il tema della giornata. Ideale per una risposta rapida.",
        posizioni: &["Il messaggio del momento"],
    },
    Stendimento {
        chiave: "si-no",
        nome: "Sì / No (1 carta)",
        descr: "Risposta a una domanda chiusa. Il verdetto deriva dalla carta e dal suo verso.",
        posizioni: &["La risposta"],
    },
    Stendimento {
        chiave: "tre-carte",
        nome: "Passato – Presente – Futuro (3 carte)",
        descr: "Lo stendimento classico: da dove vieni, dove sei, dove stai andando.",
        posizioni: &["Passato", "Presente", "Futuro"],
    },
    Stendimento {
        chiave: "mente-corpo-spirito",
        nome: "Mente – Corpo – Spirito (3 carte)",
        descr: "Fotografia dello stato interiore su tre piani.",
        posizioni: &["Mente", "Corpo", "Spirito"],
    },
    Stendimento {
        chiave: "situazione-ostacolo-consiglio",
        nome: "Situazione – Ostacolo – Consiglio (3 carte)",
        descr: "Per una questione concreta: cosa accade, cosa blocca, come agire.",
        posizioni: &["La situazione", "L'ostacolo", "Il consiglio"],
    },
    Stendimento {
        chiave: "relazione",
        nome: "Relazione (5 carte)",
        descr: "Per rapporti di coppia, amicizia o lavoro.",
        posizioni: &["Tu", "L'altra persona", "La natura del legame", "Cosa ostacola", "Evoluzione possibile"],
    },
    Stendimento {
        chiave: "bivio",
        nome: "Scelta / Bivio (5 carte)",
        descr: "Per decidere tra due strade.",
        posizioni: &["Il punto di partenza", "Strada A: sviluppo", "Strada A: esito", "Strada B: sviluppo", "Strada B: esito"],
    },
    Stendimento {
        chiave: "ferro-di-cavallo",
        nome: "Ferro di cavallo (7 carte)",
        descr: "Panoramica di una situazione, con influenze esterne e risultato.",
        posizioni: &["Passato", "Presente", "Futuro prossimo", "Il consultante", "L'ambiente / gli altri", "Ostacoli", "Esito finale"],
    },
    Stendimento {
        chiave: "croce-celtica",
        nome: "Croce Celtica (10 carte)",
        descr: "Il più celebre stendimento: analisi profonda di una questione.",
        posizioni: &[
            "1. Il presente: il cuore della questione",
            "2. L'ostacolo / l'influenza che incrocia",
            "3. La base: le radici, l'inconscio",
            "4. Il passato recente",
            "5. La corona: obiettivo o ideale cosciente",
            "6. Il futuro prossimo",
            "7. Il consultante: atteggiamento verso la situazione",
            "8. L'ambiente: influenze esterne e persone intorno",
            "9. Speranze e timori",
            "10. Esito finale",
        ],
    },
    Stendimento {
        chiave: "ruota-dell-anno",
        nome: "Ruota dell'anno (12 carte)",
        descr: "Una carta per ciascun mese a venire.",
        posizioni: &[
            "Mese 1", "Mese 2", "Mese 3", "Mese 4", "Mese 5", "Mese 6",
            "Mese 7", "Mese 8", "Mese 9", "Mese 10", "Mese 11", "Mese 12",
        ],
    },
];

// Verdetto Sì/No: arcani favorevoli e sfavorevoli (dritti); gli altri (Luna, Giudizio) = forse.
const SI: [u8; 13] = [0, 1, 3, 4, 6, 7, 8, 10, 11, 14, 17, 19, 21];
const NO: [u8; 7] = [2, 5, 9, 12, 13, 15, 16];

// ---------------------------------------------------------------- RNG

/// splitmix64: piccolo generatore, sufficiente per mescolare un mazzo.
struct Rng(u64);

impl Rng {
    fn new(seed: Option<u64>) -> Self {
        let s = seed.unwrap_or_else(|| {
            let t = SystemTime::now().duration_since(UNIX_EPOCH).map(|d| d.as_nanos() as u64).unwrap_or(0);
            let mut h = RandomState::new().build_hasher(); // entropia del sistema
            h.write_u64(t);
            h.finish()
        });
        Rng(s)
    }
    fn next(&mut self) -> u64 {
        self.0 = self.0.wrapping_add(0x9E37_79B9_7F4A_7C15);
        let mut z = self.0;
        z = (z ^ (z >> 30)).wrapping_mul(0xBF58_476D_1CE4_E5B9);
        z = (z ^ (z >> 27)).wrapping_mul(0x94D0_49BB_1331_11EB);
        z ^ (z >> 31)
    }
    /// Intero uniforme in 0..n (rifiuto per evitare il bias del modulo).
    fn below(&mut self, n: usize) -> usize {
        let n = n as u64;
        let zone = u64::MAX - (u64::MAX % n);
        loop {
            let v = self.next();
            if v < zone {
                return (v % n) as usize;
            }
        }
    }
    fn coin(&mut self) -> bool {
        self.next() & 1 == 1
    }
}

// ---------------------------------------------------------------- Lettura

struct Estratta {
    arcano: &'static Arcano,
    rovesciata: bool,
}

fn estrai(n: usize, rovesciate: bool, rng: &mut Rng) -> Vec<Estratta> {
    let mut mazzo: Vec<&'static Arcano> = ARCANI.iter().collect();
    for i in (1..mazzo.len()).rev() {
        mazzo.swap(i, rng.below(i + 1));
    }
    mazzo
        .into_iter()
        .take(n)
        .map(|arcano| Estratta { arcano, rovesciata: rovesciate && rng.coin() })
        .collect()
}

fn wrap(txt: &str, indent: &str) -> String {
    const LARGHEZZA: usize = 78;
    let mut out = String::new();
    let mut riga = String::from(indent);
    let mut vuota = true;
    for parola in txt.split_whitespace() {
        if !vuota && riga.chars().count() + 1 + parola.chars().count() > LARGHEZZA {
            out.push_str(&riga);
            out.push('\n');
            riga = String::from(indent);
            vuota = true;
        }
        if !vuota {
            riga.push(' ');
        }
        riga.push_str(parola);
        vuota = false;
    }
    out.push_str(&riga);
    out
}

fn verdetto(num: u8, rovesciata: bool) -> String {
    let base = if SI.contains(&num) {
        1
    } else if NO.contains(&num) {
        -1
    } else {
        return "FORSE: la situazione non è ancora chiara, riformula la domanda.".into();
    };
    let positivo = (base > 0) != rovesciata;
    let riserva = if rovesciata { " con riserva" } else { "" };
    format!("{}{}.", if positivo { "SÌ" } else { "NO" }, riserva)
}

fn nomi(num: &[u8]) -> String {
    num.iter().map(|&i| ARCANI[i as usize].nome).collect::<Vec<_>>().join(", ")
}

fn sintesi(carte: &[Estratta]) -> String {
    let n = carte.len();
    let rov = carte.iter().filter(|c| c.rovesciata).count();
    let presenti = |set: &[u8]| -> Vec<u8> {
        set.iter().copied().filter(|x| carte.iter().any(|c| c.arcano.num == *x)).collect()
    };
    let mut r: Vec<String> = Vec::new();
    if rov == 0 {
        r.push("Le energie scorrono liberamente: nessuna carta rovesciata.".into());
    } else if rov * 2 > n {
        r.push(format!(
            "{rov} carte su {n} sono rovesciate: energie bloccate o interiorizzate, momento di revisione piuttosto che di azione."
        ));
    } else {
        r.push(format!("{rov} carte su {n} sono rovesciate: alcuni nodi da sciogliere."));
    }
    let t = presenti(&[10, 13, 16, 20]);
    if !t.is_empty() {
        r.push(format!("Presenza di arcani di trasformazione ({}): grandi cambiamenti all'orizzonte.", nomi(&t)));
    }
    let p = presenti(&[3, 14, 17, 19, 21]);
    if p.len() >= 2 {
        r.push(format!("Diversi arcani luminosi ({}): prospettiva favorevole.", nomi(&p)));
    }
    let o = presenti(&[9, 12, 15, 18]);
    if o.len() >= 2 {
        r.push(format!("Arcani d'ombra e introspezione ({}): serve lavoro interiore prima di agire.", nomi(&o)));
    }
    r.push("Ricorda: i tarocchi offrono uno specchio per riflettere, non una sentenza.".into());
    r.join(" ")
}

fn stampa_lettura(sp: &Stendimento, domanda: &str, rovesciate: bool, rng: &mut Rng) {
    let carte = estrai(sp.posizioni.len(), rovesciate, rng);
    println!();
    println!("{}", "=".repeat(78));
    println!("{}", sp.nome.to_uppercase());
    println!("{}", sp.descr);
    if !domanda.is_empty() {
        println!("Domanda: \"{domanda}\"");
    }
    println!("{}", "=".repeat(78));

    for (pos, c) in sp.posizioni.iter().zip(&carte) {
        let ar = c.arcano;
        println!("\n▸ {pos}");
        println!("  [{}] {} ({})", ar.num, ar.nome, if c.rovesciata { "rovesciata" } else { "dritta" });
        println!("  Parole chiave: {}", ar.kw);
        println!("{}", wrap(if c.rovesciata { ar.rovescio } else { ar.dritto }, "    "));
        if sp.chiave == "si-no" {
            println!("\n  Verdetto: {}", verdetto(ar.num, c.rovesciata));
        }
    }
    if carte.len() > 1 {
        println!("\n{}", "-".repeat(78));
        println!("SINTESI");
        println!("{}", wrap(&sintesi(&carte), ""));
    }
    println!();
}

// ---------------------------------------------------------------- CLI

fn elenco_stendimenti() {
    for s in &STENDIMENTI {
        println!("  {:<32} {}", s.chiave, s.nome);
    }
}

fn elenco_arcani() {
    for a in &ARCANI {
        println!("  {:>2}  {:<24} {}", a.num, a.nome, a.kw);
    }
}

fn leggi_riga(prompt: &str) -> Option<String> {
    print!("{prompt}");
    io::stdout().flush().ok();
    let mut s = String::new();
    match io::stdin().read_line(&mut s) {
        Ok(0) | Err(_) => None,
        Ok(_) => Some(s.trim().to_string()),
    }
}

fn menu(rovesciate: bool, rng: &mut Rng) {
    loop {
        println!("\n✨  TAROCCHI – Arcani Maggiori  ✨\n");
        for (i, s) in STENDIMENTI.iter().enumerate() {
            println!("  {:>2}) {}", i + 1, s.nome);
        }
        println!("   a) Elenco degli arcani");
        println!("   q) Esci");
        let Some(scelta) = leggi_riga("\nScegli: ") else { return };
        let scelta = scelta.to_lowercase();
        if scelta.is_empty() || scelta == "q" {
            return;
        }
        if scelta == "a" {
            elenco_arcani();
            continue;
        }
        match scelta.parse::<usize>() {
            Ok(n) if (1..=STENDIMENTI.len()).contains(&n) => {
                let domanda = leggi_riga("Concentrati e scrivi la tua domanda (invio per saltare): ").unwrap_or_default();
                stampa_lettura(&STENDIMENTI[n - 1], &domanda, rovesciate, rng);
                if leggi_riga("Premi invio per continuare...").is_none() {
                    return;
                }
            }
            _ => println!("Scelta non valida."),
        }
    }
}

const AIUTO: &str = "\
Lettura dei Tarocchi (Arcani Maggiori)

USO:
    tarocchi [OPZIONI]

OPZIONI:
    -s, --stendimento <NOME>   stendimento da eseguire (senza: menu interattivo)
    -d, --domanda <TESTO>      la tua domanda
        --no-rovesciate        usa solo carte dritte
        --seed <N>             seme casuale (letture riproducibili)
        --lista                elenca gli stendimenti
        --arcani               elenca i 22 arcani
    -h, --help                 questo aiuto";

fn errore(msg: &str) -> ! {
    eprintln!("errore: {msg}\n\n{AIUTO}");
    process::exit(2);
}

fn main() {
    let mut stendimento: Option<String> = None;
    let mut domanda = String::new();
    let mut rovesciate = true;
    let mut seed: Option<u64> = None;
    let mut lista = false;
    let mut arcani = false;

    let mut args = env::args().skip(1);
    while let Some(arg) = args.next() {
        let mut valore = |nome: &str| args.next().unwrap_or_else(|| errore(&format!("{nome} richiede un valore")));
        match arg.as_str() {
            "-s" | "--stendimento" => stendimento = Some(valore("--stendimento")),
            "-d" | "--domanda" => domanda = valore("--domanda"),
            "--seed" => {
                seed = Some(valore("--seed").parse().unwrap_or_else(|_| errore("--seed richiede un intero positivo")))
            }
            "--no-rovesciate" => rovesciate = false,
            "--lista" => lista = true,
            "--arcani" => arcani = true,
            "-h" | "--help" => {
                println!("{AIUTO}");
                return;
            }
            altro => errore(&format!("opzione sconosciuta: {altro}")),
        }
    }

    let mut rng = Rng::new(seed);
    if lista {
        return elenco_stendimenti();
    }
    if arcani {
        return elenco_arcani();
    }
    match stendimento {
        Some(nome) => match STENDIMENTI.iter().find(|s| s.chiave == nome) {
            Some(sp) => stampa_lettura(sp, &domanda, rovesciate, &mut rng),
            None => errore(&format!("stendimento sconosciuto: {nome} (vedi --lista)")),
        },
        None => menu(rovesciate, &mut rng),
    }
}
