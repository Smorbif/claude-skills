---
name: passaggio-di-consegne
description: "Scrive o legge il riassunto che serve a continuare un lavoro in una nuova sessione: obiettivo, decisioni, stato controllato, tentativi falliti, prossimo passo. Usala quando l'utente dice «chiudo qui, continuo domani», «prepara il passaggio», «ti stai confondendo, ripartiamo», «riprendi da dove eravamo», o prima di passare dal cloud al computer. Non per un normale riepilogo in chat."
---

# Passaggio di consegne

Nelle sessioni lunghe restano in memoria errori e strade abbandonate, e il lavoro peggiora. Un file breve e controllato, letto da una sessione nuova, rende più di una chat infinita.

## Quando si chiude

1. **Controlla prima di scrivere.** La memoria della chat è spesso indietro rispetto ai file: guarda `git status` e `git diff`, gli ultimi commit, il ramo e la pull request aperta, poi rilancia i test, senza fidarti dell'esito che ricordi. Nello stato scrivi solo ciò che hai visto e segnala il resto come «da controllare». Decisioni e tentativi falliti riportali dalla chat, dicendo che vengono da lì.
2. **Scegli il file.** Se il progetto ne ha già uno (`HANDOFF.md`, `handoff.md`, una sezione «stato attuale»), aggiorna quello. Altrimenti crea `HANDOFF.md` nella cartella principale.
3. **Scrivi al massimo una pagina**, con queste voci:
   - **Obiettivo**: che cosa vuole l'utente, con le sue parole.
   - **Decisioni prese**: comprese le cose che ha detto di non fare.
   - **Stato**: che cosa funziona ed è stato provato, che cosa è a metà, ramo e ultimo commit prima di questo file.
   - **File**: quelli su cui si sta lavorando, con il motivo.
   - **Tentativi falliti**: che cosa, perché non ha funzionato. È la parte che fa risparmiare più tempo.
   - **Prossimo passo**: uno solo, abbastanza preciso da partire subito.
   - **In attesa**: risposte dell'utente, lavori ancora in corso, scadenze.
4. **Mettilo al sicuro.** In una sessione cloud i file spariscono con la macchina: salva nel repository, con commit e push e secondo le regole del progetto, il riassunto e, in un commit a parte, anche il lavoro a metà. Se non puoi, incolla il riassunto in chat e di' che cosa andrà perso.
5. **Di' all'utente che cosa non torna e come ripartire.** Se il controllo ha smentito qualcosa detto in chat, comincia da lì. Poi spiega solo il suo caso:
   - **Su claude.ai/code**, da qualunque computer: sessione nuova sullo stesso ramo e «leggi HANDOFF.md e continua». Non c'è niente da scaricare.
   - **Con Claude Code installato su un altro computer**: lì deve esserci il progetto, la prima volta con `git clone INDIRIZZO`. Nella sua cartella: `git fetch`, `git switch RAMO`, `git pull`, poi Claude Code e la stessa frase. Se arriva dal cloud e vuole anche la chat, al posto di tutto questo basta scrivere nel terminale, nella cartella del progetto, `claude --teleport`.
   - **Sullo stesso computer**: `/clear` e la stessa frase.

Nel file non vanno password, chiavi, email o dati di clienti. Se il repository è pubblico, avvisa che lo leggeranno tutti prima di salvarlo.

## Quando si riparte

1. Leggi il file, poi ricontrolla lo stato vero: nel frattempo qualcuno può aver cambiato ramo, file o pull request. Se qualcosa non torna, vale ciò che vedi, non ciò che è scritto.
2. Di' all'utente in due o tre righe dove siete e che cosa fai adesso, poi fallo. Non richiedere cose già decise e non riprovare i tentativi falliti senza un motivo nuovo.
3. Quando il lavoro è finito, e comunque prima di unire la pull request, aggiorna il file o, se l'hai creato tu, proponi di toglierlo: un passaggio vecchio confonde la sessione dopo.
