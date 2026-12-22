# Catalogo delle skill

Skill divise per utilizzo. Le istruzioni su come applicarle sono in [ISTRUZIONI.md](ISTRUZIONI.md).

**Origine**
- `account`: arriva dai plugin attivi sull'account Claude. Se non compare tra le skill della sessione, va attivata lì.
- `repo`: si trova nella cartella `skills/` e la installa `install.sh`.
- `esterna`: va installata con il comando indicato nella voce.

## Video

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/kling-ai:kling-ai-generate-video` | Genera video da testo o da immagini con Kling AI. | Reel, clip pubblicitarie, video prodotto | account | Account Kling AI collegato, consuma crediti |
| `/watch-video:watch-video` | Guarda un video: estrae fotogrammi e trascrive l'audio. | Analizzare, riassumere o trascrivere un video | account | ffmpeg, yt-dlp, faster-whisper |

## Immagini e grafica

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/kling-ai:kling-ai-generate-image` | Genera e modifica immagini con Kling AI. | Copertine, poster, foto prodotto | account | Account Kling AI collegato, consuma crediti |
| `/small-business:canva-creator` | Trasforma un brief approvato in calendario, grafiche Canva e testi. | Grafiche per una campagna social | account | Canva collegato |

## Audio

_Ancora nessuna skill._

## Copywriting

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/marketing:draft-content` | Scrive bozze per social, blog, newsletter e landing page, adattate al canale. | Didascalie, post, testi promozionali | account | Nessuno |
| `/marketing:brand-review` | Confronta un testo con tono di voce e linee guida del brand. | Controllo prima di pubblicare | account | Linee guida del brand |

## Social e storie Instagram

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/small-business:social-content-engine` | Tiene un calendario editoriale, impara il tono di voce e prepara grafiche con Canva. | Gestione continuativa di un profilo | account | Canva per le grafiche |
| `/marketing:campaign-plan` | Prepara un piano con obiettivi, pubblico, messaggi, canali e calendario. | Prima di una serie di contenuti o di un lancio | account | Nessuno |

## Pubblicazione automatica

_Ancora nessuna skill._

## Skill ricavate dai video

Ogni skill trovata nei video viene aggiunta alla categoria giusta e riportata qui con la sua provenienza.

| Skill | Video | Fonte ufficiale | Licenza | Verificata il |
|---|---|---|---|---|
