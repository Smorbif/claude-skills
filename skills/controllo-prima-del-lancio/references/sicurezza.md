# Controlli di sicurezza

Verificati alla fonte il 22/12/2026. Versioni, piani e percorsi nei pannelli cambiano: riapri la pagina indicata prima di usarli.

I comandi si lanciano dalla cartella del progetto e sono per bash: su un Mac, dove di serie c'è zsh, eseguili dentro `bash -c '…'` o scrivi le esclusioni per esteso. Dove c'è `$ESCLUDI` metti prima, nello stesso comando:

```
ESCLUDI='--exclude-dir=node_modules --exclude-dir=.git --exclude-dir=.next --exclude-dir=dist --exclude-dir=build'
```

**[blocca]** vuol dire che, se il problema è dimostrato, di norma va sistemato prima del lancio.

Indice: S1 accesso, S2 dati altrui, S3 amministratore, S4 database, S5 chiavi, S6 file in vista, S7 dati in ingresso, S8 testi degli utenti, S9 file caricati, S10 password e sessioni, S11 pagamenti, S12 limiti, S13 altri siti, S14 HTTPS e intestazioni, S15 indirizzi aperti dal server, S16 funzioni AI, S17 versioni, S18 copie, S19 registri, S20 email, poi «Sito online» e «Prove che devono fallire».

## Chi può entrare e che cosa vede

### S1. Accesso controllato sul server [blocca]
- **Deve essere vero**: ogni pagina privata, API, Server Action e funzione controlla da sola chi è l'utente, con un token verificato.
- **Verifica**: elenca `route.ts`, i file con `'use server'`, `pages/api` e `supabase/functions`; apri ognuno e cerca il controllo prima della lettura o scrittura dei dati. Con Supabase cerca `getSession(` nel codice del server: lì servono `getClaims()` o `getUser()`.
- **Salta se**: nessun account e nessun dato riservato.
- **Errore tipico**: il controllo sta solo nel browser, nel layout o nel middleware (`proxy.ts`): chi chiama direttamente l'API passa lo stesso.
- **Falso allarme**: il controllo può stare in una funzione comune chiamata all'inizio. Segui la chiamata.
- **Fonte**: https://nextjs.org/docs/app/guides/data-security

### S2. Ognuno vede solo le sue cose [blocca]
- **Deve essere vero**: quando arriva l'identificativo di un ordine, documento o messaggio, il server controlla che sia di quell'utente. Al browser arrivano solo i campi che servono.
- **Verifica**: guarda prima con quale chiave parte la richiesta. Con `service_role`, `sb_secret_` o Prisma con un utente proprietario le regole del database non contano: il filtro sull'utente deve stare nel codice. Cerca chi crea quel client e controlla ogni punto in cui viene usato. Poi cerca le letture e modifiche che usano un `id` ricevuto da fuori e guarda se il filtro comprende anche l'utente o, per le altre chiavi, se ci pensa la regola del database (S4). Guarda se una riga intera del database passa a un componente del browser e se pagine personali finiscono in una cache condivisa.
- **Salta se**: tutti i dati sono pubblici.
- **Errore tipico**: basta essere collegati e cambiare un numero nell'indirizzo per vedere l'ordine di un altro. Un codice casuale (UUID) non si indovina, ma non è una protezione: può uscire da un link condiviso o da un'altra API. Resta un problema: scrivi come lo si può ottenere.
- **Fonte**: https://owasp.org/API-Security/editions/2023/en/0xa1-broken-object-level-authorization/

### S3. Area di amministrazione [blocca]
- **Deve essere vero**: il ruolo è controllato sul server in ogni pagina e azione admin, leggendo un dato che l'utente non può cambiare.
- **Verifica**: guarda dove è scritto il ruolo. Cerca `user_metadata` nel codice e nelle regole del database: l'utente può modificarlo. Il ruolo va in `app_metadata` o in una tabella protetta.
- **Salta se**: non c'è un'area admin.
- **Errore tipico**: il pulsante è nascosto, ma l'indirizzo risponde a tutti.
- **Fonte**: https://supabase.com/docs/guides/database/postgres/row-level-security

### S4. Regole del database [blocca]
Il controllo che trova più problemi nelle app fatte con l'AI. Su Supabase le tabelle si raggiungono anche da fuori, con la chiave pubblica che sta nel sito.

- **Deve essere vero**: ogni tabella raggiungibile ha la protezione per riga (RLS) accesa e regole che fanno vedere a ciascuno solo i suoi dati.
- **Verifica 1, nei file**: nelle migrazioni, per ogni `create table` cerca `enable row level security` e leggi le `create policy`. Le tabelle create dal pannello non compaiono nei file: senza vedere il database vero l'esito è «non verificato».
- **Verifica 2, nel database**: solo lettura. Usa il connettore Supabase se c'è, limitato a quel progetto e in sola lettura; altrimenti chiedi all'utente di aprire Supabase → SQL Editor, incollare e mandarti il risultato. Le due richieste sono state provate su un Postgres 16 locale.

```sql
select c.relname as nome,
  case when c.relkind in ('v','m') then 'vista' else 'tabella' end as tipo,
  c.relrowsecurity as protezione_accesa,
  has_table_privilege('anon', c.oid, 'select') as permesso_lettura_senza_login,
  has_table_privilege('anon', c.oid, 'insert,update,delete') as permesso_modifica_senza_login,
  has_table_privilege('authenticated', c.oid, 'select') as permesso_lettura_con_login,
  has_table_privilege('authenticated', c.oid, 'insert,update,delete') as permesso_modifica_con_login
from pg_class c join pg_namespace n on n.oid = c.relnamespace
where n.nspname = 'public' and c.relkind in ('r','p','v','m') order by 3, 1;
```

```sql
select schemaname, tablename, policyname, cmd, roles, qual, with_check
from pg_policies where schemaname in ('public','storage') order by 1, 2;
```

- **Come leggerle**: tabella con protezione spenta e almeno un permesso = aperta. Protezione accesa: conta la regola. `true` in `qual` apre a tutti; `auth.uid() is not null` o simili aprono a chiunque si registri. Per le viste guarda chi ha il permesso e se usano `security_invoker`: senza, possono mostrare dati che la tabella nasconde.
- **Verifica 3**: Supabase → Advisors → Security Advisor. Guarda tutti gli avvisi ERROR e WARN. Non segnala le regole di sola lettura aperte a tutti (`using (true)`), quindi un Advisor pulito non basta: serve la seconda richiesta qui sopra. Lo dice il codice del controllo `rls_policy_always_true` in https://github.com/supabase/splinter; l'esempio nella documentazione può far pensare il contrario.
- **Falso allarme**: `true` va bene per dati pubblici, come un catalogo. Chiedi conferma al proprietario. Protezione accesa senza regole vuol dire che nessuno legge da fuori: è chiusa, non aperta. Se la Data API è spenta, contano S1 e S2. Se sono esposti altri schemi, ripeti le richieste per quelli.
- **Con Firebase**: cerca `if true` in `firestore.rules` e `storage.rules`.
- **Fonte**: https://supabase.com/docs/guides/database/postgres/row-level-security e https://supabase.com/docs/guides/observability/advisors

## Chiavi e file in vista

### S5. Chiavi segrete [blocca]
Prepara il modello, che riconosce le chiavi di Supabase, Stripe, OpenAI, Anthropic, Google, Resend, SendGrid, GitHub, AWS e Postgres. Scrivi questa riga e la ricerca nello stesso comando: con `CHIAVI` vuota la ricerca trova tutto.

```
CHIAVI='sb_secret_[A-Za-z0-9_-]{10,}|[sr]k_(live|test)_[A-Za-z0-9]{10,}|whsec_[A-Za-z0-9+/]{10,}|sk-(ant|proj|svcacct|admin|or-v1)-[A-Za-z0-9_-]{20,}|sk-[A-Za-z0-9]{32,}|AIza[A-Za-z0-9_-]{35}|gsk_[A-Za-z0-9]{30,}|re_[A-Za-z0-9]{6,}_[A-Za-z0-9]{16,}|SG\.[A-Za-z0-9_-]{16,}\.[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|AKIA[A-Z0-9]{16}|postgres(ql)?://[^:/ ]+:[^@/ ]+@|c2VydmljZV9yb2xl|NlcnZpY2Vfcm9sZ|zZXJ2aWNlX3JvbG|BEGIN [A-Z ]*PRIVATE KEY'
```

**Prima, nei file del progetto**: `grep -rlE -e "$CHIAVI" . $ESCLUDI --exclude='.env*'` mostra solo i nomi dei file. Aprili per capire se il valore è vero o di esempio. Poi cerca i valori di riserva, come `process.env.CHIAVE ?? 'sk_live_…'`: `grep -rlE "process\.env\.[A-Z0-9_]+!? *(\?\?|\|\|) *[\"'][^\"']{12,}" . $ESCLUDI`. Se è una chiave vera è esposta; se è finta va tolta comunque, in «presto», perché nasconde una configurazione mancante.

**a) Nel sito o nell'app**
- **Deve essere vero**: le chiavi segrete stanno solo sul server.
- **Verifica**: `grep -rlE -e "$CHIAVI" CARTELLA` sulla cartella pubblicata davvero: `.next/static`, `dist`, `build` o `.output/public`. Se manca, serve una build: prima leggi lo script `build`, perché può contenere migrazioni o pubblicazioni, e in quel caso chiedi. In alternativa usa la ricerca sul sito online, in fondo. Poi guarda i nomi: `grep -rhoE '(NEXT_PUBLIC|VITE|EXPO_PUBLIC)_[A-Z0-9_]+' . $ESCLUDI | sort -u`. Quelli con SECRET, SERVICE, TOKEN o API_KEY vanno aperti uno per uno.
- **Errore tipico**: mettere `NEXT_PUBLIC_` o `EXPO_PUBLIC_` davanti a una chiave segreta per far funzionare una chiamata. Tutto ciò che ha quel prefisso si legge da fuori.
- **Falso allarme**: possono essere pubbliche le chiavi `pk_` di Stripe, `sb_publishable_` o `anon` di Supabase (se S4 è a posto) e le `AIza` di Maps o Firebase, purché limitate a quel sito o a quell'app nel pannello Google.

**b) Nella storia di Git**
- **Deve essere vero**: nessun segreto è mai entrato in un commit, nemmeno in file poi cancellati.
- **Verifica**: se non c'è una cartella Git, l'esito è «non verificato». Altrimenti prima `git rev-parse --is-shallow-repository`. Se risponde `true` la copia è parziale, come di solito nelle sessioni cloud, e la ricerca non vale: `git fetch --unshallow origin '+refs/heads/*:refs/remotes/origin/*'`. Se risponde `false`, scarica comunque tutti i rami con lo stesso comando senza `--unshallow`. Poi:

```
git log --all --format='%h %ad' --date=short --name-only -G"$CHIAVI"
git log --all --diff-filter=A --name-only --format='%h' -- '.env*' '**/.env*'
```

- **Falso allarme**: `.env.example` senza valori veri, chiavi inventate nei test.

**c) Se una chiave è esposta**
Va sostituita, non solo nascosta: chi l'ha copiata la usa ancora. Ordine: togli la causa, crea la chiave nuova, aggiorna il server, spegni la vecchia, controlla che non funzioni più. Tieni nota di fornitore, data e stato, mai del valore.
Con le vecchie chiavi Supabase: spegnere `service_role` spegne anche `anon`, quindi prima passa sito e app alle chiavi nuove; poi va revocato anche il vecchio segreto JWT, altrimenti la chiave uscita può essere ancora accettata. Le app già installate con la chiave vecchia smettono di funzionare finché non si aggiornano. Supabase dice che ritira le chiavi `anon` e `service_role` a inizio 2027: se il progetto le usa ancora, segnala il passaggio alle nuove in «presto».

- **Fonte**: https://supabase.com/docs/guides/getting-started/api-keys, https://supabase.com/docs/guides/security/rotate-leaked-api-keys e https://docs.expo.dev/guides/environment-variables/

### S6. File e strumenti di prova rimasti in vista [blocca se contengono dati o chiavi]
- **Deve essere vero**: dal sito non si scaricano copie del database, elenchi di clienti, `.env`, `.git`; in produzione non ci sono pagine di prova né errori con dettagli tecnici.
- **Verifica**: `find public -type f`; `git ls-files | grep -iE '(^|/)\.env|\.(sql|dump|bak|csv|pem|key|p12|p8|jks|keystore|zip)$'`; cerca rotte chiamate `test`, `debug`, `seed`, e `err.stack`, `productionBrowserSourceMaps`, `sourcemap: true`. Controlla se le anteprime dell'hosting sono aperte a tutti e usano il database vero.
- **Falso allarme**: le migrazioni `.sql` senza dati sono normali. Le mappe del codice mandate solo al servizio che raccoglie gli errori vanno bene.
- **Fonte**: https://vercel.com/docs/deployment-protection

## Dati che arrivano da fuori

### S7. Controllo dei dati in ingresso [blocca se si può cambiare il proprio ruolo o eseguire SQL]
- **Deve essere vero**: il server ricontrolla tipo, lunghezza e valori ammessi, e salva solo i campi previsti. I dati arrivano al database come parametri.
- **Verifica**: in ogni punto d'ingresso cerca uno schema di controllo, per esempio Zod. Cerca `insert(` e `update(` che ricevono l'intera richiesta. Cerca `queryRawUnsafe`, `executeRawUnsafe`, `.or(` con testo composto a mano e, nelle migrazioni, funzioni che eseguono un testo ricevuto da fuori.
- **Salta se**: nessun modulo, API o parametro.
- **Errore tipico**: il controllo è solo nel modulo della pagina, e chi manda la richiesta a mano aggiunge `role: admin`.
- **Falso allarme**: i metodi normali di Prisma e supabase-js sono già protetti dall'iniezione di SQL.
- **Fonte**: https://nextjs.org/docs/app/guides/backend-for-frontend e https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html

### S8. Testi scritti dagli utenti o dall'AI [blocca se il testo è visto da altri]
- **Deve essere vero**: sono mostrati come testo. Se serve la formattazione, il codice HTML viene ripulito con una libreria come DOMPurify.
- **Verifica**: cerca `dangerouslySetInnerHTML|innerHTML|document\.write|v-html` e risali a chi ha scritto quel contenuto. Guarda anche i componenti che trasformano Markdown in HTML e le WebView.
- **Falso allarme**: contenuto scritto solo dal proprietario nel codice, come i dati strutturati JSON-LD con il carattere `<` neutralizzato.
- **Fonte**: https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html

### S9. File caricati [blocca se documenti personali sono pubblici]
- **Deve essere vero**: tipo e dimensione sono limitati dal server o dall'archivio, il nome lo genera l'app, i file personali stanno in uno spazio privato.
- **Verifica**: Supabase → Storage: per ogni bucket guarda se è pubblico, tipi ammessi e dimensione massima; poi le regole su `storage.objects` (seconda richiesta di S4).
- **Salta se**: l'app non accetta file.
- **Errore tipico**: `accept="image/*"` nel modulo, che sul server non blocca niente. In un bucket pubblico chi ha l'indirizzo vede il file, qualunque regola ci sia.
- **Fonte**: https://supabase.com/docs/guides/storage/security/access-control

### S10. Password, sessioni e recupero accesso [blocca se le password sono in chiaro]
- **Deve essere vero**: le password le gestisce un servizio come Supabase Auth, oppure sono salvate con Argon2id o bcrypt. Il link di recupero vale una volta sola, al massimo un'ora, e il messaggio è uguale anche se l'email non esiste.
- **Verifica**: cerca `resetPasswordForEmail` o la pagina di recupero: se si entra con la password e manca, va in «presto», perché chi la perde resta fuori e non può disdire né cancellarsi. Poi cerca colonne `password` nelle migrazioni e `md5|sha1|sha256|createHash` vicino alle password. In Supabase guarda lunghezza minima, scadenza dei link email (3600 secondi o meno) e indirizzi di ritorno, scritti per esteso. Cerca token propri salvati in `localStorage` o, nelle app, in `AsyncStorage`: lì va usato SecureStore. Se l'app crea da sé i cookie di accesso, devono avere `Secure`, `HttpOnly` e `SameSite`, e la sessione deve scadere sul server.
- **Salta se**: nessun account.
- **Falso allarme**: Supabase tiene di serie la sessione nel browser e usa cookie leggibili dal codice della pagina. È una scelta nota: spiegala, non segnarla come errore. Rende però più importanti S8 e S14.
- **Fonte**: https://supabase.com/docs/guides/security/production-checklist e https://cheatsheetseries.owasp.org/cheatsheets/Forgot_Password_Cheat_Sheet.html

## Soldi e abusi

### S11. Pagamenti [blocca]
- **Deve essere vero**: prezzo e disponibilità li decide il server. L'acquisto si sblocca solo dopo un avviso firmato del servizio di pagamento, e lo stesso avviso ricevuto due volte non vale due acquisti.
- **Verifica**: cerca `amount`, `unit_amount` e `price` letti dalla richiesta; cerca `constructEvent` o `constructEventAsync` nell'indirizzo che riceve gli avvisi; guarda come tratta un evento già visto. Controlla che chiavi di prova e chiavi vere non siano mescolate.
- **Salta se**: nessun pagamento nell'app.
- **Errore tipico**: l'acquisto si sblocca quando si apre la pagina `/success`, che chiunque può aprire.
- **Fonte**: https://docs.stripe.com/webhooks

### S12. Limiti contro gli abusi [blocca se una funzione a consumo è aperta a tutti]
- **Deve essere vero**: login, recupero password, invio di email e SMS, chiamate AI e funzioni costose hanno un limite per utente o indirizzo, contato in un posto condiviso. I moduli aperti a tutti hanno anche un controllo anti-robot.
- **Verifica**: trova dove è scritto il limite e dove si tiene il conto. Guarda se il destinatario delle email può essere scelto dal browser.
- **Salta se**: sito statico senza moduli o API.
- **Errore tipico**: il conto sta in memoria (`new Map()`), che su Vercel riparte da zero e non è condiviso. I limiti di Supabase Auth proteggono i suoi indirizzi, non le tue API.
- **Fonte**: https://vercel.com/docs/vercel-firewall/vercel-waf/rate-limiting e https://supabase.com/docs/guides/auth/rate-limits

### S13. Richieste che partono da altri siti
- **Deve essere vero**: aprire un link non cambia né cancella niente. Le API che usano i cookie accettano richieste solo dai propri siti.
- **Verifica**: cerca funzioni `GET` che scrivono o cancellano. Cerca `Access-Control-Allow-Origin`: è un problema se ripete qualunque sito insieme a `Allow-Credentials: true`.
- **Falso allarme**: `*` va bene per dati pubblici o per funzioni che chiedono un token. Le Server Action di Next.js controllano già l'origine, i Route Handler no. Gli avvisi di pagamento sono protetti dalla firma. I lavori programmati di Vercel usano `GET`: vanno bene se controllano un segreto prima di fare qualunque cosa e rifiutano quando il segreto manca.
- **Fonte**: https://cheatsheetseries.owasp.org/cheatsheets/Cross-Site_Request_Forgery_Prevention_Cheat_Sheet.html

### S14. HTTPS e intestazioni
- **Deve essere vero**: si naviga solo in HTTPS e le pagine mandano HSTS, `X-Content-Type-Options: nosniff`, `Referrer-Policy`, una Content-Security-Policy con `frame-ancestors`.
- **Verifica**: `headers()` in `next.config` o `vercel.json`, poi le intestazioni sul sito online. Nelle app cerca `usesCleartextTraffic` e `NSAllowsArbitraryLoads`.
- **Peso**: di solito «da sistemare presto». `unsafe-inline` da solo non è un errore grave, lo usa anche un esempio ufficiale di Next.js.
- **Attenzione quando correggi**: prova la Content-Security-Policy prima in sola segnalazione. Non bloccare tutti gli indirizzi che iniziano con `/.`: `/.well-known/apple-app-site-association` e `/.well-known/assetlinks.json` servono ad aprire l'app dai link. Non spegnere fotocamera, microfono o posizione se il sito li usa.
- **Fonte**: https://nextjs.org/docs/app/guides/content-security-policy

### S15. Indirizzi aperti dal server
- **Deve essere vero**: se il server apre un indirizzo scritto da un utente, per esempio per l'anteprima di un link, accetta solo siti in un elenco e non segue i rinvii altrove.
- **Verifica**: cerca `fetch(` e simili sul server con un indirizzo che viene dalla richiesta o dal database.
- **Salta se**: il server chiama solo indirizzi fissi.
- **Fonte**: https://cheatsheetseries.owasp.org/cheatsheets/Server_Side_Request_Forgery_Prevention_Cheat_Sheet.html

### S16. Funzioni AI dentro l'app
- **Deve essere vero**: un testo, un file o una pagina letti dal modello non possono fargli compiere azioni rischiose. Il modello ha solo i permessi di chi scrive e le azioni importanti chiedono conferma a una persona.
- **Verifica**: elenca gli strumenti dati al modello e che cosa possono cambiare; guarda se usano una chiave che salta le regole del database. Il testo di risposta segue S8, i limiti S12 e C2.
- **Salta se**: l'app non usa modelli AI.
- **Fonte**: https://genai.owasp.org/llmrisk/llm01-prompt-injection/

## Tenuta nel tempo

### S17. Versioni con falle note [blocca se la falla è grave e tocca il tuo caso]
**Next.js e pacchetti**
- **Verifica**: `npm ls next react --package-lock-only`, poi confronta con l'ultimo avviso di sicurezza su https://nextjs.org/blog e con https://nextjs.org/support-policy. Al 22/12/2026 servono almeno 16.5.2 o 15.5.31; la 14 e le precedenti non ricevono più correzioni, la 15 le riceve fino al 31/1/2027.
- Se `npm ls` risponde «(empty)» e in `package.json` il pacchetto c'è, il controllo non è riuscito.
- Poi `npm audit --omit=dev --package-lock-only`, che manda al registro npm l'elenco dei pacchetti. Zero falle non basta: per Next.js 16.5.1 rispondeva «0» con cinque falle gravi già pubblicate.
- Il lockfile deve essere in Git. Per i pacchetti che non riconosci guarda su npmjs.com nome esatto, autore e data: l'AI a volte inventa nomi, e qualcuno può registrarli con codice dannoso.
- Segnala in «presto» i pacchetti che nessun file usa: `npx knip --dependencies` li elenca, ma scarica un programma, quindi chiedi prima. Non toglierli in automatico: possono servire alla configurazione.
- Non usare `npm audit fix --force`: può cambiare versione principale e rompere l'app.

**Node.js sul server**
- **Salta se**: sito statico, app sul telefono, funzioni Supabase, app ospitata da Lovable. Lì restano da guardare solo build e automatismi.
- **Verifica**: leggi la versione dove gira davvero. Server: `node --version`. Vercel: `engines.node` in `package.json` o Settings, e la data dell'ultima pubblicazione. Docker: `docker exec CONTENITORE node --version`, perché `docker run` controlla l'immagine e non il container acceso.
- Confronta con l'ultima versione della linea in https://nodejs.org/dist/index.json, non con un numero letto altrove. Poi guarda la fine del supporto in https://raw.githubusercontent.com/nodejs/Release/main/schedule.json e gli avvisi in https://nodejs.org/en/blog/vulnerability. Al 22/12/2026: 22.24.0, 24.24.0 e 26.15.1; la 18 e la 20 sono fuori supporto e hanno falle che resteranno aperte.
- **Problema**: linea fuori supporto, oppure un avviso che riguarda quella versione. Se è solo vecchia di poco, va in «presto». `npx is-my-node-vulnerable` può essere in ritardo: non basta.
- **Correzione**: Vercel, linea supportata in `engines.node` e nuova pubblicazione; le funzioni già pubblicate con Node 20 restano online senza correzione. Docker: `FROM node:24-slim`, `docker build --pull`, nuova pubblicazione. Un firewall o un container non sostituiscono l'aggiornamento.

### S18. Copie di sicurezza [blocca se ci sono già dati di clienti e nessuna copia]
- **Deve essere vero**: esiste una copia recente, fuori dal servizio principale, e qualcuno ha provato a ripristinarla.
- **Verifica**: chiedi dove si trova l'ultima copia e quando è stato fatto un ripristino di prova. Sul piano gratuito di Supabase le copie non si possono scaricare; sul Pro ci sono quelle degli ultimi 7 giorni. I file caricati non sono compresi. In alternativa si esporta con `supabase db dump`.
- **Fonte**: https://supabase.com/docs/guides/platform/backups

### S19. Registri e avvisi
- **Deve essere vero**: errori, accessi negati, azioni admin e pagamenti lasciano una traccia e almeno un avviso arriva a una persona. Nei registri non finiscono password, token o intere richieste.
- **Verifica**: cerca `console.log` di richieste, intestazioni o token. Chiedi chi riceve gli avvisi. Durata: 1 ora su Vercel Hobby, 1 giorno su Supabase Free.
- **Fonte**: https://vercel.com/docs/logs/runtime

### S20. Email dal proprio dominio
- **Deve essere vero**: il dominio ha SPF, DKIM e DMARC, altrimenti le email finiscono nello spam o altri possono fingersi te.
- **Verifica**: `dig +short TXT DOMINIO` e `dig +short TXT _dmarc.DOMINIO`. Se `dig` manca: `curl -s 'https://dns.google/resolve?name=_dmarc.DOMINIO&type=TXT'`, che chiede a Google. Per DKIM guarda lo stato nel pannello del servizio di invio.
- **Salta se**: non si spediscono email dal proprio dominio.
- **Fonte**: https://supabase.com/docs/guides/auth/auth-smtp e https://support.google.com/a/answer/81126

## Sito online

Solo sul sito dell'utente e dopo il suo sì. Sono letture. Il secondo blocco usa `D` del primo e `CHIAVI` di S5: metti tutto nello stesso comando.

```
D=DOMINIO
curl -sI "http://$D" | head -3
curl -sI "https://$D" | grep -iE 'strict-transport|content-security|x-content-type|x-frame|referrer'
F=$(mktemp)
for p in /.env /.git/HEAD /.git/config /backup.sql /package.json; do
  c=$(curl -s --max-time 10 -r 0-2000 -o "$F" -w '%{http_code}' "https://$D$p")
  case "$c" in
    000) echo "$p: non verificato, il sito non risponde" ;;
    20*) if grep -qiE '<html|<!doctype' "$F"; then echo "$p: pagina normale"; else echo "$p: si scarica, da guardare"; fi ;;
    *) echo "$p: non esposto ($c)" ;;
  esac
done
rm -f "$F"
```

```
curl -s "https://$D/" | grep -oE '/[^" ]+\.js' | sort -u | head -80 | while read -r f; do
  curl -s --max-time 20 "https://$D$f"
done | grep -oE -e "$CHIAVI" | cut -c1-8 | sort | uniq -c
```

- La prima riga deve portare a `https` (301 o 308). Un sito che risponde 200 a tutto mostra «pagina normale»: non è un file esposto.
- Il secondo blocco cerca chiavi negli script della prima pagina: non vede le altre pagine né gli script su altri siti.
- Per un'API privata che, letto il codice, si limita a leggere: `curl -s -o /dev/null -w '%{http_code}\n' https://DOMINIO/api/...`. Senza accesso deve dare 401 o 403. Guarda solo il codice, non il contenuto. Un 200 va confrontato con il codice prima di chiamarlo problema.
- Origine estranea (S13): `curl -s -D - -o /dev/null -H 'Origin: https://esempio.invalid' https://DOMINIO/api/... | grep -i access-control`.

## Prove che devono fallire

Dimostrano una protezione meglio della lettura del codice. Solo su una copia di prova, con dati finti e due account creati apposta; mai sul database vero. Se la copia non esiste, segna «non verificato» e proponi di crearla.

- L'utente A apre e prova a cambiare un dato dell'utente B, cambiando l'identificativo: rifiutato.
- Un utente normale apre l'area admin e chiama le sue API: rifiutato.
- Un campo in più, come `role`, nella richiesta: ignorato o rifiutato.
- Un avviso di pagamento senza firma: rifiutato.
- Un link di recupero usato due volte: la seconda volta fallisce.
- Un file vietato e uno troppo grande: rifiutati.
- Una richiesta oltre il limite: rifiutata con 429.
- `<b>ciao</b>` scritto in un campo: si legge così, non in grassetto.

Le prove di attacco con programmi automatici sono un'altra cosa e non fanno parte di questo controllo. Vercel le vieta sul piano gratuito e, per gli altri, due sue pagine ufficiali si contraddicono; anche in quelle di Supabase una guida le permette e le regole d'uso sembrano vietarle. Prima serve una risposta scritta dei fornitori, oppure si prova una copia sul proprio computer. Su sistemi altrui è reato (art. 615-ter del codice penale).
Fonti: https://vercel.com/docs/limits/fair-use-guidelines, https://vercel.com/kb/guide/penetration-testing-on-vercel, https://supabase.com/docs/guides/security/security-testing, https://supabase.com/aup
