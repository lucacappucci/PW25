# PROJECT WORK Luca Cappucci 0312402077
# TEMA 1 TRACCIA 25: Data center per l’intelligenza artificiale: rilevazione sul campo e analisi statistica della percezione pubblica in Italia
> **Data center per l’intelligenza artificiale: conoscenza, percezione degli impatti e accettabilità sociale in un campione di 30 cittadini italiani**
>  Luca Cappucci, Informatica per le Aziende Digitali L-31, Università Pegaso, A.A. 2026-2027
> 


## Indice

- [Foglio di calcolo](#Foglio di calcolo)
- [Requisiti](#requisiti)
- [Installazione](#installazione)
- [Formato dei file CSV](#formato-dei-file-csv)
- [Uso](#uso)
- [Esempi e CSV inclusi](#esempi-e-csv-inclusi)
- [Gestione degli errori](#gestione-degli-errori)
- [Test automatici](#test-automatici)
- [Limiti noti](#limiti-noti)
- [Struttura del repository](#struttura-del-repository)
- [Licenza](#licenza)


## Foglio di calcolo

- Tutto il processo di analisi richiesto dalla traccia è stato eseguito su un [Foglio Excel](docs/ANALISI_PW25.xlsx)
- Le librerie elencate in `requirements.txt`:

# Analisi statistica: test del chi quadrato e correlazione di Pearson

Due script Python per analizzare dati tabellari



| Script | Cosa fa |
|---|---|
| `src/analisi_chiquadrato.py` | svolge un'analisi tra due variabili: letti i dati in input da un file .csv, costruisce la tabella di contingenza, crea la tabella delle frequenze attese e calcola i valori del chi quadrato e p-value, dando un esito per stabilire se tra le due variabili esiste o meno una dipendenza. |
| `src/analisi_correlazione.py` | calcola le medie, le varianze e la covarianza, il coefficiente di correlazione r di Pearson e il coefficiente di determinazione R², fornendo un'interpretazione sul verso e sull'intensità della relazione tra le due variabili. |

## Requisiti

- **Python 3 o superiore**
- Le librerie elencate in `requirements.txt`:

| Libreria | Perché serve |
|---|---|
| [`pandas`](https://pandas.pydata.org/) | Lettura del CSV, conversione dei valori in numeri, pulizia dei dati mancanti, tabelle di contingenza |
| [`scipy`](https://scipy.org/) | Funzione `scipy.stats.chi2_contingency` per il calcolo del chi quadrato, del p-value e delle frequenze attese (solo `analisi_chiquadrato.py`) |

`numpy` viene installato automaticamente come dipendenza di pandas e scipy.
Le altre importazioni (`sys`, `re`, `math`) fanno parte della libreria standard di Python.

Per eseguire i test servono in più `pytest` (vedi `requirements-dev.txt`).

## Installazione

```bash
# 1. Clona il repository
git clone https://github.com/<tuo-utente>/<nome-repository>.git
cd <nome-repository>

# 2. Crea e attiva un ambiente virtuale
python3 -m venv venv
source venv/bin/activate          # Linux / macOS
# venv\Scripts\activate           # Windows (cmd o PowerShell)

# 3. Installa le dipendenze
pip install -r requirements.txt
```

## Formato dei file CSV

- Il **separatore** viene rilevato in automatico tra `;`, `tab`, `|` e `,`. Deve essere lo stesso in tutte le righe.
- Nella **prima riga** ci sono le intestazioni; vengono usate solo le **prime due colonne** (X e Y), le altre sono ignorate.
- I valori devono essere **numerici**. Le righe con celle vuote o non numeriche vengono escluse e il loro numero viene stampato a video.
- Il separatore decimale deve essere il **punto** (`3.5`, non `3,5`).
- Per il chi quadrato, un valore **> 0** viene considerato «sì» e un valore **≤ 0** «no». Vanno bene quindi sia colonne 0/1 sia scale (ad esempio 0–5).
- Per il chi quadrato, dai nomi delle colonne vengono tolti il codice iniziale della domanda (es. `D1.`, `Q3:`) e il testo tra parentesi, in modo che l'output sia leggibile.

Esempio (`data/chiquadrato/01_dipendenza_significativa.csv`):

```csv
D1. Utilizza app di studio (sì=1/no=0),D2. Ha superato l'esame (sì=1/no=0)
1,1
0,0
1,1
...
```

## Uso

```bash
python3 src/analisi_chiquadrato.py <file.csv>
python3 src/analisi_correlazione.py <file.csv>
```

Su Windows usa `python` al posto di `python3`.

## Esempi e CSV inclusi

La cartella `data/` contiene file di esempio **sintetici** (generati con valori casuali a scopo dimostrativo, non sono i dati della tesi). Ogni file mostra un comportamento diverso degli script: i file `*_errore_*` servono a mostrare la gestione degli errori.

### Chi quadrato (`data/chiquadrato/`)

| File | Cosa mostra | Esito atteso |
|---|---|---|
| `01_dipendenza_significativa.csv` | Due variabili 0/1 legate tra loro | `p < 0.05`: emerge dipendenza |
| `02_nessuna_dipendenza.csv` | Due variabili 0/1 indipendenti | `p >= 0.05`: non emerge dipendenza |
| `03_scala_likert_separatore_puntoevirgola.csv` | Scala 0–5 (valori > 0 = «sì») e separatore `;` | Emerge dipendenza |
| `04_errore_valori_mancanti_o_non_numerici.csv` | Celle vuote e testo al posto dei numeri | Analisi eseguita, con avviso: `Righe escluse ... : 4` |
| `05_errore_categoria_vuota.csv` | Una colonna è sempre 0 | Errore: `chi quadrato non calcolabile` |
| `06_errore_una_sola_colonna.csv` | Il file ha una sola colonna | Errore: `Errore nel separatore del CSV.` |
| `07_errore_separatore_incoerente.csv` | Righe con separatori diversi | Errore: `Errore nel separatore del CSV.` |
| `08_errore_file_vuoto.csv` | File vuoto | Errore: `Errore nel separatore del CSV.` |

Esempio:

```console
$ python3 src/analisi_chiquadrato.py data/chiquadrato/01_dipendenza_significativa.csv
============================================================
X = D1. Utilizza app di studio (sì=1/no=0)
Y = D2. Ha superato l'esame (sì=1/no=0)
============================================================

Tabella di contingenza (frequenze osservate)
                          Ha superato l'esame si Ha superato l'esame no Totale
Utilizza app di studio si                     25                      3     28
Utilizza app di studio no                      6                     26     32
Totale                                        31                     29     60

Tabella di indipendenza
                          Ha superato l'esame si Ha superato l'esame no
Utilizza app di studio si                  14.47                  13.53
Utilizza app di studio no                  16.53                  15.47

------------------------------------------------------------
Chi quadrato = 29.752
p-value = 0.000
------------------------------------------------------------
ESITO
p < 0.05: Emerge dipendenza tra 'Utilizza app di studio' e 'Ha superato l'esame'.
```

### Correlazione (`data/correlazione/`)

| File | Cosa mostra | Esito atteso |
|---|---|---|
| `01_correlazione_positiva_forte.csv` | Ore di studio vs voto | r ≈ 0.89, correlazione positiva molto forte |
| `02_correlazione_negativa.csv` | Ore di sonno vs stress | r ≈ −0.76, correlazione negativa molto forte |
| `03_nessuna_correlazione.csv` | Altezza vs voto | r ≈ 0.02, correlazione trascurabile |
| `04_correlazione_debole_separatore_puntoevirgola.csv` | Relazione moderata, separatore `;` | r ≈ 0.50, correlazione positiva moderata |
| `05_errore_valori_mancanti_o_non_numerici.csv` | Celle vuote e testo | Analisi eseguita, con avviso: `Righe escluse ... : 3` |
| `06_errore_variabile_costante.csv` | Y ha sempre lo stesso valore | Errore: `r di Pearson non calcolabile` |
| `07_errore_una_sola_coppia_valida.csv` | Meno di 2 righe valide | Errore: `Servono almeno 2 coppie valide` |
| `08_errore_una_sola_colonna.csv` | Il file ha una sola colonna | Errore: `Errore nel separatore del CSV.` |
| `09_errore_file_vuoto.csv` | File vuoto | Errore: `Errore nel separatore del CSV.` |

Esempio:

```console
$ python3 src/analisi_correlazione.py data/correlazione/01_correlazione_positiva_forte.csv
============================================================
X = Ore di studio settimanali
Y = Voto esame (30esimi)
============================================================

N. (coppie valide)              60
Media (x)                   17.242
Media (y)                   23.582
Var(X)                      61.903
Var(Y)                     12.9292
Covarianza(X,Y)             25.139
r di Pearson                 0.889
R² (RQ)                      0.790

------------------------------------------------------------
ESITO
------------------------------------------------------------
Covarianza positiva: X e Y tendono a muoversi nello stesso verso.
r = 0.8886: correlazione positiva molto forte.
R² = 0.7896: la relazione lineare con X spiega il 79.0% della variabilità di Y (quota alta); il restante 21.0% dipende da altri fattori.

CONCLUSIONE: emerge una relazione lineare molto forte e positiva: al crescere di X, Y cresce.
```

Soglie usate per l'interpretazione (in `analisi_correlazione.py`):

| \|r\| | Forza | R² | Quota di variabilità spiegata |
|---|---|---|---|
| < 0.10 | trascurabile | < 0.10 | molto bassa |
| 0.10 – 0.30 | debole | 0.10 – 0.30 | bassa |
| 0.30 – 0.50 | moderata | 0.30 – 0.50 | media |
| 0.50 – 0.70 | forte | ≥ 0.50 | alta |
| ≥ 0.70 | molto forte | | |

## Gestione degli errori

Gli script terminano con codice di uscita `1` e un messaggio chiaro nei casi seguenti:

- **Argomento mancante**: viene mostrato il comando corretto.
- **Separatore non riconosciuto**: file vuoto, con una sola colonna o con righe che hanno un numero diverso di separatori.
- **Meno di due colonne** dopo la lettura del file.
- **Righe non valide** (vuote o non numeriche): non sono un errore, vengono escluse e ne viene stampato il numero.
- **Chi quadrato**: una riga o colonna della tabella di contingenza ha 0 osservazioni.
- **Correlazione**: meno di 2 coppie valide, oppure una variabile costante (varianza nulla).

## Test automatici

```bash
pip install -r requirements-dev.txt
pytest -v
```

I test eseguono entrambi gli script su tutti i CSV di `data/` e verificano esito e codice di uscita.

## Limiti noti

- Se il percorso del file **non esiste**, Python mostra l'errore standard `FileNotFoundError`.
- Il chi quadrato è calcolato **senza correzione di Yates** (`correction=False`) su una tabella 2×2 e non segnala quando le frequenze attese sono basse (< 5), caso in cui il test è poco affidabile.
- Il test di correlazione calcola r e R² ma **non il p-value** di r.
- Il rilevamento del separatore analizza le prime 10 righe di dati.

## Struttura del repository

```
.
├── README.md
├── LICENSE
├── requirements.txt
├── requirements-dev.txt
├── .gitignore
├── src/
│   ├── analisi_chiquadrato.py
│   └── analisi_correlazione.py
├── data/
│   ├── chiquadrato/       # 8 CSV di esempio
│   └── correlazione/      # 9 CSV di esempio
└── tests/
    └── test_scripts.py
```

## Licenza

Distribuito con licenza MIT: vedi il file [LICENSE](LICENSE).
