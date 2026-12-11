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


## Foglio di calcolo

- Tutto il processo di analisi richiesto dalla traccia è stato eseguito su un Foglio Excel [PW25/ANALISI_PW25.xlsx](docs/ANALISI_PW25.xlsx)
# Analisi statistica: test del chi quadrato e correlazione di Pearson

Due script Python per analizzare dati tabellari

| Script | Cosa fa |
|---|---|
| `src/analisi_chiquadrato.py` | svolge un'analisi tra due variabili: letti i dati in input da un file .csv, costruisce la tabella di contingenza, crea la tabella delle frequenze attese e calcola i valori del chi quadrato e p-value, dando un esito per stabilire se tra le due variabili esiste o meno una dipendenza. |
| `src/analisi_correlazione.py` | calcola le medie, le varianze e la covarianza, il coefficiente di correlazione r di Pearson e il coefficiente di determinazione R², fornendo un'interpretazione sul verso e sull'intensità della relazione tra le due variabili. |


## Requisiti

- **Python 3.9 o superiore**
- **pip**

### Linux 

```bash
sudo apt-get update
sudo apt install -y python3 python3-pip python3-venv
```

### Windows (PowerShell)


```powershell
winget install Python.Python.3.12
```
| Libreria | Utilizzo |
|---|---|
| [`pandas`](https://pandas.pydata.org/) |  legge i file csv, pulisce i dati, costruisce e stampa le tabelle |
| [`scipy`](https://scipy.org/) | Funzione `scipy.stats.chi2_contingency` calcola il chi quadrato e p-value |

Le altre librerie importate (`sys`, `re`, `math`) fanno parte della libreria standard di Python.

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

## Uso

Attiva prima l'ambiente virtuale (vedi [Requisiti e installazione](#requisiti))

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

La cartella `data/` contiene file di esempio che servono a mostrare sia la gestione ordinaria sia la gestione degli errori dei due scripts.


```

