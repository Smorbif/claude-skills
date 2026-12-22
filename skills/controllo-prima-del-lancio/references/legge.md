# Regole di legge per Italia ed Europa

Verificate alla fonte il 22/12/2026. Le leggi cambiano: prima di segnalare una mancanza riapri il testo ufficiale. Non è un parere legale: serve a trovare che cosa manca e a sapere quando chiamare un professionista.

**[blocca]** vuol dire che, se la regola si applica e manca del tutto, di norma va sistemata prima del lancio.

Per i testi del Codice del consumo (d.lgs. 206/2005) l'indirizzo è sempre `https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-09-06;206~artNUMERO`, per esempio `~art51` o `~art54bis`. Per il Codice privacy (d.lgs. 196/2003): `https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2003-06-30;196~artNUMERO`. Il GDPR è in https://eur-lex.europa.eu/eli/reg/2016/679/oj.

Indice: L1 chi sei, L2 privacy, L3 cookie e tracciamento, L4 caratteri da altri server, L5 età, L6 messaggi promozionali, L7 cancellazione e conservazione, L8 fornitori e violazioni, L9 vendita, L10 rinnovi, L11 frasi e numeri veri, L12 licenze, L13 accessibilità, L14 contenuti degli utenti, L15 AI, L16 app scaricabili. In fondo: multe, Stati Uniti, a chi chiedere.

## Per quasi tutti

### L1. Chi gestisce il sito [blocca se è un'attività]
- **Che cosa serve**: nome o ragione sociale, sede, email, iscrizione al registro imprese se c'è, partita IVA. La partita IVA va nella home page. Srl e Spa aggiungono capitale versato ed eventuale socio unico.
- **Verifica**: guarda il piè di pagina e la home vera, non solo la pagina dei contatti. Controlla che non siano dati di esempio: numeri in fila, telefoni di zeri, indirizzi `.example`. La partita IVA ha una cifra di controllo; nel dubbio chiedi, non dichiararla falsa.
- **Salta se**: è un sito personale che non fa attività economica. Pubblicità e link con commissione possono cambiare le cose: chiedi al commercialista.
- **Errore tipico**: solo un modulo di contatto, senza un nome.
- **Fonte**: d.lgs. 70/2003 art. 7, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2003-04-09;70~art7; DPR 633/1972 art. 35, sostituito dal 1/1/2027 dall'art. 68 del nuovo Testo unico IVA con la stessa regola; Codice civile art. 2250.

### L2. Informativa sulla privacy [blocca se manca o descrive un altro servizio]
- **Che cosa serve**: prima o mentre si danno i dati, la persona legge chi li usa e come contattarlo, per quale motivo e con quale base di legge, a quali aziende vanno, se escono dall'Unione europea, per quanto restano, quali diritti ha.
- **Verifica**: fai l'elenco dei dati raccolti davvero (moduli, tabelle, registrazioni, statistiche) e dei fornitori (`package.json`, nomi delle variabili d'ambiente, indirizzi chiamati). Confrontalo con il testo. Ogni fornitore usato e non nominato è una mancanza; ogni cosa promessa e non fatta pure. In un testo per il resto corretto vanno in «presto», da correggere possibilmente prima di pubblicare. Il link deve esserci nel piè di pagina, accanto ai moduli e nell'app.
- **Salta se**: non si tratta nessun dato personale. È raro: bastano un account, un modulo o gli indirizzi IP nei registri.
- **Errore tipico**: testo copiato da un altro sito, che nomina servizi mai usati.
- **Fonte**: GDPR artt. 12 e 13.

### L3. Cookie, statistiche e registrazione delle visite [blocca se parte un tracciamento senza consenso]
- **Che cosa serve**: prima del sì non parte niente che non sia tecnico. Accettare, continuare senza (anche con la X) e scegliere hanno la stessa evidenza. Si può cambiare idea dal piè di pagina.
- **Verifica**: `grep -rniE "googletagmanager|google-analytics|gtag\(|fbevents|fbq\(|analytics\.tiktok|@next/third-parties" . $ESCLUDI`, poi guarda se partono solo dopo il consenso. Un nome che compare solo nella Content-Security-Policy non prova che lo strumento parta: cerca dove viene caricato. Per chi registra le visite: `grep -rniE "session_recording|sessionreplay|replayIntegration|hotjar|clarity\.ms|logrocket|fullstory" . $ESCLUDI`. Se hai un browser, apri il sito in finestra pulita e guarda cookie e richieste prima e dopo il rifiuto.
- **Non serve il banner se**: ci sono solo strumenti tecnici, per esempio la sessione di accesso; basta scriverlo nell'informativa. Le statistiche contano come tecniche solo se riguardano un solo sito, danno dati aggregati e mascherano l'IP.
- **Registrazione delle visite**: solo dopo il consenso, con campi, testi e chat oscurati e video tenuti poco. Le linee guida francesi dell'ottobre 2026 lo chiedono; in Italia non sono vincolanti, ma sono un buon modello. Vale anche nelle app.
- **Errore tipico**: il banner c'è, ma gli strumenti partono prima della scelta. Conta il blocco, non la finestra. Dopo un rifiuto non si richiede per almeno 6 mesi.
- **Fonte**: Codice privacy art. 122; linee guida del Garante, https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/9677876.

### L4. Caratteri e altri file presi da server altrui
- **Che cosa serve**: i caratteri stanno sul proprio sito, così l'indirizzo IP dei visitatori non va a Google senza motivo.
- **Verifica**: `grep -rnE "fonts\.(googleapis|gstatic)\.com" . $ESCLUDI`.
- **Falso allarme**: `next/font` copia i caratteri durante la build e il browser non chiama Google; `@expo-google-fonts` li mette dentro l'app.
- **Peso**: «da sistemare presto», è una correzione facile. Nel 2022 un tribunale di Monaco di Baviera ha riconosciuto 100 euro a una persona, non a ogni visitatore. La Corte UE deve ancora decidere (causa C-654/25). Non sono state trovate decisioni del Garante italiano.
- **Fonte**: https://nextjs.org/docs/app/api-reference/components/font

### L5. Età degli utenti [blocca se è un servizio per minori o con chat e profili aperti a loro]
- **Che cosa serve**: un'età minima scritta e coerente con ciò che l'app fa. Sotto i 14 anni il consenso all'uso dei dati lo dà chi ha la responsabilità genitoriale; lo stesso vale per usare funzioni AI.
- **Verifica**: cerca la data di nascita o la dichiarazione di età nella registrazione, e che cosa succede a chi è troppo giovane. Se si chiede l'età, la domanda non deve suggerire la risposta.
- **In arrivo**: una legge uscita in Gazzetta il 21/12/2026 permette di aprire da soli un profilo su social e piattaforme video solo dai 15 anni; a 13 e 14 con un account collegato a un genitore. Non è ancora efficace: aspetta una procedura europea. Non è chiaro se una piccola app con chat o profili conti come social: domanda per un avvocato.
- **Salta se**: sito vetrina senza account né dati raccolti.
- **Fonte**: Codice privacy art. 2-quinquies (`~art2quinquies`); L. 132/2025 art. 4, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:2025-09-23;132~art4; D.L. 190/2026 art. 7-bis, aggiunto dalla L. 234/2026, https://www.gazzettaufficiale.it/eli/gu/2026/12/21/296/sg/pdf.

### L6. Email, SMS e messaggi promozionali [blocca se partono senza consenso]
- **Che cosa serve**: un consenso dato prima, con una casella a parte, vuota e facoltativa. Si conservano data e testo accettato. In ogni messaggio: chi scrive e un modo facile e gratuito per dire basta, che ferma davvero gli invii.
- **Verifica**: registrati in prova senza spuntare la casella: deve funzionare. Nel database cerca consenso, data, versione del testo e revoca. Nel codice guarda se l'invio esclude chi ha detto no. Se la newsletter parte dal pannello di un fornitore, cerca che cosa aggiorna quell'elenco quando una persona revoca il consenso o cancella l'account; se non c'è niente, chiedi come viene preparato.
- **Unica eccezione**: email ai propri clienti su prodotti simili, se sono stati avvisati e possono rifiutare. Vale solo per l'email: per SMS e WhatsApp serve sempre il consenso.
- **Salta se**: si mandano solo messaggi di servizio, come conferme d'ordine e codici. Se contengono promozioni, la regola torna a valere.
- **Errore tipico**: scrivere a indirizzi trovati online. Serve il consenso anche per `info@azienda` e per la PEC, e averli letti in pubblico non vale come consenso.
- **Aperture delle email**: misurarle persona per persona richiede il consenso; il termine per adeguarsi era il 29/10/2026. Guarda se il servizio di invio le misura di serie.
- **Fonte**: Codice privacy art. 130; GDPR art. 7; Garante sui pixel nelle email, https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/10241943.

### L7. Copia, cancellazione e durata dei dati
- **Che cosa serve**: una persona può avere copia dei suoi dati o farli cancellare, gratis e con risposta entro un mese (altri due nei casi complessi). Ogni tipo di dato ha una durata scritta e poi viene cancellato davvero.
- **Verifica**: cerca la funzione o il contatto e segui il codice: spariscono anche file, elenchi email e dati presso i fornitori? Cerca una pulizia automatica e confronta le durate con l'informativa.
- **Se è un'app con account [blocca negli store]**: Apple vuole la cancellazione dell'account dentro l'app; Google Play la vuole nell'app e anche su una pagina web. È una regola degli store, non di legge.
- **Eccezioni**: si tiene ciò che la legge obbliga a tenere, come fatture e scritture contabili (10 anni), o che serve per difendersi in giudizio.
- **Fonte**: GDPR artt. 5, 12, 15 e 17; Codice civile art. 2220; https://developer.apple.com/app-store/review/guidelines/ (5.1.1); https://support.google.com/googleplay/android-developer/answer/13327111?hl=it.

### L8. Fornitori, elenco dei trattamenti e violazioni
- **Che cosa serve**: un contratto sui dati con ogni azienda che li tratta per te; garanzie se i dati escono dall'Unione europea; un elenco interno di che cosa si fa con i dati; un piano per quando qualcosa va storto.
- **Verifica**: prendi i fornitori trovati in L2 e per ognuno cerca il contratto («data processing agreement») e se il tuo piano è compreso. Quello di Supabase fa parte dei suoi termini. Quello di Vercel è scritto per i piani Pro ed Enterprise e non nomina il piano gratuito.
- **Fornitori negli Stati Uniti**: guarda se l'azienda è iscritta al Data Privacy Framework o quali altre garanzie offre.
- **Elenco dei trattamenti**: l'esenzione sotto i 250 dipendenti cade se i dati si trattano in modo non occasionale, quindi un'app con account di solito ne ha bisogno. È stata firmata una soglia di 1.000 dipendenti, ma al 22/12/2026 non risulta pubblicata: ricontrolla in https://oeil.europarl.europa.eu/oeil/en/procedure-file?reference=2025/0130(COD).
- **Se i dati finiscono in mani sbagliate**: avviso al Garante entro 72 ore da quando lo si scopre, salvo rischio improbabile; anche alle persone se il rischio è alto. Ogni episodio va annotato.
- **Fonte**: GDPR artt. 28, 30, 32-34, 44-46; https://vercel.com/legal/dpa; https://supabase.com/legal/dpa.

## Se si vende

### L9. Vendita online a consumatori [blocca]
- **Prima dell'ordine**: caratteristiche, prezzo totale con tasse e spese, durata, recesso, chi vende. Condizioni che il cliente può salvare. Promemoria della garanzia legale; per i beni fisici, dal 27/9/2026, con l'avviso ufficiale uguale in tutta l'Unione.
- **Pulsante finale**: «ordine con obbligo di pagare» o altre parole che dicano senza dubbi che si paga; «Conferma» da solo non lo dice. Se il pulsante non lo dice, il cliente non è vincolato.
- **Recesso**: 14 giorni. Se non lo si comunica, il termine si allunga di 12 mesi. Dal 19/6/2026 serve anche una funzione online ben visibile, «recedere dal contratto qui», poi un secondo comando «conferma recesso» e una ricevuta con contenuto, data e ora.
- **Contenuti digitali**: il recesso si perde solo se la fornitura è iniziata, il cliente ha dato il consenso espresso, ha riconosciuto di perderlo e ha ricevuto la conferma.
- **Dopo l'ordine**: una conferma con tutte le condizioni in un formato che il cliente conserva, come un'email completa o un allegato (art. 51, comma 7).
- **Verifica**: fai il percorso d'acquisto in modalità di prova e confronta ogni schermata con questo elenco e con i termini. Se si paga su una pagina esterna, come quella di Stripe, il pulsante finale è lì: se non puoi vederla è «non verificato». Prezzi e rinnovi scritti devono coincidere con il codice.
- **Salta se**: vendi solo ad aziende, o non vendi. Gli acquisti dentro gli store seguono anche le loro regole.
- **Da togliere**: il link alla piattaforma europea per le controversie (ODR), chiusa dal 20/7/2025.
- **Fonte**: Codice del consumo artt. 49, 51, 52, 53, 54-bis, 59, 65-ter; d.lgs. 70/2003 art. 12.

### L10. Prove gratuite e rinnovi automatici [blocca se il rinnovo non è dichiarato]
- **Che cosa serve**: prezzo, durata e rinnovo accanto al pulsante. Se c'è una prova gratuita, si dice subito e chiaramente che poi si paga: altrimenti il cliente ha un nuovo diritto di recesso. Per i contratti a tempo con rinnovo automatico, un avviso scritto 30 giorni prima della scadenza con la data entro cui disdire.
- **Se manca l'avviso**: il cliente può uscire quando vuole senza spese fino alla scadenza successiva, e si rischia anche una multa.
- **Verifica**: cerca `subscription`, `trial`, `renew` e l'invio automatico dell'avviso. Prova a disdire: deve essere facile da trovare.
- **Abbonamenti mensili**: guarda come li descrivono i termini. A tempo indeterminato, con disdetta libera: l'art. 65-bis, alla lettera, non si applica. A tempo determinato con rinnovo automatico: serve l'avviso. Se i termini non lo dicono, o se si vende da App Store e Google Play, segnala il dubbio: non è stato trovato un chiarimento ufficiale.
- **Fonte**: Codice del consumo artt. 51 e 65-bis; Corte UE C-565/22, http://publications.europa.eu/resource/celex/62022CJ0565.

### L11. Frasi, numeri e marchi veri [blocca se una scadenza, una scorta, una recensione o una certificazione è falsa]
- **Che cosa serve**: conti alla rovescia che finiscono davvero, scorte vere, recensioni di clienti reali, loghi di clienti con il loro permesso, certificazioni possedute.
- **Verifica**: cerca `countdown`, `timer`, «ultimi pezzi», «ISO», «SOC 2», «certificato», «conforme al GDPR», e i loghi in home. Una scadenza ricalcolata a ogni visita è falsa. Le certificazioni di Vercel o Supabase sono loro, non dell'app. Elimina recensioni e numeri di esempio rimasti dal modello.
- **Ambiente**: dal 27/9/2026 sono vietate le etichette di sostenibilità senza un sistema di certificazione.
- **Fonte**: Codice del consumo art. 23; Codice della proprietà industriale artt. 20 e 21, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2005-02-10;30~art20.

## Per tutti, prima o poi

### L12. Licenze di foto, caratteri, icone e codice
- **Che cosa serve**: per ogni elemento si sa da dove viene e che l'uso commerciale è permesso.
- **Verifica**: elenca immagini e caratteri del progetto e chiedi l'origine di quelli senza nota. Leggi il campo `license` dei pacchetti e segnala GPL, AGPL e licenze assenti. Per ciò che è fatto con l'AI valgono le condizioni dello strumento: molti piani gratuiti vietano l'uso per lavoro.
- **Fonte**: L. 633/1941 art. 12, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:legge:1941-04-22;633~art12.

### L13. Accessibilità
- **Che cosa serve**: testo leggibile (contrasto almeno 4,5:1, 3:1 se grande), tutto usabile da tastiera, immagini con un testo alternativo, campi con un'etichetta.
- **Verifica**: usa `/design:accessibility-review` sulle pagine principali, poi completa registrazione e acquisto con la sola tastiera. Un controllo automatico trova solo una parte dei problemi. Nelle app cerca `accessibilityLabel`.
- **È un obbligo dal 28/6/2025** per chi vende online ai consumatori e per altri servizi elencati dalla legge. Sono esenti le microimprese che forniscono servizi: meno di 10 persone e fatturato o bilancio fino a 2 milioni di euro. Per chi è esente resta un buon consiglio: mettilo in «presto» solo se qualcuno resta davvero bloccato.
- **Fonte**: d.lgs. 82/2022 artt. 1-3, https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2022-05-27;82~art3; https://www.w3.org/TR/WCAG22/.

## Solo in certi casi

### L14. Gli utenti pubblicano contenuti [blocca se manca un modo per segnalare]
Profili pubblici, chat, foto, recensioni, commenti. Vale anche per i piccoli.
- **Che cosa serve**: un contatto pubblico, con cui si raggiunge una persona e non solo un risponditore automatico; regole scritte nei termini; un modo per segnalare un contenuto, aperto a chiunque; una spiegazione all'utente quando si toglie un contenuto o si chiude un account; la segnalazione alle autorità dei sospetti reati che minacciano la vita o la sicurezza.
- **Verifica**: cerca il pulsante per segnalare, dove finisce la segnalazione e chi la legge. Cerca il messaggio che spiega una rimozione.
- **Perché conviene**: chi ospita contenuti altrui non ne risponde se non sapeva e se li toglie subito quando lo scopre.
- **Fonte**: Regolamento UE 2022/2065 (Digital Services Act) artt. 6, 11, 12, 14, 16, 17, 18, http://publications.europa.eu/resource/celex/32022R2065.

### L15. L'app usa l'AI
- **Che cosa serve**: chi parla con un'AI deve saperlo; immagini, voci e video finti ma realistici vanno dichiarati. In vigore dal 2/8/2026. La marcatura tecnica dei contenuti spetta a chi fornisce il sistema.
- **Verifica**: apri la chat o la funzione e guarda che cosa legge l'utente prima di usarla. Il fornitore AI va nell'informativa (L2). Sotto i 14 anni vale L5.
- **Serve un avvocato** se l'AI influisce su lavoro, credito, salute o istruzione delle persone.
- **Fonte**: Regolamento UE 2024/1689 art. 50, http://publications.europa.eu/resource/celex/02024R1689-20260727.

### L16. App da scaricare
- **Che cosa serve**: dall'11/9/2026 chi mette sul mercato un'app nell'ambito di un'attività commerciale deve segnalare le falle sfruttate e gli incidenti gravi: primo avviso entro 24 ore, notifica entro 72. Vale anche per le app già pubblicate. Gli altri obblighi arrivano l'11/12/2027.
- **Salta se**: è un sito usato solo dal browser, di norma escluso.
- **Che cosa fare ora**: sapere chi riceve le segnalazioni di sicurezza e scrivere un indirizzo per mandarle. Non blocca il lancio.
- **Fonte**: Regolamento UE 2024/2847 art. 14; guida della Commissione, http://publications.europa.eu/resource/celex/52026XC06013.

## Multe: come parlarne

Sono massimi e dipendono da gravità, durata e misure prese. Non esiste una tariffa per visitatore o per email.
- Privacy: fino a 20 milioni di euro o, per le imprese, il 4% del fatturato mondiale se è più alto. Per altri obblighi, come sicurezza e contratti con i fornitori, 10 milioni o il 2% (GDPR art. 83).
- Pratiche commerciali scorrette: da 5.000 a 10 milioni di euro (Codice del consumo art. 27).
- Accessibilità: da 5.000 a 40.000 euro (d.lgs. 82/2022 art. 24).

## Se ci sono utenti negli Stati Uniti

Si aggiungono regole loro, per esempio su minori di 13 anni, email, SMS, rinnovi, registrazione delle visite e accessibilità. Rispettare quelle italiane non basta e viceversa. Non valutarle: segnala il punto e indica un avvocato.

## A chi chiedere

- **Avvocato**: minori, salute, attività che richiedono un'autorizzazione, denaro o prestiti tra utenti, scommesse, AI che decide sulle persone, contenuti degli utenti in grande quantità, prevendite, utenti negli Stati Uniti, lettere con richieste di denaro (non pagare prima di averle fatte leggere).
- **Commercialista**: prima di incassare, anche una sola volta; partita IVA, IVA verso clienti esteri, commissioni e link affiliati.
