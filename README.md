# PROJECT WORK Luca Cappucci 0312402077
# TEMA 1 TRACCIA 25: Data center per l’intelligenza artificiale: rilevazione sul campo e analisi statistica della percezione pubblica in Italia
> **Data center per l’intelligenza artificiale: conoscenza, percezione degli impatti e accettabilità sociale in un campione di 30 cittadini italiani**
>  Luca Cappucci, Informatica per le Aziende Digitali L-31, Università Pegaso, A.A. 2026-2027
> 


## Indice

- [Foglio di calcolo](#Foglio-di-calcolo)
- [Requisiti](#requisiti)
- [Installazione](#installazione)
- [Formato dei file CSV](#formato-dei-file-csv)
- [Uso](#uso)
- [Esempi e CSV inclusi](#esempi-e-csv-inclusi)
- [Struttura del repository](#struttura-del-repository)


## Foglio di calcolo

- Tutto il processo di analisi richiesto dalla traccia è stato eseguito su un Foglio Excel [PW25/ANALISI_PW25.xlsx](docs/ANALISI_PW25.xlsx)
# Analisi statistica: test del chi quadrato e correlazione di Pearson

Due script Python per analizzare dati tabellari

| Script | Cosa fa |
|---|---|
| `src/analisi_chiquadrato.py` | svolge un'analisi tra due variabili: letti i dati in input da un file .csv, costruisce la tabella di contingenza, crea la tabella delle frequenze attese e calcola i valori del chi quadrato e p-value, dando un esito per stabilire se tra le due variabili esiste o meno una dipendenza. |
| `src/analisi_correlazione.py` | calcola le medie, le varianze e la covarianza, il coefficiente di correlazione r di Pearson e il coefficiente di determinazione R², fornendo un'interpretazione sul verso e sull'intensità della relazione tra le due variabili. |

| Libreria | Utilizzo |
|---|---|
| [`pandas`](https://pandas.pydata.org/) |  legge i file csv, pulisce i dati, costruisce e stampa le tabelle |
| [`scipy`](https://scipy.org/) | Funzione `scipy.stats.chi2_contingency` calcola il chi quadrato e p-value |

Le altre librerie importate (`sys`, `re`, `math`) fanno parte della libreria standard di Python.

## Requisiti

- **Python 3.9 o superiore**
- **pip**


### Linux 

```bash
sudo apt-get update
sudo apt install -y python3.12-venv python3-pip
```

### Windows (PowerShell)


```powershell
winget install Python.Python.3.12
```


## Installazione

### Linux / macOS

```bash
# 1. Clona il repository
git clone https://github.com/lucacappucci/PW25.git
cd PW25

# 2. Crea e attiva l'ambiente virtuale
python3 -m venv venv
source venv/bin/activate

# 3. Installa le dipendenze
pip install -r requirements.txt
```

### Windows (PowerShell)

```powershell
# 1. Clona il repository
git clone https://github.com/lucacappucci/PW25.git
cd PW25

# 2. Crea e attiva l'ambiente virtuale
python -m venv venv
venv\Scripts\Activate.ps1

# 3. Installa le dipendenze
pip install -r requirements.txt
```
### Note

- Senza git: dalla pagina del repository clicca **Code → Download ZIP**, estrai l'archivio e apri il terminale nella cartella estratta.

## Formato dei file CSV

- Il **separatore** viene rilevato in automatico tra `;`, `tab`, `|` e `,`. Deve essere lo stesso in tutte le righe.
- Nella **prima riga** ci sono le intestazioni; vengono usate solo le **prime due colonne** (X e Y), le altre sono ignorate.
- I valori devono essere **numerici**. Le righe con celle vuote o non numeriche vengono escluse e il loro numero viene stampato a video.
- Il separatore decimale deve essere il **punto** (`3.5`, non `3,5`).
- Per il chi quadrato, un valore **> 0** viene considerato «sì» e un valore **≤ 0** «no». Vanno bene quindi sia colonne 0/1 sia scale (ad esempio 0–5).
- Per il chi quadrato, dai nomi delle colonne vengono tolti il codice iniziale della domanda (es. `D1.`, `Q3:`) e il testo tra parentesi, in modo che l'output sia leggibile.

## Uso

Attiva prima l'ambiente virtuale (vedi [Requisiti e installazione](#requisiti-e-installazione)).

### Linux / macOS

```bash
python3 src/analisi_chiquadrato.py data/<file.csv>
python3 src/analisi_correlazione.py data/<file.csv>
```

### Windows (PowerShell)

```powershell
python src\analisi_chiquadrato.py data\<file.csv>
python src\analisi_correlazione.py data\<file.csv>
```

## Esempi e CSV inclusi

La cartella `data/` contiene file di esempio servono a mostrare la gestione ordinaria e degli errori.


## Struttura del repository

```
.
├── README.md
├── requirements.txt
├── src/
│   ├── analisi_chiquadrato.py
│   └── analisi_correlazione.py
├── data/
│   ├── file
│   ├──  file
├── docs/
│   ├── ANALISI_PW25.xlsx

```

