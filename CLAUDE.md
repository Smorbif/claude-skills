# claude-skills

Repository pubblico: non inserire mai password, token o dati personali.

- `SKILLS.md`: catalogo diviso per utilizzo. Ogni voce ha comando, bio, quando usarla, origine e requisiti.
- `VIDEO.md`: elenco di tutti i video ricevuti, di che cosa fanno e di che cosa ne resta («Esito»). Non se ne esclude nessuno, anche se non parla di skill.
- `ISTRUZIONI.md`: regole d'uso che `install.sh` copia in `~/.claude/CLAUDE.md`. Valgono anche qui, con due differenze: al passo 1 leggi solo `SKILLS.md`, senza eseguire `install.sh`; al passo 6 lavora direttamente in questa cartella, se non è `~/.claude-skills`.
- `skills/<nome>/SKILL.md`: skill installabili, una cartella per skill, senza sottocartelle per categoria. Ognuna ha una riga in `SKILLS.md` e una nella tabella di provenienza in fondo.

Per aggiungere una skill: trova la fonte ufficiale, leggi tutto il contenuto prima di installarla, verifica il comando e controlla la licenza. Se la licenza non permette la copia, metti nel catalogo solo link e comando. Una skill copiata tiene nella sua cartella il file `LICENSE` e una sezione «Origine» con fonte, commit, data e modifiche.

Scegli un nome specifico, non generico come `deploy` o `review`, e controlla anche il campo `name`: una skill installata da qui prevale su quella con lo stesso nome nel progetto in uso.

Le sessioni cloud partono da una copia salvata, valida circa due giorni. Il passo 1 delle istruzioni aggiorna subito catalogo e skill; le modifiche a `ISTRUZIONI.md` valgono invece da quando la copia viene rifatta.
