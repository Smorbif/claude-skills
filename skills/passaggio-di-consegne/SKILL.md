---
name: passaggio-di-consegne
description: "Scrive o legge il riassunto che serve a continuare un lavoro in una nuova sessione: obiettivo, decisioni, stato controllato, tentativi falliti, prossimo passo. Usala quando l'utente dice «chiudo qui, continuo domani», «prepara il passaggio», «ti stai confondendo, ripartiamo», «riprendi da dove eravamo», o prima di passare dal cloud al computer. Non per un normale riepilogo in chat."
---

# Passaggio di consegne

Nelle sessioni lunghe restano in memoria errori e strade abbandonate, e il lavoro peggiora. Un file breve e controllato, letto da una sessione nuova, rende più di una chat infinita.

## Quando si chiude

1. **Controlla prima di scrivere.** La memoria della chat è spesso indietro rispetto ai file: guarda `git status`, gli ultimi commit, il ramo, la pull request aperta, l'esito degli ultimi test. Scrivi solo ciò che hai visto; il resto segnalo come «da controllare».
2. **Scegli il file.** Se il progetto ne ha già uno (`HANDOFF.md`, `handoff.md`, una sezione «stato attuale»), aggiorna quello. Altrimenti crea `HANDOFF.md` nella cartella principale.
3. **Scrivi al massimo una pagina**, con queste voci:
   - **Obiettivo**: che cosa vuole l'utente, con le sue parole.
   - **Decisioni prese**: comprese le cose che ha detto di non fare.
   - **Stato**: che cosa funziona ed è stato provato, che cosa è a metà, ramo e ultimo commit.
   - **File**: quelli su cui si sta lavorando, con il motivo.
   - **Tentativi falliti**: che cosa, perché non ha funzionato. È la parte che fa risparmiare più tempo.
   - **Prossimo passo**: uno solo, abbastanza preciso da partire subito.
   - **In attesa**: risposte dell'utente, lavori ancora in corso, scadenze.
4. **Mettilo al sicuro.** In una sessione cloud i file spariscono con la macchina: il riassunto va salvato nel repository con commit e push, secondo le regole del progetto. Se non puoi, incollalo in chat e dillo.
5. **Di' all'utente come ripartire**: aprire una sessione nuova sullo stesso ramo e scrivere «leggi HANDOFF.md e continua». Sul computer basta `/clear` e la stessa frase.

Nel file non vanno password, chiavi, email o dati di clienti. Se il repository è pubblico, avvisa che lo leggeranno tutti prima di salvarlo.

## Quando si riparte

1. Leggi il file, poi ricontrolla lo stato vero: nel frattempo qualcuno può aver cambiato ramo, file o pull request. Se qualcosa non torna, vale ciò che vedi, non ciò che è scritto.
2. Di' all'utente in due o tre righe dove siete e che cosa fai adesso, poi fallo. Non richiedere cose già decise e non riprovare i tentativi falliti senza un motivo nuovo.
3. Quando il lavoro è finito, aggiorna il file o proponi di toglierlo: un passaggio vecchio confonde la sessione dopo.
