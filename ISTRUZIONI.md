# Uso automatico del catalogo di skill

Queste istruzioni valgono in ogni progetto. Il catalogo si trova in `__DIR__/SKILLS.md`.

1. Prima di creare, analizzare o pubblicare contenuti, e prima di ogni altro lavoro che una skill può migliorare, esegui `git -C "__DIR__" pull --ff-only -q && bash "__DIR__/install.sh"` e leggi il catalogo. Basta una volta per sessione. Se l'aggiornamento fallisce, dillo in una riga e usa la copia presente. Salta questo passaggio per domande semplici e normali modifiche al codice.
2. Dividi il lavoro in fasi e scegli per ogni fase la skill adatta. Esempio, video per Instagram: testi, video, audio, storie, pubblicazione.
3. Invoca le skill scelte senza aspettare che l'utente le nomini e digli in una riga quali usi. Ricava dalla richiesta e dal progetto i dati che le skill chiedono; se ne manca qualcuno indispensabile, chiedili tutti insieme.
4. Se manca una skill o un account collegato, dillo e usa un'alternativa adatta, se esiste. Altrimenti spiega che cosa serve e prosegui con le altre fasi.
5. Chiedi conferma prima di pubblicare online, inviare messaggi, spendere crediti o installare skill esterne, salvo indicazione diversa dell'utente.
6. Per aggiungere o cambiare skill nel catalogo segui `__DIR__/CLAUDE.md` e lavora in un clone separato di https://github.com/Smorbif/claude-skills, mai in `__DIR__`. La modifica vale negli altri progetti solo quando è nel ramo `main`: apri una pull request e di' all'utente che va unita. Se il push non riesce, dillo e consegna la modifica all'utente.
7. Le regole del progetto su cui stai lavorando hanno la precedenza su queste.
