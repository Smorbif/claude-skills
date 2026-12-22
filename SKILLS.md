# Catalogo delle skill

Skill divise per utilizzo. Le istruzioni su come applicarle sono in [ISTRUZIONI.md](ISTRUZIONI.md).

**Origine**
- `account`: arriva dai plugin attivi sull'account Claude. Se non compare tra le skill della sessione, va attivata lì.
- `repo`: si trova nella cartella `skills/`. Se non compare tra le skill della sessione, esegui `install.sh`; se ancora non compare, leggi e segui `skills/<nome>/SKILL.md`.
- `esterna`: se non compare tra le skill della sessione, chiedi conferma e installala con il comando scritto nei requisiti.

## Video

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/kling-ai:kling-ai-generate-video` | Genera video da testo o da immagini con Kling AI. | Reel, clip pubblicitarie, video prodotto | account | Account Kling AI collegato, consuma crediti |
| `/watch-video:watch-video` | Guarda un video: estrae fotogrammi e trascrive l'audio. | Analizzare, riassumere o trascrivere un video | account | Vedi sotto |

**Per usare `/watch-video:watch-video`**
- Nelle sessioni cloud installa prima: `pip install yt-dlp faster-whisper Pillow imagehash 'av<17'`. Con la versione più recente di `av` la trascrizione si interrompe.
- Se il video è in italiano aggiungi `--lang it --whisper local`. Altrimenti lo trascrive come se fosse in inglese, senza segnalare errori.
- Se il sito rifiuta il download, come succede spesso con YouTube, chiedi il file del video.

## Immagini e grafica

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/kling-ai:kling-ai-generate-image` | Genera e modifica immagini con Kling AI. | Copertine, poster, foto prodotto | account | Account Kling AI collegato, consuma crediti |
| `/small-business:canva-creator` | Trasforma un brief approvato in calendario, grafiche Canva e testi. | Campagna social con brief già approvato | account | Canva collegato, da Pro in su per compilare i modelli in automatico. Con HubSpot programma post che escono da soli: chiedi conferma |

## Audio

_Ancora nessuna skill._

## Copywriting

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/marketing:draft-content` | Scrive bozze per social, blog, newsletter e landing page, adattate al canale. | Didascalie, post e testi promozionali singoli | account | Nessuno |
| `/marketing:brand-review` | Controlla un testo e propone correzioni: tono di voce, chiarezza, rischi legali. | Controllo prima di pubblicare | account | Nessuno; linee guida del brand facoltative |

## Social e storie Instagram

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/small-business:social-content-engine` | Tiene il calendario dei post, scrive didascalie nel tono del proprietario e prepara grafiche Canva, anche per storie e copertine dei Reel. | Un mese di post, post singoli con grafica, gestione continuativa di un profilo | account | Nessuno; Canva per le grafiche, da Pro in su per compilare i modelli e adattarle alle storie in automatico. Con HubSpot programma post che escono da soli: chiedi conferma |
| `/marketing:campaign-plan` | Prepara un piano con obiettivi, pubblico, messaggi, canali e calendario. | Lancio o promozione con un obiettivo e una scadenza | account | Nessuno |

**Per usare `/small-business:social-content-engine`**
- Per imparare il tono può leggere la posta inviata: chiedi prima, oppure fatti dare qualche post già scritto.
- Nelle sessioni cloud salva calendario e profilo di voce nel repository del progetto, altrimenti si perdono. Se il repository è pubblico, togli email e dati personali.

## Pubblicazione automatica

_Ancora nessuna skill._

## Skill ricavate dai video

Ogni skill trovata nei video viene aggiunta alla categoria giusta e riportata qui con la sua provenienza.

| Skill | Video | Fonte ufficiale | Licenza | Verificata il |
|---|---|---|---|---|
