# Costi che possono sfuggire di mano

Verificati alla fonte il 22/12/2026. Prezzi e regole dei piani cambiano spesso: riapri la pagina indicata prima di dare una cifra.

La domanda da farsi per ogni servizio: se stanotte il traffico si moltiplica per mille, il servizio si ferma o manda il conto? Un avviso via email non ferma niente.

## C1. Un tetto vero presso ogni fornitore [blocca se una spesa senza tetto è raggiungibile da chiunque]

- **Verifica**: ricava i fornitori da `package.json`, variabili d'ambiente e configurazione. Per ognuno chiedi il piano e guarda la tabella. I pannelli li vede solo il proprietario: digli dove cliccare e fatti dire che cosa legge. Senza risposta l'esito è «non verificato».
- **Errore tipico**: scambiare il limite del programma o l'avviso per un blocco.

| Fornitore | Piano gratuito | Piano a pagamento | Che cosa resta fuori dal tetto |
|---|---|---|---|
| Vercel | Si ferma, non fattura | Settings → Billing → Spend Management, con «Pause production deployments» acceso. Controlla ogni pochi minuti. Per ripartire si riattiva ogni progetto a mano | Anteprime già create, AI Gateway (ha budget suoi), spazio occupato, posti utente, v0, servizi del Marketplace |
| Supabase | Limita o mette in pausa, non fattura | Piano Pro: Billing → Cost Control, Spend Cap acceso di serie; controlla che nessuno l'abbia spento | Potenza di calcolo, verifica in due passaggi via telefono, ripristino a un momento preciso (PITR), rami, repliche, dominio personalizzato, IPv4, disco più veloce, esportazione dei registri |
| Netlify | Finiti i crediti si fermano tutti i siti dell'account | Billing → «auto recharge» spento | Sui vecchi piani Starter e Pro la banda extra si paga senza un tetto |
| Expo | Non fattura extra | Solo avvisi all'80% e al 100% | Nella documentazione non è stato trovato un tetto |
| Firebase e Google Cloud | Il piano Spark si spegne | I budget normali avvisano e basta. Dal 13/10/2026 esistono tetti che fermano, ma solo per alcuni servizi e con minuti di ritardo | Firestore e tutto ciò che non è nell'elenco ufficiale |
| OpenAI | Non applicabile | Limits, con «Enforce a hard limit» acceso. Non è immediato | Gli avvisi di spesa non fermano |
| Claude (API) | Non applicabile | Ha un tetto mensile del livello; se ne può impostare uno più basso in Spend limits | Controlla il livello nel pannello |

- **Attenzione**: spegnere in automatico la fatturazione di Google Cloud ferma tutto, ma può cancellare dati per sempre.
- **Altri fornitori** (email, SMS, mappe, voci, video): cerca «spend limit» o «hard limit» nella documentazione ufficiale. Se non lo trovi, scrivi «non verificato» e proponi un piano a credito prepagato con la ricarica automatica spenta, se esiste.
- **Fonte**: https://vercel.com/docs/spend-management, https://supabase.com/docs/guides/platform/cost-control, https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/how-credits-work/, https://docs.expo.dev/billing/plans/, https://firebase.google.com/docs/projects/billing/spend-caps, https://docs.cloud.google.com/billing/docs/how-to/budgets-spend-caps, https://developers.openai.com/api/docs/guides/spend-limits, https://platform.claude.com/docs/en/api/rate-limits

## C2. Funzioni AI usate senza misura [blocca se può usarle senza limite chi non ha un account o se ne crea uno gratis]
- **Deve essere vero**: il server controlla un massimo al giorno per utente prima di chiamare il modello, e limita lunghezza della richiesta e della risposta.
- **Verifica**: trova ogni chiamata al modello e risali all'ingresso: chi può farla partire? Quante volte? Cerca `max_tokens` o simili. Guarda se in caso di errore il codice riprova senza fermarsi. Se la funzione è venduta con un abbonamento, il server deve controllare anche quello.
- **Salta se**: nessuna chiamata AI.
- **Errore tipico**: il limite è nella pagina, non sul server. Il tetto di Vercel non ferma AI Gateway.
- **Fonte**: https://vercel.com/docs/ai-gateway/observability-and-spend/budgets

## C3. Funzioni che si richiamano da sole [blocca se il giro può non finire]
- **Deve essere vero**: ogni funzione automatica ha un punto di arresto: numero massimo di passaggi, di righe lette e di copie in funzione.
- **Verifica**: cerca funzioni che scrivono nella stessa tabella che le fa partire, che chiamano il proprio indirizzo, letture del database senza limite, tentativi ripetuti senza un massimo, `useEffect` che richiama l'API a ogni aggiornamento, attività programmate troppo frequenti. Leggi la condizione di arresto immaginando che ogni passaggio fallisca: se le stesse righe restano da fare, il giro non finisce. Serve un massimo di giri che non dipenda dal risultato. Su Cloud Run guarda `maxInstances`: di serie arriva a 100.
- **Falso allarme**: Vercel e Supabase hanno un freno contro le funzioni che si richiamano. Riduce il rischio, non corregge l'errore.
- **Fonte**: https://supabase.com/docs/guides/functions/recursive-functions

## C4. Immagini, video e traffico
- **Deve essere vero**: niente video o audio pesanti serviti direttamente dal sito; le immagini sono ridotte; si ottimizzano solo quelle dei propri indirizzi.
- **Verifica**: `find public -type f -size +1M`. In `next.config` guarda `remotePatterns`: un valore che accetta qualunque sito permette ad altri di usare la tua quota. Vercel include 5.000 trasformazioni al mese sul piano gratuito, poi le immagini nuove danno errore.
- **Fonte**: https://vercel.com/docs/image-optimization/managing-image-optimization-costs e, per il numero, https://vercel.com/docs/image-optimization/limits-and-pricing

## C5. SMS ed email fatti partire da robot [blocca se gli SMS sono attivi e senza limiti]
- **Deve essere vero**: la richiesta di codici e di recupero password ha un limite e un controllo anti-robot. Gli SMS sono spenti se non servono.
- **Verifica**: Supabase → Authentication → Rate Limits e CAPTCHA. Con Firebase: App Check e Paesi ammessi per gli SMS.
- **Salta se**: nessun invio.
- **Fonte**: https://supabase.com/docs/guides/auth/rate-limits e https://supabase.com/docs/guides/auth/auth-captcha

## C6. Il piano gratuito va bene per questo progetto?
- **Vercel Hobby** è ammesso solo per uso personale o non commerciale. Se il sito vende o serve a un'attività, metti in conto il piano Pro: il progetto può essere chiuso anche senza preavviso. Per pubblicità e link con commissione fai chiedere a Vercel. Fonte: https://vercel.com/legal/terms
- **Supabase gratuito** va in pausa dopo 7 giorni di poca attività e non offre copie da scaricare. Con clienti veri serve il Pro, oppure esportazioni regolari e qualcuno che controlli. Fonte: https://supabase.com/docs/guides/platform/free-project-pausing
- **Fermarsi ha un prezzo**: un servizio che si blocca a quota finita non costa, ma lascia il sito spento. Dillo, così il proprietario sceglie.

## Che cosa scrivere nel rapporto

- Per ogni fornitore: piano, tetto acceso o no, chi l'ha verificato.
- La spesa mensile prevista, solo se ricavata dai listini ufficiali aperti in quel momento. Altrimenti «non stimata».
- Consiglia prima le soluzioni che non costano: un tetto, un limite per utente, una funzione spenta.
