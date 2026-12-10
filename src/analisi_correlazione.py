import sys
import math
import pandas as pd

#Soglie
SOGLIE_R = [(0.10, "trascurabile"), (0.30, "debole"), (0.50, "moderata"), (0.70, "forte")]
OLTRE_R = "molto forte"
SOGLIE_R2 = [(0.10, "molto bassa"), (0.30, "bassa"), (0.50, "media")]
OLTRE_R2 = "alta"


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


def classifica(valore, soglie, oltre):
    #Restituisce etichetta
    for limite, etichetta in soglie:
        if valore < limite:
            return etichetta
    return oltre


def main():
    if len(sys.argv) < 2:
        sys.exit("Comando da utilizzare: python3 analisi_correlazione.py <file.csv>")

    df, escluse = leggi_csv(sys.argv[1])
    nome_x, nome_y = df.columns
    x, y = df.iloc[:, 0], df.iloc[:, 1]
    n = len(df)

    print("=" * 60)
    print(f"X = {nome_x}\nY = {nome_y}")
    if escluse:
        print(f"Righe escluse per dati mancanti o non numerici: {escluse}")
    print("=" * 60)

    if n < 2:
        sys.exit("\nServono almeno 2 coppie valide per calcolare la correlazione.")

    media_x = x.mean()
    media_y = y.mean()
    var_x = ((x - media_x) ** 2).mean()
    var_y = ((y - media_y) ** 2).mean()
    cov = ((x - media_x) * (y - media_y)).mean()

    if var_x == 0 or var_y == 0:
        sys.exit("\nUna delle due variabili è costante: r di Pearson non calcolabile.")

    r = cov / math.sqrt(var_x * var_y)
    r2 = r ** 2

    #Risultati
    righe = [
        ("N. (coppie valide)", f"{n}"),
        ("Media (x)", f"{media_x:.3f}"),
        ("Media (y)", f"{media_y:.3f}"),
        ("Var(X)", f"{var_x:.3f}"),
        ("Var(Y)", f"{var_y:.4f}"),
        ("Covarianza(X,Y)", f"{cov:.3f}"),
        ("r di Pearson", f"{r:.3f}"),
        ("R² (RQ)", f"{r2:.3f}"),
    ]
    print()
    for etichetta, valore in righe:
        print(f"{etichetta:<22}{valore:>12}")

    #Esito
    forza = classifica(abs(r), SOGLIE_R, OLTRE_R)
    quota = classifica(r2, SOGLIE_R2, OLTRE_R2)

    print("\n" + "-" * 60)
    print("ESITO")
    print("-" * 60)

    #Covarianza
    if abs(cov) < 1e-12:
        print("Covarianza = 0: nessuna tendenza comune tra X e Y.")
    elif cov > 0:
        print("Covarianza positiva: X e Y tendono a muoversi nello stesso verso.")
    else:
        print("Covarianza negativa: X e Y tendono a muoversi in versi opposti.")

    #Correlazione r di Pearson
    if forza == "trascurabile":
        print(f"r = {r:.4f}: correlazione lineare trascurabile.")
    else:
        verso = "positiva" if r > 0 else "negativa"
        print(f"r = {r:.4f}: correlazione {verso} {forza}.")

    #coefficiente R
    print(f"R² = {r2:.4f}: la relazione lineare con X spiega il {r2 * 100:.1f}% "
          f"della variabilità di Y (quota {quota}); "
          f"il restante {100 - r2 * 100:.1f}% dipende da altri fattori.")

    #conclusione
    if forza == "trascurabile":
        conclusione = "non emerge una relazione lineare apprezzabile tra X e Y."
    elif r > 0:
        conclusione = (f"emerge una relazione lineare {forza} e positiva: "
                       f"al crescere di X, Y cresce.")
    else:
        conclusione = (f"emerge una relazione lineare {forza} e negativa: "
                       f"al crescere di X, Y diminuisce.")
    print(f"\nCONCLUSIONE: {conclusione}")


if __name__ == "__main__":
    main()
