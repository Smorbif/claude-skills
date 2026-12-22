---
name: web-design-guidelines
description: "Controlla il codice di siti e app web con circa 100 regole di Vercel (accessibilità, moduli, animazioni, velocità) ed elenca i problemi con file e riga. Usala quando dicono «controlla il sito prima di pubblicarlo», «il modulo è accessibile?», «la pagina rispetta le buone pratiche?». Non guarda l'aspetto: per correggerlo usa unslop. Non vale per le schermate native di un'app Expo (expo-design-system)."
license: MIT
---

# Controllo del codice di un sito

Confronta il codice delle pagine con le regole di Vercel per le interfacce web e riporta che cosa non va. Legge soltanto: non cambia niente finché l'utente non lo chiede.

## Come procedere

1. Leggi per intero [references/command.md](references/command.md). Non scaricare le regole da internet.
2. Leggi i file indicati dall'utente. Se non li indica, parti dalle pagine e dai componenti cambiati da poco e di' quali hai scelto.
3. Controlla ogni file con le regole, tranne quelle da ignorare elencate sotto. Segnala solo ciò che hai visto nel codice, con il punto preciso.
4. Riporta i problemi in italiano con il formato qui sotto, non con quello della sezione «Output Format» di `command.md`, poi chiedi quali correggere.

In `command.md` la riga «Review these files for compliance» si riferisce ai file scelti al punto 2.

## Come leggere alcune regole

- «Interactive elements need keyboard handlers»: pulsanti, link e campi HTML rispondono già alla tastiera. Segnala solo gli elementi che non lo sono, come un `<div>` con `onClick`.
- Le regole che valgono per tutto il sito (salto al contenuto, `theme-color`, `color-scheme`, `preconnect`, caratteri, spazi per il notch) si controllano nel layout principale, una volta sola. Se non l'hai letto, non darle per mancanti.
- Stili e comportamenti possono stare in un altro file, come il CSS globale o un componente condiviso: aprilo prima di segnalare.
- «Deep-link all stateful UI»: conta per filtri, schede e pagine di un elenco, non per ogni `useState`.

## Regole da ignorare per i testi in italiano

- «Title Case for headings/buttons»: in italiano va maiuscola solo la prima parola, più i nomi propri. «Salva le modifiche», non «Salva Le Modifiche».
- «`&` over "and"»: in italiano si scrive «e».
- Virgolette: vanno bene sia «» sia “ ”. Segnala solo se nella stessa interfaccia sono mescolate.

Per i testi in inglese valgono tutte.

## Come riportare i problemi

Dividi in due gruppi, ciascuno ordinato per file:

1. **Da correggere prima di pubblicare**: qualcuno non riesce a usare la pagina (tastiera, lettore di schermo, telefono), perde dati o cancella qualcosa per sbaglio.
2. **Migliorie**: tutto il resto. Se lo stesso problema si ripete, scrivilo una volta con l'elenco dei punti.

Per ogni voce scrivi file e riga, che cosa succede all'utente e la correzione, in parole semplici:

```text
Da correggere prima di pubblicare

## app/contatti/page.tsx

app/contatti/page.tsx:18 - il campo email non ha etichetta: chi usa un lettore di schermo non sa che cosa scrivere. Aggiungi una label.
app/contatti/page.tsx:42 - il pulsante con la sola icona non ha nome. Aggiungi aria-label="Chiudi".
```

Se un file è a posto, scrivi «nessun problema». Chiudi con il numero di problemi trovati e con ciò che non hai potuto controllare.

## Che cosa non fa

- Non guarda la pagina. Per giudicare l'aspetto serve una schermata, in misura telefono e computer. Per correggere una grafica che sembra fatta dall'AI usa `unslop`.
- Non vale per le schermate native di un'app Expo o React Native: lì usa `expo-design-system` ed `expo-native-ui`. Vale invece per la versione web.
- Le regole non fissano un contrasto minimo dei colori né una grandezza minima dei pulsanti sul telefono: dillo se l'utente chiede un controllo completo dell'accessibilità.
- Non controlla sicurezza, dati personali o errori di logica.

## Origine

- Autore delle regole: Vercel Labs
- Fonte: https://github.com/vercel-labs/web-interface-guidelines, file `command.md`
- Commit: `434b7f91364665f2f733b310ec54809bf8f37937`
- Copiata il: 22/12/2026
- Licenza: MIT, Copyright (c) 2025 Vercel Labs. Testo completo in [LICENSE](LICENSE).
- Impronta SHA-256 di `references/command.md`: `d246b026f4f29b5823a9cc857f9edf3d2507002e055e32040cadeaf3b38e0234`
- Vercel non ha controllato né approvato questa copia.

Modifiche rispetto all'originale:

1. `references/command.md` è identico all'originale, solo spostato in `references/`.
2. Questo `SKILL.md` è scritto da zero in italiano. Il nome `web-design-guidelines` è quello della skill di Vercel in https://github.com/vercel-labs/agent-skills, consultata al commit `18e8440f8e9eebe072fe1617bf19af957e942a97`, che usa lo stesso file di regole. Il suo testo non è stato copiato.
3. Non sono stati copiati `AGENTS.md` e `README.md`, che spiegano regole simili in altra forma, né `install.sh`.
