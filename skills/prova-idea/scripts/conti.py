#!/usr/bin/env python3
"""Conti di un'idea: margine per vendita, pareggio e recupero dell'investimento.

Solo libreria standard, niente rete, nessun file scritto. Esempio:
  python3 -I conti.py --prezzo 6,50 --costo-vendita 1,20 --spese-mensili 40 \
      --investimento 300 --vendite-mese 30 --stime vendite-mese
Codici d'uscita: 0 conti fatti, anche solo in parte; 2 numeri mancanti o impossibili.
"""
import argparse
import re
import sys
from decimal import Decimal, ROUND_HALF_UP
from fractions import Fraction
from math import ceil

TETTO = 10 ** 12

NUMERI = {
    "prezzo": "Prezzo di una vendita",
    "costo-vendita": "Costo di una vendita",
    "commissione-percento": "Commissione in percentuale",
    "commissione-fissa": "Commissione fissa",
    "spese-mensili": "Spese fisse al mese",
    "investimento": "Soldi spesi prima di partire",
    "vendite-mese": "Vendite previste al mese",
    "ore-mese": "Ore di lavoro al mese",
    "guadagno-voluto": "Guadagno che vuoi al mese",
    "iva": "IVA",
}
PERCENTUALI = {"commissione-percento", "iva"}
QUANTITA = {"vendite-mese", "ore-mese"}


class NumeroErrato(ValueError):
    pass


def leggi(testo):
    """Legge 6,50 e 6.50 allo stesso modo; rifiuta le scritture a doppio senso."""
    t = re.sub(r"[\s\u00a0\u202f€%']", "", testo)
    if not re.fullmatch(r"[+-]?[0-9][0-9.,]*", t):
        raise NumeroErrato(f"«{testo}» non è un numero. Scrivi per esempio 6,50")
    segno = -1 if t[0] == "-" else 1
    t = t.lstrip("+-")
    punti, virgole = t.count("."), t.count(",")
    if punti and virgole:
        dec = "." if t.rfind(".") > t.rfind(",") else ","
        mig = "," if dec == "." else "."
        intero, _, resto = t.rpartition(dec)
        if dec in intero or mig in resto or not resto or not migliaia(intero, mig):
            raise NumeroErrato(f"«{testo}» è scritto in modo non chiaro. Scrivi per esempio 1200,50")
        t = intero.replace(mig, "") + "." + resto
    elif punti + virgole > 1:
        sep = "." if punti else ","
        if not migliaia(t, sep):
            raise NumeroErrato(f"«{testo}» è scritto in modo non chiaro. Scrivi per esempio 1200,50")
        t = t.replace(sep, "")
    elif punti + virgole == 1:
        intero, _, resto = t.replace(",", ".").partition(".")
        if not resto:
            raise NumeroErrato(f"«{testo}» finisce con un separatore. Scrivi per esempio 6,50")
        if len(resto) == 3 and len(intero) <= 3 and intero.strip("0"):
            raise NumeroErrato(
                f"«{testo}» si può leggere in due modi. Scrivi {intero}{resto} se sono migliaia, "
                f"oppure {intero},{resto[:2]} se sono decimali"
            )
        t = intero + "." + resto
    valore = Fraction(t) * segno  # frazioni esatte: nessun errore di arrotondamento
    if abs(valore) > TETTO:
        raise NumeroErrato(f"«{testo}» è troppo grande per essere giusto")
    return valore


def migliaia(t, sep):
    gruppi = t.split(sep)
    return 1 <= len(gruppi[0]) <= 3 and all(len(g) == 3 for g in gruppi[1:])


def num(v, decimali=2):
    """Numero all'italiana: 1.234,50."""
    q = (Decimal(v.numerator) / v.denominator).quantize(Decimal(1).scaleb(-decimali), rounding=ROUND_HALF_UP)
    return f"{q:,.{decimali}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def quantita(v):
    return num(v, 0) if v.denominator == 1 else num(v)


def euro(v):
    return "meno di 0,01 €" if 0 < v < Fraction(1, 200) else num(v) + " €"


def quante(n):
    return "1 vendita" if n == 1 else f"{quantita(n)} vendite"


def mesi(n):
    if n == 1:
        return "1 mese"
    testo = f"{num(n, 0)} mesi"
    return f"{testo}, cioè circa {num(Fraction(n, 12), 1)} anni" if n > 18 else testo


class Lettore(argparse.ArgumentParser):
    def error(self, message):
        for inglese, italiano in (
            ("unrecognized arguments", "opzioni che non conosco"),
            ("expected one argument", "manca il numero dopo l'opzione"),
            ("not allowed with argument", "non si può usare insieme a"),
            ("ignored explicit argument", "non vuole nessun valore, ma c'è"),
            ("argument ", "opzione "),
        ):
            message = message.replace(inglese, italiano)
        self.exit(2, f"Errore: {message}\nPer l'elenco delle opzioni: --help\n")


def opzioni(argv):
    p = Lettore(
        prog="conti.py",
        allow_abbrev=False,
        add_help=False,
        usage="conti.py --prezzo N --costo-vendita N [altre opzioni]",
        description="Margine per vendita, vendite per coprire le spese, mesi per recuperare "
        "l'investimento. I numeri si scrivono 6,50 oppure 6.50.",
    )
    p._optionals.title = "opzioni"
    p.add_argument("-h", "--help", action="help", help="mostra questo elenco")
    aiuti = {
        "prezzo": "quanto paga il cliente per una vendita (o per un mese di abbonamento)",
        "costo-vendita": "quanto ti costa ogni vendita in più; 0 se non costa niente",
        "commissione-percento": "percentuale di chi incassa per te, sul prezzo pagato dal cliente",
        "commissione-fissa": "parte fissa della commissione per ogni vendita",
        "spese-mensili": "spese che paghi ogni mese anche senza vendere",
        "investimento": "soldi spesi una volta sola prima di partire",
        "vendite-mese": "vendite previste al mese; con un abbonamento, clienti che pagano ogni mese",
        "ore-mese": "ore che ci lavori ogni mese",
        "guadagno-voluto": "quanto deve restarti al mese, prima di tasse e contributi",
        "iva": "aliquota IVA in percentuale; con questa serve anche una delle due opzioni sotto",
    }
    for nome, aiuto in aiuti.items():
        p.add_argument("--" + nome, metavar="N", help=aiuto)
    g = p.add_mutually_exclusive_group()
    g.add_argument("--iva-inclusa", action="store_true", help="il prezzo comprende già l'IVA")
    g.add_argument("--iva-esclusa", action="store_true", help="l'IVA si aggiunge al prezzo")
    p.add_argument("--commissione-senza-iva", action="store_true",
                   help="la percentuale si calcola sul prezzo senza IVA, come fa l'App Store")
    p.add_argument("--stime", metavar="ELENCO", default="",
                   help="numeri che sono stime e non dati certi, separati da virgole: prezzo,vendite-mese")
    # Un numero negativo con la virgola (-5,50) sembrerebbe un'opzione: lo si attacca alla sua.
    uniti = []
    for a in argv:
        if re.fullmatch(r"-[0-9.,€]+", a) and uniti and re.fullmatch(r"--[a-z-]+", uniti[-1]):
            uniti[-1] += "=" + a
        else:
            uniti.append(a)
    return p.parse_args(uniti)


def controlla(a):
    """Restituisce i numeri letti, le stime e l'elenco degli errori."""
    v, errori = {}, []
    for nome in NUMERI:
        testo = getattr(a, nome.replace("-", "_"))
        if testo is None:
            v[nome] = None
            continue
        try:
            v[nome] = leggi(testo)
        except NumeroErrato as e:
            v[nome] = None
            errori.append(f"{NUMERI[nome]} (--{nome}): {e}.")
            continue
        if v[nome] < 0:
            errori.append(f"{NUMERI[nome]} (--{nome}): non può essere sotto zero.")
        elif nome == "prezzo" and v[nome] == 0:
            errori.append("Prezzo (--prezzo): con un prezzo di zero non ci sono conti da fare. "
                          "Se è gratis, indica chi paga e quanto.")
        elif nome in PERCENTUALI and v[nome] >= 100:
            errori.append(f"{NUMERI[nome]} (--{nome}): dev'essere sotto 100.")
        elif nome == "ore-mese" and v[nome] > 744:
            errori.append("Ore di lavoro al mese (--ore-mese): in un mese ci sono al massimo 744 ore.")
    if a.iva is not None and v["iva"] != 0 and not (a.iva_inclusa or a.iva_esclusa):
        errori.append("IVA: aggiungi --iva-inclusa se è già nel prezzo, --iva-esclusa se si aggiunge.")
    if a.iva is None and (a.iva_inclusa or a.iva_esclusa or a.commissione_senza_iva):
        errori.append("IVA: manca l'aliquota, per esempio --iva 22.")
    stime = {s.strip().lstrip("-") for s in a.stime.split(",") if s.strip()}
    for s in sorted(stime - set(NUMERI)):
        errori.append(f"Stime (--stime): «{s}» non è uno dei numeri. Sono: {', '.join(NUMERI)}.")
    for s in sorted(stime & set(NUMERI)):
        if getattr(a, s.replace("-", "_")) is None:
            errori.append(f"Stime (--stime): «{s}» è segnato come stima, ma il numero non c'è.")
    return v, stime, errori


def conti(v, stime, iva_esclusa, perc_netta=False):
    righe, mancano = [], []

    def titolo(t):
        righe.extend(["", t] if righe else [t])

    def riga(t):
        righe.append("- " + t)

    titolo("NUMERI USATI")
    for nome, etichetta in NUMERI.items():
        if v[nome] is None:
            continue
        if nome in PERCENTUALI:
            valore = quantita(v[nome]) + "%"
            if nome == "iva" and v[nome]:
                valore += " da aggiungere al prezzo" if iva_esclusa else " già compresa nel prezzo"
            if nome == "commissione-percento" and perc_netta:
                valore += " sul prezzo senza IVA"
        elif nome in QUANTITA:
            valore = quantita(v[nome])
        else:
            valore = euro(v[nome])
        riga(f"{etichetta}: {valore}{' (stima)' if nome in stime else ''}")

    if v["prezzo"] is None:
        mancano.append("il prezzo di una vendita (--prezzo)")
    if v["costo-vendita"] is None:
        mancano.append("il costo di una vendita (--costo-vendita), 0 se non costa niente")
    if v["spese-mensili"] is None:
        mancano.append("le spese fisse al mese (--spese-mensili), 0 se non ce ne sono")
    if v["investimento"] is None:
        mancano.append("i soldi spesi prima di partire (--investimento), 0 se non ce ne sono")
    if v["vendite-mese"] is None:
        mancano.append("quante vendite al mese prevedi (--vendite-mese)")

    fatto = v["prezzo"] is not None and v["costo-vendita"] is not None
    if fatto:
        calcola(v, iva_esclusa, perc_netta, titolo, riga)

    if mancano:
        titolo("NUMERI CHE MANCANO")
        for m in mancano:
            riga(m)

    titolo("DA SAPERE")
    if v["commissione-percento"] is None and v["commissione-fissa"] is None:
        riga("Le commissioni di chi incassa non sono state indicate, quindi non sono contate.")
    if v["iva"] is None:
        riga("L'IVA non è contata. Se la devi applicare, il margine vero è più basso.")
    elif v["iva"]:
        riga("L'IVA che incassi non è tua: è già tolta dal margine.")
    riga("Tasse e contributi non sono contati: chiedi a un commercialista.")
    if stime:
        riga("Alcuni numeri sono stime: il risultato vale quanto le stime.")
    else:
        riga("Nessun numero è segnato come stima: controlla che vengano tutti da dati veri.")
    return righe, fatto


def calcola(v, iva_esclusa, perc_netta, titolo, riga):
    prezzo, costo = v["prezzo"], v["costo-vendita"]
    perc = Fraction(v["commissione-percento"] or 0) / 100
    fissa = v["commissione-fissa"] or 0
    molt = 1 + Fraction(v["iva"] or 0) / 100
    pagato = prezzo * molt if iva_esclusa else prezzo
    netto = prezzo if iva_esclusa else prezzo / molt
    commissioni = (netto if perc_netta else pagato) * perc + fissa
    margine = netto - costo - commissioni

    titolo("OGNI VENDITA")
    riga(f"Il cliente paga: {euro(pagato)}")
    if pagato != netto:
        riga(f"IVA, che non è tua: {euro(pagato - netto)}")
    if commissioni:
        riga(f"Commissioni: {euro(commissioni)}")
    riga(f"Costo della vendita: {euro(costo)}")
    if margine > 0:
        riga(f"Ti resta: {euro(margine)} ({num(margine / netto * 100, 0)}% del prezzo"
             f"{' senza IVA' if pagato != netto else ''})")
    else:
        if margine == 0:
            riga("Ti resta: 0,00 €. Guadagni zero, quindi non copri nessuna spesa.")
        else:
            riga(f"Perdi: {euro(-margine)} a ogni vendita. Vendere di più peggiora il conto.")
        quota = 1 - perc * (1 if perc_netta else molt)
        if quota > 0:
            minimo = (costo + fissa) / quota
            if not iva_esclusa:
                minimo *= molt
            riga(f"Per guadagnare qualcosa, con questi costi il prezzo"
                 f"{' senza IVA' if iva_esclusa and molt != 1 else ''} deve superare "
                 f"{euro(Fraction(ceil(minimo * 100), 100))}")
        else:
            riga("Con queste commissioni e questa IVA nessun prezzo ti farebbe guadagnare")
        return

    spese, inv, vendite = v["spese-mensili"], v["investimento"], v["vendite-mese"]
    if spese is None:
        return

    titolo("OGNI MESE")
    if spese == 0:
        riga("Vendite per coprire le spese: nessuna, perché non hai indicato spese fisse")
    else:
        riga(f"Per coprire le spese servono: {quante(ceil(spese / margine))} al mese")
    if inv:
        riga("Per coprire le spese e recuperare l'investimento in 12 mesi servono: "
             f"{quante(ceil((spese + inv / 12) / margine))} al mese")
    voluto = v["guadagno-voluto"]
    if voluto:
        riga(f"Per guadagnare {euro(voluto)} al mese servono: {quante(ceil((spese + voluto) / margine))} al mese")
    if vendite is None:
        return

    def esito(n):
        r = margine * n - spese
        if r > 0:
            return f"restano {euro(r)} al mese", r
        return ("vai in pari, senza guadagno" if r == 0 else f"perdi {euro(-r)} al mese"), r

    testo, risultato = esito(vendite)
    riga(f"Con {quante(vendite)} al mese: {testo}")
    if vendite >= 2:
        meno = vendite // 2
        riga(f"Se ne fai circa la metà ({num(meno, 0)}): {esito(meno)[0]}")
    ore = v["ore-mese"]
    if ore and risultato > 0:
        riga(f"Per ogni ora di lavoro: {euro(risultato / ore)}, prima di tasse e contributi")

    if inv is None:
        return
    titolo("INVESTIMENTO")
    if inv == 0:
        riga("Non c'è niente da recuperare: l'investimento indicato è zero")
    elif risultato > 0:
        riga(f"Lo recuperi in {mesi(ceil(inv / risultato))}, se vendi così fin dal primo mese")
    else:
        riga("Con queste vendite non lo recuperi mai")


def main(argv=None):
    for flusso in (sys.stdout, sys.stderr):
        if hasattr(flusso, "reconfigure"):
            flusso.reconfigure(encoding="utf-8")
    a = opzioni(sys.argv[1:] if argv is None else argv)
    v, stime, errori = controlla(a)
    if not errori and all(n is None for n in v.values()):
        errori = ["non c'è nessun numero. Servono almeno --prezzo e --costo-vendita; elenco completo con --help."]
    if errori:
        print("Non posso fare i conti:", file=sys.stderr)
        for e in errori:
            print("- " + e, file=sys.stderr)
        return 2
    righe, fatto = conti(v, stime, a.iva_esclusa, a.commissione_senza_iva)
    print("\n".join(righe))
    return 0 if fatto else 2


if __name__ == "__main__":
    sys.exit(main())
