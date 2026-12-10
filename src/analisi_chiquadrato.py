import sys
import re
import pandas as pd
from scipy.stats import chi2_contingency


def pulisci_nome(nome):
    nome = re.sub(r"\(.*?\)", "", nome) #Toglie le parentesi e il loro contenuto
    nome = re.sub(r"^\s*[A-Za-z]\d+[.:]?\s+", "", nome) #Toglie il codice della domanda iniziale
    return nome.strip()


def trova_separatore(percorso):
    #Trova separatore
    with open(percorso, encoding="utf-8-sig") as f:
        righe = [r.strip() for r in f.read().splitlines() if r.strip()]
    dati = righe[1:11] or righe
    for sep in [";", "\t", "|", ","]:
        conteggi = {r.count(sep) for r in dati}
        if len(conteggi) == 1 and conteggi.pop() >= 1:
            return sep
    sys.exit("Errore nel separatore del CSV.")


def leggi_csv(percorso):
    sep = trova_separatore(percorso)
    df = pd.read_csv(percorso, sep=sep, encoding="utf-8-sig")
    if df.shape[1] < 2:
        sys.exit("Errore, servono almeno due colonne")
    df = df.iloc[:, :2]
    df.columns = [str(c).strip() for c in df.columns]
    #Celle in errore (vuote o con valore non numerico)
    df = df.apply(lambda col: pd.to_numeric(col, errors="coerce"))
    totale = len(df)
    df = df.dropna()
    return df, totale - len(df)


def stampa_tabella(titolo, tab, decimali=0):
    print(f"\n{titolo}")
    fmt = f"{{:.{decimali}f}}"
    tab = tab.copy()
    for c in tab.columns:
        tab[c] = tab[c].map(fmt.format)
    print(tab.to_string())


def main():
    if len(sys.argv) < 2:
        sys.exit("Comando da utilizzare: python3 analisi_chiquadrato.py <file.csv>")

    df, escluse = leggi_csv(sys.argv[1])
    nome_x_raw, nome_y_raw = df.columns
    nx, ny = pulisci_nome(nome_x_raw), pulisci_nome(nome_y_raw)

    x_si = df.iloc[:, 0] > 0
    y_si = df.iloc[:, 1] > 0

    righe = [f"{nx} si", f"{nx} no"]
    colonne = [f"{ny} si", f"{ny} no"]

    #Tabella di contingenza
    obs = pd.DataFrame(
        [[(x_si & y_si).sum(),  (x_si & ~y_si).sum()],
         [(~x_si & y_si).sum(), (~x_si & ~y_si).sum()]],
        index=righe, columns=colonne,
    )

    con_totali = obs.copy()
    con_totali["Totale"] = con_totali.sum(axis=1)
    con_totali.loc["Totale"] = con_totali.sum(axis=0)

    print("=" * 60)
    print(f"X = {nome_x_raw}\nY = {nome_y_raw}")
    if escluse:
        print(f"Righe escluse per dati mancanti o non numerici: {escluse}")
    print("=" * 60)
    stampa_tabella("Tabella di contingenza (frequenze osservate)", con_totali)

    #Se un intera riga o colonna è vuota il chi quadrato non è calcolabile
    if (obs.sum(axis=0) == 0).any() or (obs.sum(axis=1) == 0).any():
        sys.exit("\nUna categoria ha 0 osservazioni: chi quadrato non calcolabile.")

    #Chi quadrato
    chi2, p, gl, attese = chi2_contingency(obs, correction=False)
    attese = pd.DataFrame(attese, index=righe, columns=colonne)

    stampa_tabella("Tabella di indipendenza", attese, decimali=2)

    print("\n" + "-" * 60)
    print(f"Chi quadrato = {chi2:.3f}")
    print(f"p-value = {p:.3f}")
    print("-" * 60)

    val_rif_dip = 0.05
    if p < val_rif_dip:
        print(f"ESITO\n"
              f"p < {val_rif_dip}: "
              f"Emerge dipendenza tra '{nx}' e '{ny}'.")
    else:
        print(f"ESITO\n"
              f"p >= {val_rif_dip}: "
              f"Non emerge dipendenza significativa tra '{nx}' e '{ny}'.")


if __name__ == "__main__":
    main()
