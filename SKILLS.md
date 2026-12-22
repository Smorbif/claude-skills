# Catalogo delle skill

Skill divise per utilizzo, ognuna con il comando e una descrizione breve. Vengono dai 60 video elencati in [VIDEO.md](VIDEO.md), dove c'è l'esito di ognuno, e dalle skill già presenti nell'account. Le istruzioni su come applicarle sono in [ISTRUZIONI.md](ISTRUZIONI.md).

[Video](#video) · [Immagini e grafica](#immagini-e-grafica) · [Voce e musica](#voce-e-musica) · [Testi](#testi) · [Social e storie Instagram](#social-e-storie-instagram) · [Pubblicazione automatica](#pubblicazione-automatica) · [Inserzioni](#inserzioni) · [Idee e clienti](#idee-e-clienti) · [Siti e app: aspetto](#siti-e-app-aspetto) · [Siti e app: costruzione](#siti-e-app-costruzione) · [Sicurezza e lancio](#sicurezza-e-lancio) · [Organizzazione](#organizzazione)

**Origine**
- `repo`: si trova nella cartella `skills/`. Se non compare tra le skill della sessione, esegui `install.sh`; se ancora non compare, leggi e segui `skills/<nome>/SKILL.md` e, dove trovi `${CLAUDE_SKILL_DIR}`, metti il percorso di quella cartella.
- `account`: plugin, connettore o funzione dell'account Claude. Se non compare, l'utente lo attiva da [Plugins](https://claude.ai/customize/plugins) o [Connectors](https://claude.ai/customize/connectors) e apre una sessione nuova. Se la skill c'è ma il suo servizio non è collegato, per esempio Kling o Canva, l'utente apre quel plugin da [I tuoi plugin](https://claude.ai/customize/plugins/yours), lo collega alla voce «Connectors» e apre una sessione nuova.
- `esterna`: di altri autori, non installata. Chiedi conferma prima. Nel cloud l'utente la aggiunge da [Plugins](https://claude.ai/customize/plugins): «Add», «Add marketplace», il nome scritto nei requisiti, poi il plugin; alla fine apre una sessione nuova. Sul computer servono `/plugin marketplace add NOME` e poi `/plugin install PLUGIN`.
- `inclusa in Claude Code`: c'è già, non serve installare niente.
- `servizio`: sito o programma che non è una skill. Se c'è un comando lo usa Claude; altrimenti Claude prepara il testo e il resto lo fa l'utente.

**Prima di usare un connettore che può scrivere** (Buffer, Gmail, Google Calendar, HubSpot, Meta Ads, UptimeRobot) l'utente mette il freno:
- Apre il connettore da [Connectors](https://claude.ai/customize/connectors), scheda «Permissions», e mette su «Always ask» ogni strumento che pubblica, invia, attiva, modifica o cancella.
- Se «Always ask» non c'è, mette su «Blocked» gli strumenti che non servono. Gli altri restano su «Needs approval», ma solo in modalità «Manual», che si sceglie nella casella del messaggio su claude.ai e non c'è nelle sessioni cloud di Claude Code: in modalità «Auto» Claude può procedere senza chiedere.
- Quando Claude chiede il permesso sceglie «Allow once»: «Always allow» toglie il freno.
- In Google Calendar il freno serve anche per creare e cambiare eventi: gli invitati possono ricevere un'email.
- Nelle sessioni di Claude Code non è confermato che questi freni valgano. Lì chiedi sempre un sì prima di inviare, programmare, pubblicare, attivare, modificare o cancellare, e prima di creare eventi.

**Attività pianificate**, cioè lavori che partono da soli, per esempio ogni mattina. Serve un piano Claude a pagamento.
- Le crea l'utente su [claude.ai](https://claude.ai/scheduled-task): «New task», «Set up manually», modalità «Manual». Se la fa creare a Claude parte in «Auto»: va aperta e messa su «Manual».
- Poi la lancia una volta a mano. Per gli strumenti che leggono sceglie «Allow for all scheduled runs», altrimenti l'attività si ferma ad aspettare un sì.
- Non crearle da Claude Code: lì partono in automatico, con tutti i connettori accesi, e possono usare anche gli strumenti che scrivono.

**«In cloud va permesso»**: con la rete di partenza, «Limited», una sessione cloud non apre quel sito. L'utente lo aggiunge dal menu «⋯» accanto al titolo della sessione: «Edit environment», «Network access», un sito per riga in «Allowed domains», «Save changes». Se hai uno strumento per modificare l'ambiente, proponi tu il cambio e l'utente lo approva; gli indirizzi con l'asterisco li aggiunge lui dal menu. Con la rete «Full» non serve.

## Video

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/kling-ai:kling-ai-generate-video` | Genera video da testo o da immagini con Kling AI. | Reel, clip pubblicitarie, video prodotto | account | Account Kling AI collegato, consuma crediti. Per lavoro serve un piano a pagamento: quello gratuito lo vieta |
| `/remotion:remotion-create` | Crea video animati scrivendo codice e li esporta in MP4. | Testi e grafici animati, video in serie dallo stesso modello, montaggio con audio proprio | account | Plugin «Remotion» da attivare. Gratis fino a 3 persone in azienda, collaboratori compresi. Chiedi il file MP4, altrimenti si ferma all'anteprima. Usa solo effetti sonori con licenza libera. In cloud va permesso `remotion.media` |
| `/ui-demo` | Registra un video di un sito o di un'app web, con cursore visibile e sottotitoli. | Tutorial, presentazione di un'app, Reel che mostra come funziona | repo | App avviata in locale o in una copia di prova, con dati finti. Per i Reel chiedi un MP4 verticale 1080x1920 |
| `/watch-video:watch-video` | Guarda un video: estrae fotogrammi e trascrive l'audio. | Analizzare, riassumere o trascrivere un video | account | Vedi sotto |

**Per tutti i Reel**: formato 1080x1920. Lascia liberi da scritte il 14% in alto, il 35% in basso e il 6% ai lati, perché Instagram li copre con i suoi pulsanti e testi. Sono le misure che Meta consiglia per le inserzioni.

**Claude Motion**, nei piani Claude Team ed Enterprise, anima testi e grafica. L'utente preferisce altri strumenti: usalo solo se lo chiede.

**Per usare `/watch-video:watch-video`**
- Nelle sessioni cloud installa prima: `pip install yt-dlp faster-whisper Pillow imagehash 'av<17'`. Con la versione più recente di `av` la trascrizione si interrompe. In cloud vanno permessi `huggingface.co` e `*.hf.co`, da cui si scarica il modello che trascrive, più il sito del video e quello da cui arriva il file: per Instagram `www.instagram.com` e `*.cdninstagram.com`.
- Se il video è in italiano aggiungi `--lang it --whisper local`. Altrimenti lo trascrive come se fosse in inglese, senza segnalare errori.
- Se il sito rifiuta il download, come succede spesso con YouTube, chiedi il file del video.

## Immagini e grafica

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/kling-ai:kling-ai-generate-image` | Genera e modifica immagini con Kling AI. | Copertine, poster, foto prodotto | account | Account Kling AI collegato, consuma crediti. Per lavoro serve un piano a pagamento |
| `/small-business:canva-creator` | Trasforma un brief approvato in calendario, grafiche Canva e testi. | Campagna social con brief già approvato | account | Canva collegato, da Pro in su per compilare i modelli in automatico: la skill parla ancora di Enterprise, prova lo stesso. Con HubSpot programma post che escono da soli: chiedi conferma |
| «Fai la grafica con Design» | Prepara post, storie, locandine, annunci e bozze di schermate per siti e app, in una pagina che si può modificare. | Grafiche senza Canva, prima bozza di un sito o di un'app | account | Basta chiederlo; in Claude Code c'è anche `/design`. Consuma i limiti del piano. Per Instagram chiedi l'immagine PNG, 1080x1920 per le storie |
| Connettore SketchUp | Da testo, foto o planimetria crea un modello 3D da aprire in SketchUp. | Bozza 3D di una casa, una stanza o un arredo | account | Trimble ID: 30 modelli gratis, ma non per lavoro, poi abbonamento. Misure in metri. Solo bozze: per lavori veri serve un tecnico |

## Voce e musica

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| Connettore ElevenCreative | Crea voci in italiano da un testo, con ElevenLabs. Usa anche la tua voce, se prima la cloni sul loro sito. | Voce fuori campo per un lavoro importante | account | Piano Starter, 6 $ al mese: il gratuito vieta l'uso per lavoro. Consuma crediti, chiedi conferma. In cloud va permesso `elevenlabsusercontent.com` |
| `pocket-tts generate` | Crea una voce italiana da un testo, gratis e senza scheda grafica. | Bozze e voci a costo zero | servizio | [Pocket TTS](https://github.com/kyutai-labs/pocket-tts), da installare con `pip install pocket-tts --extra-index-url https://download.pytorch.org/whl/cpu`: senza la seconda parte può scaricare circa 3 GB. Usa `--language italian`: una sola voce italiana, giovanni. Per lavoro evita le voci cosette e jean. In cloud vanno permessi `huggingface.co`, `*.hf.co`, `download.pytorch.org`, `download-r2.pytorch.org` |
| [Speechma](https://speechma.com/) | Legge un testo ad alta voce, anche in italiano, gratis e senza account. | Voce breve, quando non si vuole installare niente | servizio | 2.000 caratteri per volta. Va usato a mano: i termini vietano l'uso automatico. Niente dati riservati |
| [Meta Sound Collection](https://www.facebook.com/sound/collection/) | Musica ed effetti sonori gratuiti di Meta, permessi anche per lavoro. | Sottofondo di Reel, storie e inserzioni | servizio | Accesso a Facebook, brani da scaricare a mano. Vale solo su Instagram e Facebook. Non caricare i brani in un repository |

**Contenuti creati con l'AI**: clona solo la voce dell'utente o di chi ha dato il consenso scritto. Per voci, immagini e video realistici attiva l'etichetta AI del social e scrivilo in didascalia: in Europa è obbligatorio e, senza etichetta, Instagram può smettere di consigliare il Reel.

## Testi

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/tre-versioni` | Scrive tre versioni di un testo corto, le giudica e dà la migliore già corretta. | Prima frase di un Reel, titolo, didascalia, slogan, oggetto di un'email | repo | Nessuno |
| `/marketing:draft-content` | Scrive bozze per social, blog, newsletter e landing page, adattate al canale. | Didascalie, post e testi promozionali singoli | account | Nessuno |
| `/marketing:brand-review` | Controlla un testo e propone correzioni: tono di voce, chiarezza, rischi legali. | Controllo prima di pubblicare | account | Nessuno; linee guida del brand facoltative |
| `/design:ux-copy` | Scrive e corregge pulsanti, messaggi di errore e schermate vuote. | Testi dentro un sito o un'app | account | Nessuno |

## Social e storie Instagram

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/small-business:social-content-engine` | Tiene il calendario dei post, scrive didascalie nel tono del proprietario e prepara grafiche Canva, anche per storie e copertine dei Reel. | Un mese di post, post singoli con grafica, gestione continuativa di un profilo | account | Nessuno; Canva per le grafiche, da Pro in su per compilare i modelli e adattarle alle storie in automatico: la skill parla ancora di Enterprise, prova lo stesso. Con HubSpot programma post che escono da soli: chiedi conferma |
| `/marketing:campaign-plan` | Prepara un piano con obiettivi, pubblico, messaggi, canali e calendario. | Lancio o promozione con un obiettivo e una scadenza | account | Nessuno |
| `/marketing:performance-report` | Legge i risultati e dice che cosa ha funzionato e che cosa cambiare. | Fine settimana o fine mese | account | Numeri da Buffer o da un file esportato |
| `/instagram-agent:ig-reel`, `ig-story`, `ig-carousel`, `ig-profile` e altre 9 | Scrivono copioni di Reel, sequenze di storie, caroselli, bio e risposte. Non pubblicano. | Copioni con tempi e testo a schermo, storie in sequenza | esterna | Marketplace `Jakeschincariol/instagram-agent-skill`, plugin `instagram-agent@instagram-agent-skill`. I voti sono tarati sull'inglese: ignorali. Mai commenti automatici sui post degli altri |

**Per usare `/small-business:social-content-engine`**
- Per imparare il tono può leggere la posta inviata: chiedi prima, oppure fatti dare qualche post già scritto.
- Nelle sessioni cloud salva calendario e profilo di voce nel repository del progetto, altrimenti si perdono. Se il repository è pubblico, togli email e dati personali.

## Pubblicazione automatica

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| Connettore Buffer | Programma e pubblica post, Reel, storie, TikTok e Short e legge i risultati. | Mandare online un contenuto già approvato | account | Gratis per 3 canali. Vedi sotto |
| `/short-video-distribution` | Controlla un video verticale finito e scrive testi diversi per Reel, TikTok e Short. | Lo stesso video su più social | esterna | Un solo file: [leggilo e seguilo](https://raw.githubusercontent.com/affaan-m/ECC/40de59afeb0e345d880c9847ee7e4abaf77a918e/skills/short-video-distribution/SKILL.md), è la versione controllata. Per pubblicare usa Buffer, non i servizi che nomina. Su Instagram massimo 5 hashtag e i margini scritti nella sezione [Video](#video) |
| [Attività pianificata di claude.ai](https://claude.ai/scheduled-task) | Di notte legge i numeri, cerca idee con le fonti e prepara testi da approvare la mattina. | Avere sempre idee pronte | account | Buffer in sola lettura. Leggi «Attività pianificate» in alto e, la prima volta, guarda quanto consuma |

**Per usare Buffer**
- Il piano gratuito ha 3 canali, 10 post in coda per canale e 1 Short al giorno su YouTube. Il profilo Instagram deve essere professionale.
- Prima l'utente mette il freno, descritto in alto, a `create_post`, `edit_post` e `delete_post`. Poi Claude salva sempre come bozza e programma solo dopo il sì. Se quegli strumenti sono su «Blocked» non si salva nemmeno la bozza: si può usare `create_idea`, che conserva l'idea e basta.
- Una storia con link, musica, testo o adesivi di Instagram non esce da sola: Buffer avvisa sul telefono e l'utente la pubblica a mano. Serve la sua app con le notifiche attive, altrimenti non esce niente. Se scritte e grafica sono già nell'immagine o nel video, può uscire da sola.
- Per caricare foto e video, massimo 100 MB a file, in cloud va permesso `uploads.buffer.com`. Chi ha collegato Buffer prima del 9 dicembre 2026 deve scollegarlo e ricollegarlo.

## Inserzioni

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/small-business:ad-manager` | Legge i risultati delle inserzioni, spiega i numeri, propone modifiche e tre testi alternativi. | Prima scelta per capire se le inserzioni rendono | account | File CSV esportato dalla piattaforma. Può anche applicare modifiche: chiedi conferma |
| Connettore Meta Ads | Legge spesa e risultati di Facebook e Instagram senza esportare file. È quello ufficiale di Meta. | Inserzioni attive su Meta | account | Connettore personalizzato `https://mcp.facebook.com/ads`. Prima l'utente mette su «Blocked» tutti gli strumenti che creano, attivano, modificano o cancellano: `ads_activate_entity` fa partire la spesa |
| `/paid-ads:ads` | Controlla inserzioni su Google, Meta e altre 10 piattaforme: sprechi, margini, testi, concorrenti. | Quando `/small-business:ad-manager` non basta | esterna | Marketplace `AgriciDaniel/claude-ads`, plugin `paid-ads@ai-marketing-hub-claude-ads`. File CSV. In inglese, porta 34 skill: accendila solo quando serve |

## Idee e clienti

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/prova-idea` | Mette alla prova un'idea: domande, ricerca con fonti, conti, accusa, difesa, giudizio e prove con persone vere. Anche in versione breve. | Prima di costruire un'app, lanciare un prodotto o spendere in pubblicità | repo | Nessun account. Salva i risultati solo in un repository privato |
| `/anthropic-skills:deep-research` | Ricerca approfondita sul web, con le fonti. | Mercato, concorrenti, confronti, regole | account | Nessun account. Avvia più copie di Claude insieme, quindi consuma di più |
| `/marketing:competitive-brief` | Confronta i concorrenti: messaggi, punti forti, spazi liberi. | Capire come distinguersi | account | Nomi dei concorrenti |
| `/design:user-research` | Prepara interviste e questionari per clienti veri. | Prima di costruire, per capire il problema | account | Nessuno |
| `/small-business:lead-finder` | Trova aziende simili ai clienti migliori e le mette in ordine. | Cercare nuovi clienti tra le imprese | account | L'elenco dei clienti che hai già, se ne hai, anche in CSV. Trova solo imprese: per vendere a privati usa `/marketing:campaign-plan`. In Italia per mandare proposte serve prima il consenso, anche con le aziende |
| `/founder-skill:founder-board`, `founder-consumer --quick`, `founder-cfo` e altre 8 | Consiglieri, clienti simulati, prezzi, margini, lancio e piano finale. | Piano completo, dopo `/prova-idea` | esterna | Marketplace `Jakeschincariol/founder-skill`, plugin `founder-skill@founder-skill`. In inglese, prezzi con il punto. I clienti sono simulati: conferma con persone vere. Senza `--quick`, `founder-consumer` avvia 100 sotto-agenti. Salva la cartella `founder/` solo in un repository privato |

## Siti e app: aspetto

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/frontend-design:frontend-design` | Guida la grafica di un sito: colori, caratteri e impaginazione su misura. | Prima di creare o rifare le pagine di un sito | account | Plugin «Frontend Design» di Anthropic da attivare |
| `/unslop` | Toglie l'aspetto «fatto dall'AI» da siti e app web, un passaggio alla volta. | Pagine già fatte che sembrano uguali a tante altre | repo | Fai un salvataggio prima: cambia molti file |
| `/web-design-guidelines` | Controlla il codice di un sito con circa 100 regole ed elenca i problemi con file e riga. | Pagine già fatte, prima di pubblicarle | repo | Solo siti web. Non guarda la pagina |
| `/expo-design-system` | Mette in ordine colori, spazi, caratteri e componenti di un'app Expo. | App per telefono, all'inizio e prima di pubblicarla | repo | Progetto Expo |
| `/expo-native-ui` | Spiega che cosa sembra giusto su iPhone e su Android. | Schermate di un'app Expo | repo | Progetto Expo |
| shadcn/ui | Aggiunge a un sito pulsanti, moduli, finestre e tabelle già pronti, con il codice che resta tuo. | Siti nuovi fatti con React e Tailwind | esterna | Nel repository del sito: `npx skills add shadcn/ui --skill shadcn -a claude-code --copy -y`. Parte da sola. In cloud va permesso `ui.shadcn.com`. Usa solo la raccolta ufficiale `@shadcn` |
| `/design:design-critique` | Giudica una schermata: chiarezza, ordine, coerenza. | Un parere prima di cambiare | account | Un'immagine o un link |
| `/design:accessibility-review` | Controlla se tutti riescono a usare la pagina: contrasti, tastiera, lettori di schermo. | Prima di pubblicare | account | Nessuno |

**Per tenere sempre lo stesso stile** scrivi nel progetto un file `DESIGN.md` con colori, caratteri e tono, e aggiungi al `CLAUDE.md` la riga `@DESIGN.md`: così Claude lo legge ogni volta.

Per vedere il risultato basta chiedere «apri il sito, fai le schermate su computer e telefono e dimmi che cosa non va»: nelle sessioni cloud il browser c'è già.

## Siti e app: costruzione

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/claude-code-setup:claude-automation-recommender` | Guarda un progetto e consiglia che cosa attivare in Claude Code, una o due cose per tipo. | All'inizio di un progetto | account | Plugin «Claude Code Setup» di Anthropic da attivare. Dà solo consigli |
| `/floorplan:floorplan` | Disegna una mappa interattiva dell'app e la spiega con parole semplici. | Capire o mostrare un'app fatta con l'AI | esterna | Marketplace `haydenschmitty/floorplan`, plugin `floorplan@floorplan`. In cloud chiedi il file HTML. Non è un controllo di sicurezza |
| `/ponytail:ponytail` | Fa scrivere a Claude meno codice, riusando quello che c'è. | Quando Claude fa più del richiesto | esterna | Marketplace `DietrichGebert/ponytail`, plugin `ponytail@ponytail`. Con la variabile `PONYTAIL_DEFAULT_MODE=off` non aggiunge le sue regole da sola: chiamala quando serve. Per spegnerla del tutto disattiva il plugin. Rileggi che cosa ha saltato |
| `/code-review` | Cerca errori nelle ultime modifiche al codice. | Prima di unire una modifica | inclusa in Claude Code | Nessuno |
| `/egm:egm-review-loop` | Fa leggere un piano a revisori che non hanno seguito la chat, finché non trovano più problemi. | Prima di costruire pagamenti, accessi, dati dei clienti | esterna | Marketplace `google/elephant-goldfish-model`, plugin `egm@egm`. La avvia solo l'utente. Consuma molto |
| `/arena-skill:arena --quick` | Fa gareggiare 16 copie di Claude sullo stesso compito. | Un testo o un errore che vale soldi, quando `/tre-versioni` non è bastata | esterna | Marketplace `Jakeschincariol/arena-skill`, plugin `arena-skill@arena-skill`. Prima prova con `--agents 4`, che avvia 19 sotto-agenti; con `--quick` sono 91, senza opzioni 595 |

## Sicurezza e lancio

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/controllo-prima-del-lancio` | Controlla app e sito prima della pubblicazione: sicurezza, regole di legge, costi nascosti. Dice che cosa blocca il lancio e come sistemarlo. | Prima di pubblicare, e quando cambiano registrazione, pagamenti o dati raccolti | repo | Nessun account. Non sostituisce un avvocato |
| `/security-review` | Cerca falle nelle ultime modifiche al codice. | A ogni modifica importante | inclusa in Claude Code | Nessuno |
| `/claude-security` | Una squadra di agenti cerca le falle in tutta l'app, le ricontrolla e prepara le correzioni. | Prima del primo lancio e dopo modifiche grosse | account | Plugin «Claude Security» di Anthropic da attivare, con un piano Claude a pagamento. Consuma molto: parti da `low` o da una cartella. Con il piano Pro, nel cloud, serve `"enableWorkflows": true` in `.claude/settings.json` del progetto |
| `/engineering:deploy-checklist` | Prepara la lista di controlli prima di mettere online una versione. | Ogni pubblicazione delicata | account | Nessuno |
| Connettore UptimeRobot | Controlla siti e app ogni 5 minuti e avvisa sul telefono se cadono. | Dopo il lancio | account | Account gratuito [UptimeRobot](https://uptimerobot.com). Connettore personalizzato `https://mcp.uptimerobot.com/mcp`: all'accesso scegli «read-only», altrimenti Claude può anche fermare o cancellare i controlli |

## Organizzazione

| Comando | Bio | Quando usarla | Origine | Requisiti |
|---|---|---|---|---|
| `/passaggio-di-consegne` | Scrive o legge il riassunto per continuare un lavoro in una sessione nuova. | Prima di chiudere, o quando la chat è lunga e Claude si confonde | repo | Nessuno |
| `/anthropic-skills:morning` | Prepara il resoconto del mattino: impegni, email importanti, cose da fare. | A mano, o ogni mattina con un'attività pianificata | account | Gmail e Google Calendar in sola lettura: su «Blocked» tutto ciò che invia, risponde, inoltra, cestina o cambia eventi. Per averlo ogni mattina segui «Attività pianificate» in alto: non farla creare alla skill |
| `/small-business:inbox-manager` | Mette in ordine la posta e scrive le bozze di risposta. | Posta arretrata, email dei clienti | account | Gmail collegato, con il freno all'invio: le bozze le manda l'utente. Meglio su claude.ai: anche lì Claude può inviare, ma il freno funziona. In Claude Code non è confermato |
| `/anthropic-skills:skill-creator` | Crea, corregge e prova una skill nuova. | Un lavoro che si ripete sempre uguale | account | Nessuno |

**Per fare domande a tanti documenti**, da circa 80.000 parole in su, l'utente li carica in un repository privato, apre lì una sessione e incolla: «Crea un archivio di appunti. `raw/`: i documenti originali, da non modificare. `wiki/`: pagine corte per argomento, dove ogni frase indica il documento da cui viene. `wiki/index.md`: l'elenco delle pagine, una riga ciascuna. `wiki/log.md`: che cosa hai aggiunto e quando. Se due documenti si contraddicono scrivilo, senza scegliere da solo. Aggiungi al `CLAUDE.md`: per le domande su questi temi leggi prima `wiki/index.md`. Comincia da questi documenti: …». Con meno testo basta descrivere i file nel `CLAUDE.md`. È il metodo del video 57.

## Skill ricavate dai video

Provenienza di ciò che viene dai video, a volte come alternativa a ciò che mostravano. Le skill che erano già nell'account non sono ripetute qui. Le skill `repo` di altri autori sono state lette per intero prima di essere copiate: nella loro cartella ci sono la licenza e che cosa è cambiato.

| Skill | Video | Fonte | Licenza | Verificata il |
|---|---|---|---|---|
| `/controllo-prima-del-lancio` | 2, 4, 5, 7, 20, 22, 33, 47 | Scritta per questo catalogo; le fonti sono nei suoi file | — | 22/12/2026 |
| `/prova-idea` | 24, 40, 46, 53 | Scritta per questo catalogo; le fonti sono nei suoi file | — | 22/12/2026 |
| `/tre-versioni` | 35 | Scritta per questo catalogo | — | 22/12/2026 |
| `/passaggio-di-consegne` | 56 | Scritta per questo catalogo | — | 22/12/2026 |
| `/unslop` | 13, 14 | [heydamir/unslop](https://github.com/heydamir/unslop) | CC BY 4.0 | 22/12/2026 |
| `/ui-demo` | 20, 22, 33 | [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/main/skills/ui-demo/SKILL.md) | MIT | 22/12/2026 |
| `/web-design-guidelines` | 51 | [vercel-labs/web-interface-guidelines](https://github.com/vercel-labs/web-interface-guidelines) | MIT | 22/12/2026 |
| `/expo-design-system`, `/expo-native-ui` | 51, per le app | [expo/skills](https://github.com/expo/skills) | MIT | 22/12/2026 |
| Frontend Design | 51, 60 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/frontend-design) | Apache 2.0 | 22/12/2026 |
| Claude Code Setup | 14, 45 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-code-setup) | Apache 2.0 | 22/12/2026 |
| Claude Security | 6, 26, 39, 43 | [Guida di Anthropic](https://code.claude.com/docs/en/claude-security) | Proprietaria: non copiare i file | 22/12/2026 |
| Remotion | 1, 17, 28 | [remotion-dev/claude-code-plugin](https://github.com/remotion-dev/claude-code-plugin) | Propria, gratis fino a 3 persone | 22/12/2026 |
| shadcn/ui | 60 | [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | MIT | 22/12/2026 |
| Ponytail | 14, 45 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail) | MIT | 22/12/2026 |
| Elephant-Goldfish (`/egm:`) | 14 | [google/elephant-goldfish-model](https://github.com/google/elephant-goldfish-model) | Apache 2.0 | 22/12/2026 |
| Floorplan | 37 | [haydenschmitty/floorplan](https://github.com/haydenschmitty/floorplan) | MIT | 22/12/2026 |
| Arena | 35 | [Jakeschincariol/arena-skill](https://github.com/Jakeschincariol/arena-skill) | MIT | 22/12/2026 |
| Founder | 24, 46 | [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | MIT | 22/12/2026 |
| Instagram (`/instagram-agent:`) | 15 | [Jakeschincariol/instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill) | MIT | 22/12/2026 |
| `/short-video-distribution` | 20, 22, 33 | [affaan-m/ECC](https://github.com/affaan-m/ECC/blob/main/skills/short-video-distribution/SKILL.md) | MIT | 22/12/2026 |
| `/paid-ads:ads` | 23 | [AgriciDaniel/claude-ads](https://github.com/AgriciDaniel/claude-ads) | MIT | 22/12/2026 |
| Connettore Meta Ads | 21, 58, 59 | [Guida di Meta](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview) | Servizio online | 22/12/2026 |
| Connettore Buffer | 17, 42, 59 | [Plugin ufficiale](https://claude.com/marketplace/plugins/buffer) | Servizio online | 22/12/2026 |
| Connettore SketchUp | 18 | [Plugin ufficiale](https://claude.com/marketplace/plugins/sketchup) | Servizio online | 22/12/2026 |
| Connettore ElevenCreative | 41, 48, 59 | [Guida di ElevenLabs](https://elevenlabs.io/docs/eleven-creative/mcp) | Servizio online | 22/12/2026 |
| Connettore UptimeRobot | 34 | [Guida di UptimeRobot](https://uptimerobot.com/mcp/) | Servizio online | 22/12/2026 |
| Pocket TTS | 41 | [kyutai-labs/pocket-tts](https://github.com/kyutai-labs/pocket-tts) | MIT il programma, CC BY 4.0 il modello | 22/12/2026 |
| Speechma | 48 | [speechma.com](https://speechma.com/) | Servizio online | 22/12/2026 |
| Meta Sound Collection | 48 | [facebook.com/sound/collection](https://www.facebook.com/sound/collection/) | Di Meta: solo su Instagram e Facebook | 22/12/2026 |
