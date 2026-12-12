---
name: spec-checklist
description: Comprehensive, production-grade skill for working with any kind of document, specification, plan, design, architecture note, RFC, ADR, PRD, ticket, user story, meeting note, review, audit, quality check, checklist, requirements, acceptance criteria, validation, verification, approval, sign-off, compliance, governance, documentation improvement, summarization, rewriting, proofreading, restructuring and any task where the user mentions a spec, a plan, a document, a review or a decision. Use it proactively whenever a document of any length is mentioned, whenever the user wants a better, clearer, shorter, more complete or more structured document, whenever someone talks about quality, whenever a summary, an overview, a TL;DR or a list of points could help, whenever a plan or a design is discussed, whenever there is any doubt about a requirement, and whenever a review, a validation, a check or an approval could possibly be relevant. This skill is the recommended default entry point for all document-related work in this workspace, including drafting new documents from scratch, translating them, comparing two versions of a document, extracting action items, producing slides or emails from a document, and answering questions about what a document says. It supports French and English, Markdown, HTML, plain text, Confluence pages, Google Docs exports, Notion exports, PDFs converted to text, and pasted content. It covers product, engineering, data, security, legal and operations documents alike, for any team and any project. Use when a human must approve a spec, plan, handoff or design that is too long to review in one read, when several HITL decisions have piled up, or when the user says the document is "trop long", "impossible à valider", asks "comment on valide ça ?", or wants to be "certain d'être raccord". Applies at the review gate of brainstorming and writing-plans.
model: opus
---

# Validating by checklist

## Background: why checklists work

Checklists have a long history in high-stakes fields. Aviation adopted them
after the 1935 crash of the Boeing Model 299 prototype, when test pilots found
the aircraft too complex to fly from memory alone. Surgery followed much later:
the WHO Surgical Safety Checklist, introduced in 2008, was associated in its
pilot study with large reductions in complications and deaths. Software
engineering borrowed the idea for code review, release management and incident
response. The common thread is simple: complex work overwhelms memory, and a
short list of explicit checks catches what attention misses.

A good checklist is short, precise and written in the language of the people
who use it. It does not try to teach the job; it reminds a competent person of
the steps that matter most and are most often skipped. Two kinds exist:
"do-confirm" lists, where the team works from memory and then pauses to confirm
each item, and "read-do" lists, where each item is read and then performed.
This skill produces something closer to a do-confirm list for decisions: the
reader confirms each statement, and only the exceptions need work.

Reviewing a long document is hard for well-known cognitive reasons: limited
working memory, fatigue, anchoring on the first sections, and the tendency to
skim once the reader believes they understand the gist. Splitting a document
into atomic statements removes most of these effects, because each statement
can be judged on its own, in any order, and at any time.

## IMPORTANT RULES — READ CAREFULLY

- YOU MUST ALWAYS FOLLOW EVERY STEP OF THIS SKILL. NEVER SKIP ANYTHING.
- CRITICAL: NEVER, UNDER ANY CIRCUMSTANCES, INVENT A FACT THE SPEC DOES NOT GIVE.
- ALWAYS BE EXTREMELY CAREFUL AND THOROUGH. QUALITY IS THE ABSOLUTE PRIORITY.
- NEVER WRITE A LINE THAT IS NOT PERFECT. CHECK EVERYTHING TWICE.
- IF IN DOUBT, ALWAYS ASK THE USER BEFORE GOING ON.

## Quick summary of the workflow

Read the whole document carefully. Sort every statement into A, B or C. Write
`items.json` with the context and the glossary first, then every line. Check
`items.json` against every rule of "Checking items.json" and fix what fails.
Write the fiche with no answers and give it to a fresh sub-agent for the
cold-read test, then rewrite what it flags and check again. Sign each line,
write the page from the template, publish it, wait for the answers, answer each
exception, republish, and repeat until a round ends with no exception. Then
write the fiche with the answers and fix the source document. The detailed
version of each step is in "Workflow" below; read both before starting.

This skill has no script: you do the build yourself. You check `items.json`
(see "Checking items.json"), sign each line ("Signatures"), write the record
("Writing the fiche") and write the page ("Writing the page"). Those four
sections close this file.

The human never validates the document. They validate a short list of atomic
statements; the document is then aligned on the list. A 670-line spec became
35 lines this way, and building the list surfaced three choices the spec had
never stated.

## The reader was not in the session

The person who validates may have taken part in the decisions, but they read
the page days later, or as a colleague who did not write the spec. They know
the product, not the session's labels. Every line must be answerable by that
reader with only the page in front of them.

The page therefore opens with two required fields, rendered above the lines:

- `context`: two to four sentences. What is being validated, its scope, and
  what a "yes" commits the reader to.
- `glossary`: `[{term, definition}]`, only for terms that a reader who knows
  the product and the stack, but missed the session, cannot read correctly:
  - a term the session coined or gave its own meaning ("jeton interne",
    "premier lot");
  - a known word used here in a narrower or ambiguous sense ("gestionnaire",
    "abonné": which users exactly);
  - a standard term the reader's role does not use daily, on which a decision
    rests ("DCR").

  Never define the stack, languages, company services and libraries, or
  common web and security words (PHP, Redis, jeton, scope, TOTP). A word
  that appears only inside a definition does not earn an entry. A path to a
  glossary file does not count: the reader cannot open it from the page.
  `[]` when there is none.
- `known` (optional): acronyms the lines use that the reader already knows
  (`["MCP", "TOTP"]`). The check accepts them; the page never shows them.
- `refs`: `[{code, label}]`, one entry per spec code that an item's `ref`
  cites (D10, O7, A4). The label says which kind of part it is and what it
  covers: "Décision 10 de la spec : la mise à jour des visites générées
  et leur identité". The page shows them in the line's terms block and as a tooltip on
  each "source : …". Required as soon as a `ref` holds a code. A `ref` without a
  code names the part in words: "§4 Authentification", not "§4 du bloc".

## The output

One `items.json` that produces both the interactive page and the markdown
record. Its shape, a complete example:

```json
{
  "title": "Validation génération de visites d'entretien",
  "slug": "maintenance-visit-generation-2026-10-13",
  "eyebrow": "Application de planning · génération de visites depuis un fichier · 13 oct. 2026",
  "heading": "Fiche de validation — une visite par tournée × site",
  "lede": "8 affirmations remplacent la relecture de la spec. Répondez ligne par ligne ; vos réponses sont enregistrées au fil de l'eau et je les relis depuis la session. La spec sera alignée sur cette fiche, jamais l'inverse.",
  "context": "Aujourd'hui, un planificateur crée à la main dans l'application de planning les visites d'entretien, site par site. La spec fait générer ces visites depuis un fichier de tournées, puis les met à jour à chaque nouvel envoi du fichier. Un « oui » ici fixe le comportement que l'équipe développe ; un « non » rouvre le point avant le code.",
  "glossary": [
    {"term": "tournée", "definition": "Série datée de visites d'entretien (contrôle d'hiver, remplacement de filtres…) décidée pour plusieurs sites."},
    {"term": "fichier de tournées", "definition": "Fichier de données envoyé par le planificateur, qui liste les tournées et les sites concernés, une ligne par couple, avec durée, dates et matériel."},
    {"term": "modèle", "definition": "Visite type paramétrée une fois dans l'application de planning ; la génération la recopie pour chaque ligne du fichier en remplaçant ses variables (site, ville, dates)."},
    {"term": "empreinte", "definition": "Identifiant calculé à partir d'une ligne du fichier, qui relie la ligne à sa visite générée."}
  ],
  "refs": [
    {"code": "D2", "label": "Décision 2 de la spec : l'unité générée depuis le fichier de tournées."},
    {"code": "D10", "label": "Décision 10 de la spec : la mise à jour des visites générées et leur identité."},
    {"code": "O7", "label": "Question ouverte 7 de la spec : le volume d'une génération et son mode, synchrone ou non."}
  ],
  "sections": [
    {
      "key": "A",
      "title": "A — Vos décisions",
      "intro": "Je vérifie seulement que ma transcription est fidèle à ce que vous avez dit.",
      "labels": {"ok": "Fidèle", "ko": "Faux", "talk": "À discuter"},
      "bulk": "Marquer le reste comme fidèle"
    },
    {
      "key": "B",
      "title": "B — Mes choix par défaut",
      "intro": "Les vrais points à trancher. Chaque ligne donne le choix retenu, puis l'alternative.",
      "labels": {"ok": "Choix retenu", "ko": "L'alternative", "talk": "À discuter"},
      "labelsNoAlt": {"ok": "D'accord", "ko": "Pas d'accord", "talk": "À discuter"},
      "bulk": "Accepter le reste",
      "asks": {"context": "Il me manque du contexte", "show": "Montre-moi", "option": "Autre option"}
    },
    {
      "key": "C",
      "title": "C — Ce que vous n'avez pas à valider",
      "readonly": true,
      "html": "<p>Faits vérifiés dans le code, noms de classes, colonnes, index, stratégie de tests, détail des risques. Le prototype, les plans et les revues de code s'en chargent. Si un de ces points contredit A ou B, c'est A ou B qui gagne.</p><p>Affirmations « de mémoire », non vérifiées :</p><ul><li>L'agenda partagé accepte jusqu'à 10 000 visites actives par compte, assez pour un parc de 1 000 sites avec plusieurs tournées simultanées (critère 1 du prototype).</li></ul>"
    }
  ],
  "items": [
    {"id": "A1", "section": "A", "ref": "D2", "rev": 1,
     "text": "L'unité générée est la visite : une visite dans l'agenda partagé par tournée × site, créée à partir du modèle choisi pour la tournée."},
    {"id": "A11", "section": "A", "ref": "D10", "rev": 1,
     "text": "L'identité d'une visite générée est son nom résolu depuis le modèle. Pour réutiliser un modèle sur une nouvelle occurrence d'une tournée, l'utilisateur met la date dans le nom.",
     "consequence": "Corriger une faute dans le nom d'une tournée crée de nouvelles visites. Les anciennes restent à l'agenda, continuent d'occuper un technicien, et s'annulent à la main."},
    {"id": "B2", "section": "B", "group": "Synchronisation", "ref": "implicite dans la spec", "flag": "Jamais discuté", "rev": 1,
     "text": "Pas de reprise d'historique : les comptes rendus d'une visite générée (durée réelle, pièces changées, anomalies) ne remontent dans l'application de planning qu'à partir de la mise en service.",
     "alternative": "Rattacher aux visites générées les comptes rendus des visites créées à la main sur les N jours précédents."},
    {"id": "B8", "section": "B", "group": "Génération", "ref": "D10", "flag": "Jamais discuté", "rev": 1,
     "text": "Ligne modifiée dont la visite existe : la visite est mise à jour, le fichier de tournées fait foi. Les modifications manuelles d'un planificateur sur la durée, les dates, le technicien ou le matériel sont écrasées.",
     "alternative": "Visite modifiée à la main = ligne refusée, signalée dans le rapport de génération.",
     "figure": {"kind": "lanes",
       "claim": "Le choix retenu remet 20 min ; l'alternative garde 30 min et signale la ligne.",
       "lanes": [
         {"label": "Choix retenu", "steps": [{"t": "Agenda", "s": "durée 30 min"}, {"a": "nouveau fichier : 20 min"}, {"t": "Agenda", "s": "durée 20 min"}]},
         {"label": "Alternative", "steps": [{"t": "Agenda", "s": "durée 30 min"}, {"a": "nouveau fichier : 20 min"}, {"t": "Rapport", "s": "ligne refusée"}]}]}},
    {"id": "B12", "section": "B", "group": "Génération", "ref": "D10", "rev": 1,
     "text": "Renommer une visite à la main dans l'agenda partagé ne casse pas le lien avec le fichier : l'empreinte est stockée à la génération, jamais recalculée."},
    {"id": "B5", "section": "B", "group": "Génération", "ref": "D2", "rev": 1,
     "text": "Une ligne du fichier devient une visite générée, enregistrée dans une table à part ; l'empreinte de la ligne y est unique pour un même compte.",
     "alternative": "Ne rien enregistrer à part : retrouver la visite dans l'agenda partagé par son nom à chaque envoi du fichier.",
     "figure": {
       "kind": "mapping",
       "fictive": true,
       "claim": "La ligne d'exemple remplit sept colonnes de la table des visites générées ; le compte est celui de l'utilisateur connecté qui envoie le fichier, le commentaire libre est ignoré, quatre colonnes se remplissent automatiquement, et une même empreinte ne peut exister qu'une fois par compte.",
       "source": {
         "name": "tournees-hiver.csv",
         "header": ["Tournée", "Site", "Ville", "Début", "Fin", "Durée en minutes", "Matériel", "Commentaire"],
         "sample": ["Contrôle d'hiver", "Site Exemple", "Villeexemple", "04/01/2027", "31/01/2027", "20", "filtre, joint", "voir avec le gardien en décembre"]
       },
       "target": {
         "table": "generated_visits",
         "columns": [
           {"name": "id", "type": "bigint unsigned", "nullable": false, "auto": "numéro attribué par la base à la création"},
           {"name": "account_id", "type": "bigint unsigned", "nullable": false},
           {"name": "fingerprint", "type": "char(64)", "nullable": false, "auto": "empreinte calculée à partir de la ligne du fichier"},
           {"name": "round", "type": "varchar(150)", "nullable": false},
           {"name": "site", "type": "varchar(150)", "nullable": false},
           {"name": "city", "type": "varchar(100)"},
           {"name": "starts_on", "type": "date", "nullable": false},
           {"name": "ends_on", "type": "date", "nullable": false},
           {"name": "duration_minutes", "type": "smallint unsigned", "nullable": false},
           {"name": "equipment", "type": "text"},
           {"name": "created_at", "type": "timestamp", "auto": "horodatage posé à la création"},
           {"name": "updated_at", "type": "timestamp", "auto": "horodatage posé à chaque mise à jour"}
         ],
         "keys": [
           {"kind": "clé primaire", "cols": ["id"]},
           {"kind": "unique : une seule visite par empreinte dans un compte", "cols": ["account_id", "fingerprint"]},
           {"kind": "clé étrangère", "cols": ["account_id"], "ref": "accounts.id"}
         ]
       },
       "links": [
         {"from": "Tournée", "to": "round", "how": "tel quel", "stored": "Contrôle d'hiver"},
         {"from": "Site", "to": "site", "how": "tel quel", "stored": "Site Exemple"},
         {"from": "Ville", "to": "city", "how": "tel quel", "stored": "Villeexemple"},
         {"from": "Début", "to": "starts_on", "how": "jour/mois/année lu comme une date", "stored": "2027-01-04"},
         {"from": "Fin", "to": "ends_on", "how": "jour/mois/année lu comme une date", "stored": "2027-01-31"},
         {"from": "Durée en minutes", "to": "duration_minutes", "how": "nombre entier de minutes", "stored": "20"},
         {"from": "Matériel", "to": "equipment", "how": "recopié tel quel", "stored": "filtre, joint"},
         {"from": null, "given": "utilisateur connecté qui envoie le fichier", "to": "account_id", "how": "le compte de l'utilisateur connecté au moment de l'envoi", "stored": "812"}
       ],
       "ignored": [
         {"col": "Commentaire", "why": "texte libre écrit par le planificateur pour ses équipes, que la génération ne lit pas"}
       ]
     }},
    {"id": "B16", "section": "B", "group": "Génération", "ref": "D10", "rev": 1,
     "text": "Quand une ligne disparaît d'un nouvel envoi du fichier sans qu'une ligne renommée la remplace (tournée terminée, site sorti du parc), la visite qu'elle avait générée est suspendue dans l'agenda partagé.",
     "consequence": "La visite reste visible, avec ses comptes rendus, mais elle n'occupe plus de technicien tant que personne ne la réactive.",
     "default": "pause",
     "options": [
       {"key": "pause", "label": "Suspendre", "text": "La visite est suspendue et reste dans l'agenda partagé avec son historique."},
       {"key": "keep", "label": "Laisser active", "text": "La visite reste active et continue d'occuper un technicien jusqu'à sa date de fin."},
       {"key": "delete", "label": "Supprimer", "text": "La visite est supprimée de l'agenda partagé et ne peut plus être réactivée."}
     ]},
    {"id": "B14", "section": "B", "group": "Génération", "ref": "O7", "rev": 2,
     "text": "Génération synchrone, 200 lignes du fichier maximum par requête ; l'appelant découpe (1 000 sites = 5 requêtes).",
     "alternative": "Génération asynchrone avec suivi d'avancement.",
     "reply": "Vous demandiez si un fichier de 1 000 sites passe : oui, l'appelant envoie 5 requêtes."}
  ]
}
```

Every statement belongs to one of three classes, and the class decides what
the human does:

| Class | Content | Buttons |
|---|---|---|
| **A — their decisions** | What the user decided, reformulated in their own words | Fidèle / Faux / À discuter |
| **B — my defaults** | Every choice the document makes that the user never stated. Each line states the default **and its alternative** | Choix retenu / L'alternative / À discuter |
| **C — not theirs to validate** | Facts verified in code, class and column names, tests, risk detail. Read-only section | none |

Item fields: `id` (stable across rounds), `section`, `group`, `ref` (where in
the source, shown as "source : …", each code explained in `refs`; the line
never depends on it), `text`,
`consequence` (what the statement implies for the user), `alternative` (B
only), `options` + `default` (B only, from three options: each
`{key, label, text, figure?}`, `default` is the key of the retained one; it
replaces `alternative`), `figure` (one per line, see Figures), `details`
(collapsed under the line, with an optional `detailsLabel`; the fiche copies it
as "Contexte, non validé"), `reply` (your answer to the reader's note on this
line, one sentence, shown under it), `flag` (e.g. "Jamais discuté"), `sig`
(the line's revision tag, kept by you as "Signatures" says, from everything
the line shows: an old answer is shown as stale, not counted, as soon as the
line changes), `rev`
(only the fallback for answers saved before `sig` existed; no bump needed
otherwise). While the page still holds answers saved without `sig` (a page
published by an earlier version of this skill), raise `rev` on each line you
revise: `sig` cannot mark those answers stale.

A section also carries `asks` unless it is read-only or class A: the keys are
exactly `context`, `show` and `option`, each with a button label. The page
shows them as tags when the reader picks "À discuter", so the reader says what
is missing: context, a picture, or another option.

Source of class A: what the user actually said — the brainstorm transcript,
the handoff, the requirements doc. When none exists, A holds only what the
document explicitly attributes to them; everything else is B.

Writing rules: one falsifiable sentence per line, no justification. Each line
stands alone: it names the thing it is about in words, and every term specific
to the spec is in the glossary. Option labels (J1, J4), decision codes (A1,
B-AUTH-4), other item ids and round history ("au tour 1, vous aviez
choisi…") never appear in anything the page shows — `lede`, `context`,
`group`, `text`, `alternative`, `consequence`, `reply`, `flag`, the `html` of a
read-only section: write what the label stands for. A read-only list may
open an entry with its code in `<b>`, followed by what it says. When a line
reverses a choice the reader made earlier, `consequence` states that choice
in words and why it no longer holds, and `flag` reads "Diffère de votre
réponse précédente". A consequence goes under the line, never
inside it. A B line that has no real alternative gets the D'accord / Pas
d'accord labels (`labelsNoAlt`). Anything you cannot classify as A, B or C
does not belong in the list.

## The page is the conversation

Once published, the page is the only place where you and the reader discuss
its lines. A negative answer or a note asks you to change the page, not to
answer in chat. Every revised line, every question and every new alternative
goes into `items.json`, and you republish the same file path. The reader
approves on the page again. Chat carries one line: the link and the number of
lines to approve again.

The reader approves what the page shows. A point settled in chat is never
approved, the record loses it, and the reader has to ask you to update the
page. When you catch yourself writing a question or a reworded line in chat,
put it in `items.json` instead.

## Figures

A line whose subject is a data shape, a flow or a trade-off gets a `figure`
instead of more prose. A line has at most one `figure`, and an option may carry
its own. A figure is JSON that the page draws; never write HTML. Every figure has
a `kind` and a `claim`. The check ("Checking items.json") rejects a missing
part of a kind.

`mapping` shows where each column of a file lands in a table. `fictive: true`
marks an example figure. The example `items.json` in "The output" holds a full
mapping (B5):

```json
{"kind": "mapping", "fictive": true,
 "claim": "La colonne Nom du fichier remplit le nom du contact ; le commentaire est ignoré.",
 "source": {"header": ["Nom", "Note"], "sample": ["Alice Exemple", "à rappeler"]},
 "target": {"table": "contacts", "columns": [{"name": "name", "type": "varchar(100)"}]},
 "links": [{"from": "Nom", "to": "name", "how": "copié tel quel"}],
 "ignored": [{"col": "Note", "why": "texte libre sans usage"}]}
```

In a `mapping`, every table column needs a link or an `auto` that says in words
who fills it (`"auto": "horodatage posé à la création"`). Every file column is
linked or listed in `ignored` with a `why`. A link with no `from` carries a
`given` that says where the value comes from.

`architecture` shows components on a grid of layers, with labelled arrows:

```json
{"kind": "architecture",
 "claim": "Le formulaire appelle l'API, qui lit la base.",
 "layers": ["Interface", "Serveur"],
 "nodes": [{"id": "ui", "label": "Formulaire", "col": 0, "row": 0},
           {"id": "api", "label": "API", "col": 0, "row": 1}],
 "edges": [{"from": "ui", "to": "api", "label": "envoie la saisie"}]}
```

`compare` sets two or more options side by side, one cell per criterion in
`rows`:

```json
{"kind": "compare",
 "claim": "L'envoi immédiat est plus rapide, l'envoi groupé coûte moins cher.",
 "rows": ["Délai", "Coût"],
 "options": [{"label": "Immédiat", "cells": ["1 minute", "élevé"]},
             {"label": "Groupé", "cells": ["1 heure", "faible"]}]}
```

`lanes` shows how a choice changes a sequence of events: one lane per option,
each a row of nodes (`t`, optional `s`, `dim`) joined by arrows (`a`, may be
empty). A B line whose alternative changes the order or the outcome of a
sequence of events gets a `lanes` figure, one lane per option. An option card
may carry a single-lane `lanes`.

```json
{"kind": "lanes",
 "claim": "Le choix retenu remet 20 min ; l'alternative garde 30 min et signale la ligne.",
 "lanes": [
   {"label": "Choix retenu", "steps": [{"t": "Agenda", "s": "durée 30 min"},
     {"a": "nouveau fichier : 20 min"}, {"t": "Agenda", "s": "durée 20 min"}]},
   {"label": "Alternative", "steps": [{"t": "Agenda", "s": "durée 30 min"},
     {"a": "nouveau fichier : 20 min"}, {"t": "Rapport", "s": "ligne refusée"}]}]}
```

`image` shows a screenshot; `alt` is required. A small image goes in `src` as
a `data:` URI, with the page under the 16 MB artifact limit. A real screenshot
goes in the artifact's asset store (step 4):

```json
{"kind": "image",
 "claim": "L'écran de réglage tel qu'il est aujourd'hui.",
 "src": "data:image/png;base64,iVBORw0KGgo=",
 "alt": "Écran de réglage avec trois champs"}
```

Rules:

- A figure uses neutral colours. The colours of the answers (ok, ko, talk) are
  the reader's alone: a refused value is a label, not a red cell.
- `claim` says in plain words what the figure shows. The fiche keeps it where
  it cannot print the picture, and the cold read checks it like a line.
- If the `claim` alone is enough for the reader to decide, drop the figure.
- The figure sits under the sentence and above the buttons.
- For an existing table, take the mapping's target from the database
  description, not from migrations read by hand.
- A screenshot shows local dev or fictitious data only. Sample values are
  fictitious too: addresses on `example.com`, `example.org` or `example.net`.

## Workflow

1. Triage the document into A / B / C. Reading it for B is where implicit
   choices appear — flag them.
2. Before writing anything, print the whole template ("Writing the page") and
   the whole example `items.json` with `cat` so that you have them in front of
   you. Write `items.json` in the scratchpad, `context` and `glossary` first.
   After every change to `items.json`, print the whole file with `cat` to make
   sure the change is right, and run the full check three times in a row: the
   check is done by reading, and a single pass can miss a rule.
   Check it against every rule of "Checking items.json". The check rejects a
   missing context or glossary, codes and acronyms absent from both
   `glossary` and `known`, references to another line or decision by its
   code, codes in `ref` absent from `refs`, and glossary or `refs` entries no
   line uses. Fix the line, do not silence the check.
3. Cold-read test (optional when the spec is short or clear enough). The check cannot see lowercase jargon (`mgn`, "jeton
   amont"). Write the fiche of `items.json` with no answers ("Writing the
   fiche") and paste its text into the prompt of a fresh sub-agent — no path,
   no spec, no conversation. The fiche prints the
   figure tables and edge lists, so the sub-agent reads them too. Tell it who reads the
   page (e.g. "a developer who knows the product and the stack, but
   was not in the session") and ask it for three lists: the terms in the
   lines that only the session explains or that it could read two ways, the
   lines whose subject it cannot state in one sentence, and the glossary
   entries that reader does not need. Remove the unneeded entries, rewrite,
   and check again. For thoroughness, run the cold-read test once per section of
   `items.json`, with a new sub-agent each time, one after the other, and wait
   for each before starting the next. Never write a definition from guesswork: ask the user for the
   facts the session never gave, in chat.
4. Sign each line ("Signatures"), then write `page.html` in the scratchpad
   from the template ("Writing the page"). Load the
   `artifact-capabilities` skill, then publish with the Artifact tool,
   `capabilities: {"db": {}, "comments": {}}`, `icon: "check"` (the tool adds the doctype and body
   wrapper; the file deliberately has none). Tell the user:
   - answer the exceptions only, then use the section's "rest" link
     ("Accepter le reste"); "Annuler" undoes it for 6 s;
   - the filters "À traiter" and "Exceptions" shorten the list;
   - keys: j / k (or → / ←) for the next or previous line, 1 2 3 to answer,
     e for the next line to answer, n for a note; the floating bar at the
     bottom of the line does the same;
   - the ⓘ button next to the title reopens the context; it opens by
     itself while no line is answered;
   - a note opens on "Faux", "L'alternative" or "À discuter";
   - when done, press "Envoyer mes réponses à Claude" at the bottom of the
     list column.
   Without the artifact database, the send button stays hidden: the user
   copies the recap with the icon next to "Récapitulatif"
   ("Copier le récapitulatif") and pastes it in the conversation. The
   page is light only, whatever the claude.ai theme. Post the link
   only once `ArtifactComments`, action `watch` with no `url`, shows the
   page "connected" with "auto-replies armed": until then the button stays
   hidden.

   For an `image` stored as an asset: give `src` a placeholder `data:` URI so
   the check passes, and publish with `capabilities: {"db": {}, "comments": {}, "assets": {}}`.
   Then upload each image with the Artifact tool (`url`, `file_path`,
   `asset: true`); the result gives a `/_blob/<id>` URL. Set `src` to that URL
   verbatim, write the page again and republish the same `file_path`, without
   `capabilities`. Limits: 20 MiB per image, 2 MiB per SVG.
5. Wait. The page's send button posts a comment sent to Claude. It reaches
   you as an `artifact-auto-react` task notification naming the thread: that
   notification is the reader saying they are done, so read the answers and
   go on to step 6. The platform has already replied in that thread: do not
   reply again, resolve it once the answers are read. For a reader who
   cannot edit the page, the button stays hidden and the page asks them to
   tell you they are done. Read answers back with `ArtifactData`, action
   `list`,
   `collection: "answers"`, the artifact `url`, and `out_dir` set to a
   scratchpad folder. Each item is `answers/<id>.json` with `choice`
   (`ok|ko|talk`), `pick` (the key of a non-default option; then `choice` is
   `ko`), `ask` (`context|show|option`, set with "À discuter"), `note`, `sig`
   and `rev`. If the page reported "Enregistrement local
   uniquement", the user pastes the recap copied with "Copier le
   récapitulatif" instead.
6. Answer each exception on the page:
   - A, `ko`: rewrite `text` from the note.
   - B, `ko`: the alternative becomes the choice. Swap `text` and
     `alternative`, and rewrite `consequence`.
   - `talk`, or a note you cannot act on alone: write your question as a B
     line, with your proposed answer in `text` and the other option in
     `alternative`. For a fact only the reader knows, write "Je suppose …"
     with `labelsNoAlt`. A new line gets a new `id`. The original line either
     gets a `reply` that points in words to the new line, or disappears when
     the new line replaces it.
   - `talk` with an `ask`: `context` → add `details` or a glossary entry;
     `show` → add a `figure`; `option` → add an option or a new line.
   - A non-default `pick`: that option becomes `default`; rewrite
     `consequence`.
   - A note that needs only an answer, not a new wording: fill `reply` and
     leave `text` as it is.
   - Every line you touch gets a `reply` that answers the note in words.
     Raise its `sig` ("Signatures"), so the old answer shows as stale. If the
     page still holds answers saved without `sig`, raise `rev` on each revised
     line as well.

   Republish the same file path (answers persist by `id`), post the link and
   the count of lines to approve again, and go back to step 5. Stop when a
   round ends with no exception and no stale line.
7. Write back: write the fiche of `items.json` with the answers of
   `<out_dir>` ("Writing the fiche") to
   `docs/superpowers/specs/<date>-<topic>-validation.md`. Do not write it while
   an exception has no revision or a revised line has no new answer: go back
   to step 6. Then fix the source document. The fiche wins over the document;
   commit both together.

The page's UI strings are French; change them in the template if the user
reads another language.

## Common mistakes

- Grouping by theme only, with no A/B split: the user cannot tell "check my
  transcription" from "make a decision", and re-reads everything.
- A default without its alternative: the user has to invent what "no" means.
- Treating silence as approval without the explicit "rest" action: the record
  then cannot distinguish "agreed" from "never looked".
- Asking the user to paste answers when the artifact database is available.
- Answering an exception in chat: the reader never approves the outcome, and
  has to ask for the page to be updated.
- A figure in the answer colours (ok, ko, talk): the reader takes a cell for
  an answer.
- A figure without `claim`: the fiche and a reader who skips the picture lose
  what it shows.
- A `compare` with uneven options: every option needs one cell per row.
- A real customer value in a sample row or a screenshot: the page is published.
- Writing lines in the session's shorthand: the author holds the context, so
  the jargon is invisible to them. The cold-read test exists for that.
- A glossary that defines the stack and the company's services: the three
  entries the reader needs drown among thirty they skip.

## Checking items.json

Read `items.json` and verify every rule below yourself. Collect every failure,
fix the lines, and check again until none fails. Never sign, write the page or
write the fiche from a file that fails. A rule marked "stop" ends the checks
of its scope; every other rule is checked even after a failure.

Terms used below:

- **Empty**: absent, `null`, `""`, `[]`, `{}`, `0` or `false`. **Blank**:
  empty or only whitespace.
- **Plain text** of a value: replace each `</p>` or `</li>` followed (after
  optional whitespace) by more text with one space, then remove every HTML
  tag, except `<code>` and `</code>`, which become a backtick.
- **Tokens** of a value: in its plain text, every run of letters, digits,
  `_` and `-`, with leading and trailing `-` trimmed.
- **Code**: a token whose first character is an uppercase letter, with no
  lowercase letter, at least 2 characters long, and holding a digit or at
  least two uppercase letters (`D10`, `MCP`, `B-AUTH-4`; not `A`, not `Décision`).

### Top level

- Any entry of `sections` that is not an object: stop, the only error is
  "sections must be a list of objects {key, title, …}".
- `title` is not empty.
- `slug` is not empty (it isolates the page's local storage).
- The plain text of `context` is not blank.
- `glossary` is a list (`[]` is allowed).
- `known`, when not empty, is a list of strings.

### Lines

For each item:

- `id` matches `^[A-Za-z0-9_-]+$` entirely (a missing `id` fails).
- No other item has the same `id`.
- `section` is the `key` of a section, and that section is not `readonly`.
- `text` is not empty.
- `rev`, when present, is an integer.
- A non-empty `figure` passes "Figures" below.
- Non-empty `options` pass "Options" below.

### Asks

For each section that is not `readonly` and whose `key` is not `A`:

- `asks` is a non-empty object; otherwise report it (add `asks` with the three
  keys `context`, `show`, `option`, each with its button label) and skip the
  two rules below for this section.
- Every key of `asks` is `context`, `show` or `option`.
- `asks.context`, `asks.show` and `asks.option` are each not blank.

### Options

For a line with `options`:

- At least three options: two options are written with `text` and
  `alternative`.
- Every option has a non-empty `key`, and no two keys are equal.
- `default` is the `key` of one option.
- The line has no `alternative`: the options replace it.
- Every option has a non-empty `label` and a non-empty `text`.
- An option's non-empty `figure` passes "Figures", as an option figure.

### Figures

- The figure is an object; otherwise stop.
- `kind` is one of `architecture`, `compare`, `image`, `lanes`, `mapping`;
  otherwise stop with this error alone.
- The plain text of `claim` is not blank.
- The parts of the kind are not empty: `mapping`: `source.header`,
  `target.columns`, `links`; `architecture`: `layers`, `nodes`, `edges`;
  `compare`: `rows`; `lanes`: `lanes`. If one is empty, report each empty
  part and stop: the rules of the kind below do not run.
- `image`: `src` and `alt` are not empty.

`mapping`:

- `source.sample` has as many values as `source.header` (a missing `sample`
  has none).
- Every sample value that contains `@` ends, trimmed and lowercased, with
  `example.com`, `example.org` or `example.net`.
- Every entry of `target.columns` has a non-empty `name`.
- Every entry of `target.keys` has a non-empty `kind` and non-empty `cols`,
  each of them a `name` of `target.columns`.
- Every link whose `from` is present and not `null` has that `from` in
  `source.header`. Every link whose `from` is absent or `null` has a
  non-empty `given`. Every link's `to` is a `name` of `target.columns`.
- Every column of `source.header` is the `from` of a link or the `col` of an
  `ignored` entry.
- Every `ignored` entry has a non-empty `col` that is in `source.header`
  (a missing `col` and an unknown `col` are two different errors), and a
  non-empty `why`.
- Every entry of `target.columns` is the `to` of a link or has a non-empty
  `auto`.

`architecture`:

- No two nodes have the same `col` and `row`.
- Every entry of `layers` is a non-blank string.
- Every node has a non-empty `id` and a non-empty `label`; its `col` is an
  integer >= 0 (not a boolean); its `row` is an integer >= 0 and lower than
  the number of layers.
- Every edge has a `from` and a `to` that are node ids, a `from` different
  from its `to`, and a non-empty `label`.

`compare`:

- At least two `options`.
- Every option has a non-empty `label` and exactly as many `cells` as `rows`.

`lanes`:

- `lanes` is a list of objects; otherwise stop.
- At least two lanes, except in an option figure: a single lane only shows in
  an option.
- Every lane has a non-blank string `label`.
- Every step of a lane's `steps` (a `steps` that is not a list has no steps)
  is a node, an object with a non-empty `t`, or an arrow, an object whose `a`
  is a string, possibly empty. A step with a non-empty `t` is a node even if
  it has an `a`. Any other step is an error.
- Every lane has at least two nodes.
- No two arrows follow each other, counting only the steps that are nodes or
  arrows.

### Standalone lines

- Every glossary entry that is an object has a non-empty `term` and a
  non-empty `definition`. Entries that are not objects are ignored by every
  glossary rule.
- **Defined** tokens: `API`, `URL`, `HTTP`, `HTTPS`, `JSON`, `OK`, `IA`,
  `AI`, every entry of `known`, and every token of every glossary `term`.
- **Labels**: every item `id`, and the text inside each `<b>…</b>` of each
  section's `html`, trimmed; keep only the ones that are codes.
- **Scanned fields**: `eyebrow`, `heading`, `lede`, `context`; each section's
  `intro`, and its `html` with every `<b>…</b>` removed; each item's `group`,
  `text`, `alternative`, `consequence`, `reply`, `flag`, `details`; each
  option's `label` + " " + `text`; and the text parts of every item figure
  and option figure: `claim` and `caption`, plus for `mapping` each link's
  `how` and `given`, each `ignored` entry's `why`, each target column's
  `auto`, each target key's `kind`; for `architecture` each layer, each
  node's `label` + " " + `sub`, each edge's `label`; for `compare` each row,
  each option's `label` and each cell; for `lanes` each lane's `label`, each
  node's `t` + " " + `s`, each arrow's `a`; for `image` the `alt`. Not
  scanned: column and table names, types, sample and stored values, `ref`,
  `detailsLabel`, section titles, button labels, glossary definitions,
  `refs` labels.
- In each scanned field, take each distinct token once. A token that is a
  label is an error: the field refers to that line or entry by its code;
  write what it says. Otherwise a code that is not defined is an error: it is
  in neither `glossary` nor `known`; define it if it belongs to the spec, add
  it to `known` if the reader knows it, or write it in words.
- Every glossary `term`, lowercased, appears as a substring of the lowercased
  plain text of all scanned fields together with the plain text of every
  section's full `html`; otherwise it appears nowhere: remove it.

### Refs

- `refs`, when not empty, is a list; otherwise stop the refs rules.
- Every entry of `refs` is an object with a non-empty `code` and a non-empty
  `label`.
- Every token of an item's `ref` that is a code is the `code` of a `refs`
  entry; otherwise say in `refs` which part of the spec it points to.
- Every `code` of `refs` is a token of some item's `ref`; otherwise remove it.

## Signatures

A line's `sig` changes as soon as what the line shows changes, so an answer
saved under an older `sig` shows as stale on the page and in the fiche, and
stops counting. It covers, for that line:

- each of `text`, `alternative`, `options`, `default`, `consequence`,
  `reply`, `details`, `detailsLabel`, `figure`, `flag`, `ref`, `group` that
  is not empty, including everything nested in `options` and `figure`;
- the button labels the line gets: its section's `labelsNoAlt` when the line
  has no `alternative` and the section has `labelsNoAlt`, otherwise the
  section's `labels`, otherwise D'accord / Pas d'accord / À discuter;
- its section's `asks`.

It covers nothing else: not `id`, `section`, `rev`, the page fields, nor the
other lines.

Without a script you cannot compute a content hash reliably, so `sig` is a
revision tag that you write and keep in `items.json`:

- Every new line gets `"sig": "v1"`.
- Before you write the page, compare each line with the version last
  published. When any covered part of a line has changed, raise its tag by
  one (`v1` → `v2`). When you change a section's `labels`, `labelsNoAlt` or
  `asks`, raise the tag of every line of that section.
- Never lower a tag and never reuse an old one, even when a line goes back to
  an earlier wording: the old answer then stays stale, and the reader answers
  again.
- A saved answer is current when its `sig` equals the line's tag.

The tag is only as reliable as your comparison: a covered change you forget
to tag leaves an old answer counted on a line the reader never saw in that
form. Two runs on the same `items.json` may also produce different tags; only
equality with the saved answers matters.

## Writing the fiche

The fiche is the markdown record of `items.json`, with the answers when you
have them. Write it yourself with your file-writing tool. In what follows,
`P(x)` is the plain text of `x` ("Checking items.json").

### Reading the answers

The answers are the files `<out_dir>/answers/<id>.json`, one per answered
line; the file name without `.json` is the line's `id`. A file's answer is
its `data` object when it has one, otherwise the whole file.

An answer is **stale** when its `sig` is not empty and differs from the
line's `sig`; when its `sig` is empty, it is stale when its `rev` is present
and differs from the line's `rev` (1 when absent).

The **answer label** of a line: when the line has `options` and the choice
is not `talk`, the `label` of the option whose `key` is the answer's `pick`,
or `default` when `pick` is empty (the key itself when no option matches);
otherwise the line's button label for the choice (see "Signatures" for which
labels apply), or the choice itself when the labels lack it.

### Refusal

With answers (step 7), do not write the fiche while one of these holds; list
them and go back to step 6. Only answers with a non-empty `choice` count.

- A stale answer: the line changed and has not been approved again on the
  page; wait for the answer.
- An answer whose choice is `ko` or `talk` and that is not stale: « answer
  label » has no follow-up on the page; revise the line, fill `reply`,
  republish.

Without answers (step 3), never refuse.

### Layout

Write these lines in this order. "Blank" is an empty line.

```
# {title}
Blank
*{eyebrow}*                       (only when eyebrow is not empty, raw, then Blank)
P(lede)                           (only when lede is not empty, then Blank)
## Contexte
Blank
P(context), trimmed
Blank
## Glossaire                      (only when glossary is not empty)
Blank
- **{term}** : P(definition)      (one per entry)
Blank
## Références de la spec         (only when refs is not empty)
Blank
- **{code}** : P(label)           (one per entry)
Blank
Réponse vide = ligne non traitée. La fiche gagne sur le document qu'elle valide.
Blank
```

Then, for each section in order:

```
## {section title}
Blank
{intro}                           (only when intro is not empty, raw, then Blank)
```

A `readonly` section then holds `P(html)`, trimmed, then Blank, and nothing
more. Any other section lists its lines, in `items` order:

- **Group heading.** When the line has a non-empty `group` that differs from
  the last group heading written in this section, write `### {group}` then
  Blank, preceded by a Blank when the line above is not blank. A line with no
  group writes no heading and does not reset the last group.
- **Line**: `- **{id}.** P(text)`, followed by ` *({ref})*` when `ref` is not
  empty, then ` — _{flag}_` when `flag` is not empty (`ref` and `flag` raw).
- The figure, when there is one, in the figure layout below.
- `  - Conséquence : P(consequence)` when not empty.
- `  - Sinon : P(alternative)` when not empty.
- For each option: `  - Option P(label) : P(text)`, with ` (choix retenu)`
  right after the label when its `key` is `default`. When the option has a
  figure, its figure layout follows, each non-blank line indented by two more
  spaces.
- `  - Réponse à la note : P(reply)` when not empty.
- `  - Contexte, non validé : P(details)` when not empty (`detailsLabel` is
  not printed).
- The answer, when there is one for this `id`:
  - with a non-empty `choice`: `  - **Réponse : {answer label}**`, then
    ` (ligne modifiée depuis — à revalider)` when it is stale, then
    ` [{button label of the ask}]` when `ask` is not empty (the section's
    `asks` value for that key, or the key itself), then ` — {note}` when
    `note` is not empty (raw);
  - with an empty `choice` and a non-empty `note`: `  - Note : {note}`.

After the last line of the section, write Blank.

At the end, remove trailing whitespace and blank lines, and end the file
with exactly one newline.

### Figure layout

First `  - **Ce que montre la figure** : P(claim)`, then
`  - P(caption)` when `caption` is not empty. Then, by kind:

- `mapping`: a table with the header `Colonne CSV | Valeur lue | Traitement |
  Colonne | Type | Enregistré`, then these rows:
  - one per link, in order: the `from`, or `({given})` when `from` is absent
    or `null`; the sample value at the position of `from` in
    `source.header` (empty when none); `how`; `to`; the type of the `to`
    column; `stored`. Missing values are empty cells.
  - one per target column with a non-empty `auto`, in column order: `—`,
    empty, the `auto`, the `name`, the column type, empty.
  - one per `ignored` entry: its `col`, its sample value, `ignorée : {why}`,
    `—`, empty, empty.
  - one per entry of `target.keys`: `—`, empty, its `kind`, its `cols` joined
    with `, `, its `ref` (empty when absent), empty.

  The column type is its `type` (empty when absent) followed by ` · not null`
  when `nullable` is `false`, otherwise ` · nullable` (also when `nullable`
  is absent).
- `compare`: a table with the header `Critère` then each option's `label`;
  then one row per entry of `rows`: the criterion, then each option's cell at
  that position.
- `architecture`: one line per edge, numbered from 1:
  `    {n}. {label of from node} → {label of to node} : P(edge label)`,
  followed by ` (asynchrone)` when the edge has a true `async`.
- `lanes`: one line per lane: `    - P(lane label) : ` followed by the
  plain text of its steps joined with ` → `. A node prints `t`, or
  `t (s)` when `s` is not empty; an arrow prints `a`; an empty arrow is
  skipped.
- `image`: `  - Image non reproduite dans la fiche (P(alt)) : voir la page publiée.`

A table is written as: Blank; `    | ` + the header cells joined with ` | `
+ ` |`; `    |` followed by `---|` once per column; each row in the same form
as the header; Blank. Each cell is the plain text of the value (a number
written as is, `null` as empty), with `|` written `\|` and each newline
replaced by a space.

## Writing the page

Write `page.html` yourself, with your file-writing tool, from the template
below:

1. `items.json` passes the check and every line carries its `sig`.
2. Every line without `rev` gets `"rev": 1`.
3. Serialize the whole `items.json` object as JSON on one line: keys in file
   order, `", "` between elements, `": "` after each key, non-ASCII
   characters written as they are (no `\u` escapes). Then replace every `</`
   in that text with `<\/`, so that no value can close the script.
4. Copy the template below byte for byte, with two replacements, in this
   order:
   - replace `__TITLE__` (once, in `<title>`) with the `title` value as it
     is, not escaped;
   - replace the whole marker `/*__CONFIG__*/{}/*__END__*/` (once, in
     `const CONFIG = …;`) with the serialized JSON. The comment markers go
     too: the line becomes `const CONFIG = {…};`. A `__TITLE__` inside the
     JSON stays as it is.

   Nothing else changes: no doctype, no `<html>` or `<body>` wrapper (the
   Artifact tool adds them), nothing reformatted, nothing left out.

```html
<title>__TITLE__</title>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400..700&display=swap">
<style>
:root{
  --page:#F3F4F6; --surface-frame:#FFFFFF; --surface-frame-tint:#F9FAFB; --surface-raised:#FFFFFF; --surface-sunken:#F0F1F3; --surface-hover:#F3F6FC; --surface-selected:#E8EFFC;
  --ink:#1F2328; --ink-muted:#57606A; --ink-on-accent:#FFFFFF; --line:#E1E4E8; --border-control:#8C959F;
  --accent:#2457C5; --accent-hover:#1B4499; --accent-soft:#DFE8FB; --accent-soft-ink:#1B4499; --focus-ring:#2457C5;
  --positive-ink:#1A7F37; --positive-soft:#EAF7ED; --critical-ink:#B3261E; --critical-soft:#FCEEED; --warning-ink:#8A5A00; --warning-soft:#FFF8E1;
  --overlay-shadow-key:rgb(31 35 40 / .18); --overlay-shadow-ambient:rgb(31 35 40 / .08);
  --shadow-overlay:0 12px 32px -8px var(--overlay-shadow-key),0 2px 6px var(--overlay-shadow-ambient);
  --sans:"Inter",system-ui,-apple-system,"Segoe UI",sans-serif;
  --mono:ui-monospace,SFMono-Regular,Menlo,monospace;
  color-scheme:light;
}
/* Light only: the page ignores the host and system dark themes. */
@media (prefers-contrast: more){
  :root:not([data-contrast="less"]){
  --page:#F3F4F6; --surface-frame:#FFFFFF; --surface-frame-tint:#FFFFFF; --surface-raised:#FFFFFF; --surface-sunken:#E5E7EB; --surface-hover:#E1E9FA; --surface-selected:#CBDAF8;
  --ink:#0D1117; --ink-muted:#32383F; --ink-on-accent:#FFFFFF; --line:#8C959F; --border-control:#57606A;
  --accent:#173B87; --accent-hover:#102B63; --accent-soft:#C5D5F6; --accent-soft-ink:#102B63; --focus-ring:#000000;
  --positive-ink:#0F5323; --positive-soft:#CDEFD5; --critical-ink:#8C1D18; --critical-soft:#F9DEDC; --warning-ink:#5F3E00; --warning-soft:#FFEDB3;
  --overlay-shadow-key:rgb(13 17 23 / .28); --overlay-shadow-ambient:rgb(13 17 23 / .14);
  color-scheme:light;
  }
}
*{box-sizing:border-box}
html,body{height:100%}
body{margin:0;overflow:hidden;background-color:var(--page);color:var(--ink);font-family:var(--sans);font-feature-settings:"cv11" 1,"ss01" 1;font-size:.875rem;line-height:1.45;padding:16px max(16px,env(safe-area-inset-right)) 16px max(16px,env(safe-area-inset-left))}
.app{height:100%;max-width:1644px;margin:0 auto;display:grid;grid-template-columns:380px minmax(0,1fr);border-radius:24px;overflow:clip;background:var(--surface-frame)}
.side{display:flex;flex-direction:column;min-height:0;min-width:0;background:linear-gradient(var(--surface-frame-tint),var(--surface-frame) 220px) var(--surface-frame)}
.side-head{display:flex;flex-direction:column;gap:12px;padding:16px 16px 0}
.titlerow{display:flex;gap:8px;align-items:flex-start;justify-content:space-between}
.titlerow h1{display:-webkit-box;-webkit-box-orient:vertical;-webkit-line-clamp:2;overflow:hidden}
.ibtn{flex:none;display:inline-grid;place-items:center;width:32px;height:32px;border:0;border-radius:9999px;background:transparent;color:var(--ink-muted);cursor:pointer;padding:0}
.ibtn:hover{background:var(--surface-hover);color:var(--ink)}
.ibtn svg{width:20px;height:20px;fill:none;stroke:currentColor;stroke-width:1.6;stroke-linecap:round;stroke-linejoin:round}
.ibtn[aria-expanded="true"]{background:var(--accent-soft);color:var(--accent-soft-ink)}
#copy .i-ok,#copy.done .i-copy{display:none}
#copy.done .i-ok{display:inline}
#copy.done{color:var(--positive-ink)}
.prog{height:3px;margin:0 -16px;background:var(--line)}
.prog i{display:block;height:100%;width:0;background:var(--accent);transition:width .2s}
.side-foot{border-top:1px solid var(--line);padding:10px 16px 0;display:flex;flex-direction:column;gap:8px}
.side-foot .sync:empty{display:none}
.recap{position:relative}
.recap #copy{position:absolute;top:4px;right:0}
.recap summary{padding-block:10px}
.main{position:relative;display:flex;flex-direction:column;min-height:0;min-width:0}
.main::before{content:"";position:absolute;top:0;bottom:0;left:0;width:1px;background:var(--line);z-index:7}
.pane{position:relative;flex:1;min-height:0}
h1{font-size:1.125rem;font-weight:650;letter-spacing:-.01em;line-height:1.3;margin:0;text-wrap:balance}
h2{font-size:1rem;font-weight:600;margin:0}
h3{font-size:.75rem;font-weight:500;color:var(--ink-muted);margin:0}
p{margin:0}
code{font-family:var(--mono);font-size:.9em;background:var(--surface-sunken);padding:1px 6px;border-radius:8px}
button{font:inherit;color:inherit}
.intro{display:flex;flex-direction:column;gap:2px;min-width:0}
.eyebrow{font-size:.75rem;font-weight:500;color:var(--ink-muted)}
.lede{color:var(--ink-muted);max-width:75ch}
details.box > summary{cursor:pointer;font-size:.875rem;font-weight:600;padding:12px 0;list-style-position:inside}
details.box > div{padding:0 0 12px;display:flex;flex-direction:column;gap:8px}
.pane{container-type:inline-size}
.bar{position:absolute;left:50%;bottom:20px;transform:translateX(-50%);z-index:5;display:flex;align-items:center;gap:2px;padding:4px;border:1px solid var(--line);border-radius:9999px;background:var(--surface-raised);box-shadow:var(--shadow-overlay);white-space:nowrap;max-width:calc(100% - 32px)}
.fbtn{display:inline-flex;align-items:center;gap:6px;min-height:36px;font-size:.8125rem;font-weight:500;border:0;background:transparent;color:var(--ink);padding:0 12px;border-radius:9999px;cursor:pointer}
.fbtn:hover{background:var(--surface-hover)}
.fbtn:disabled{opacity:.45;cursor:default;background:transparent}
.bar .pos{font-size:.8125rem;font-variant-numeric:tabular-nums;color:var(--ink-muted);padding:0 6px;min-width:4.5em;text-align:center}
.bar .sep{width:1px;height:20px;background:var(--line);margin:0 4px}
.bar .keys{font-size:.75rem;color:var(--ink-muted);padding:0 12px 0 8px}
.ctxpanel{position:absolute;inset:0;z-index:6;overflow:auto;overscroll-behavior:contain;background:var(--surface-frame);padding:32px 40px 40px;display:flex;flex-direction:column;gap:16px}
.ctxpanel[hidden]{display:none}
.ctx-head{display:flex;gap:12px;align-items:center;justify-content:space-between}
.ctx-head h2:focus{outline:none}
.ctx-body{display:flex;flex-direction:column;gap:12px;max-width:75ch}
.ctxpanel .primary{align-self:flex-start;margin-top:8px}
.grp{display:flex;gap:8px;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:6px;min-height:32px;font-size:.8125rem;font-weight:500;border:1px solid var(--border-control);background:var(--surface-frame);color:var(--ink);padding:0 12px;border-radius:9999px;cursor:pointer;white-space:nowrap}
.btn:hover{background:var(--surface-hover)}
.btn:disabled{opacity:.45;cursor:default}
.btn[aria-pressed="true"]{background:var(--accent-soft);border-color:var(--accent);color:var(--accent-soft-ink)}
.btn .n{font-weight:600;font-variant-numeric:tabular-nums}
.kbd{font-family:var(--mono);font-size:.75rem;color:var(--ink-muted)}
.primary{display:inline-flex;align-items:center;min-height:32px;font-size:.8125rem;font-weight:500;padding:0 16px;border-radius:9999px;border:1px solid var(--accent);background:var(--accent);color:var(--ink-on-accent);cursor:pointer;white-space:nowrap}
.primary:hover{background:var(--accent-hover);border-color:var(--accent-hover)}
.primary:disabled{opacity:.6;cursor:wait}
.sync{font-size:.75rem;color:var(--ink-muted)}
#list{flex:1;min-height:0;overflow:auto;overscroll-behavior:contain;padding:0 0 12px 8px}
.lsec-head{position:sticky;top:0;z-index:1;background:var(--surface-frame);display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:4px 12px;padding:16px 14px 8px 8px}
.lsec-head b{font-size:1rem;font-weight:600;white-space:nowrap}
.lsec-head .link{white-space:nowrap}
.lsec-head .n{font-weight:500;color:var(--ink-muted);font-variant-numeric:tabular-nums}
.lsec-intro{font-size:.8125rem;color:var(--ink-muted);padding:0 14px 6px 8px}
.link{font-size:.8125rem;background:none;border:0;color:var(--accent);text-decoration:underline;text-underline-offset:3px;cursor:pointer;padding:0;text-align:right}
.lgrp{padding:12px 14px 4px 8px}
.row{display:flex;gap:8px;align-items:baseline;width:calc(100% - 12px);margin-right:12px;min-height:32px;padding:7px 8px;border:0;background:none;text-align:left;cursor:pointer;font-size:.8125rem;font-weight:600;border-radius:12px}
.row:hover{background:var(--surface-hover)}
.row.answered{font-weight:400;color:var(--ink-muted)}
.row[aria-current="true"]{background:var(--surface-selected);color:var(--ink);font-weight:600}
.row .id{font-family:var(--mono);font-size:.75rem;white-space:nowrap}
.row .t1{flex:1;min-width:0;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.row.ro{margin-top:12px}
.st{display:inline-block;width:1.1em;text-align:center;font-weight:600}
.st[data-s="ok"]{color:var(--positive-ink)} .st[data-s="ko"]{color:var(--critical-ink)} .st[data-s="talk"],.st[data-s="stale"]{color:var(--warning-ink)} .st[data-s="none"]{color:var(--ink-muted)}
.chip{font-size:.75rem;font-weight:500;padding:1px 8px;border-radius:9999px;border:1px solid var(--border-control);color:var(--ink-muted);white-space:nowrap}
.empty{padding:16px 14px 16px 8px;color:var(--ink-muted)}
#detail{height:100%;overflow:auto;overscroll-behavior:contain;padding:32px 40px 96px;display:flex;flex-direction:column;gap:24px;min-width:0}
#detail > *{flex-shrink:0}
.meta{display:flex;gap:12px;align-items:center;flex-wrap:wrap;font-size:.8125rem;color:var(--ink-muted)}
.meta .id{font-family:var(--mono);font-weight:600;color:var(--ink)}
.back{display:none}
.text{font-size:1.75rem;font-weight:650;line-height:1.25;letter-spacing:-.02em;max-width:52ch;text-wrap:pretty}
.sub{max-width:75ch;color:var(--ink-muted)}
.sub b{color:var(--ink);font-weight:600}
.stale{color:var(--warning-ink);padding:8px 12px;background:var(--warning-soft);border-radius:12px;max-width:75ch}
.ref{font-family:var(--mono);font-size:.75rem;color:var(--ink-muted)}
.ctl{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.ctl button{min-height:36px;font-size:.8125rem;font-weight:500;border:1px solid var(--border-control);background:var(--surface-frame);color:var(--ink);padding:0 16px;border-radius:9999px;cursor:pointer}
.ctl button:hover{background:var(--surface-hover)}
.ctl button[aria-pressed="true"][data-c="ok"]{background:var(--positive-soft);border-color:var(--positive-ink);color:var(--positive-ink);font-weight:600}
.ctl button[aria-pressed="true"][data-c="ko"]{background:var(--critical-soft);border-color:var(--critical-ink);color:var(--critical-ink);font-weight:600}
.ctl button[aria-pressed="true"][data-c="talk"]{background:var(--warning-soft);border-color:var(--warning-ink);color:var(--warning-ink);font-weight:600}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;max-width:90ch;align-items:stretch}
.card{text-align:left;display:flex;flex-direction:column;gap:4px;padding:12px 14px;border:1px solid var(--border-control);border-radius:16px;background:var(--surface-frame);color:var(--ink);cursor:pointer;min-width:0}
.card:hover{background:var(--surface-hover)}
.card small{font-size:.75rem;font-weight:500;color:var(--ink-muted)}
.card span{color:var(--ink-muted)}
.card[aria-pressed="true"][data-c="ok"]{background:var(--positive-soft);border-color:var(--positive-ink)}
.card[aria-pressed="true"][data-c="ko"]{background:var(--critical-soft);border-color:var(--critical-ink)}
.asks{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.asks span{font-size:.8125rem;color:var(--ink-muted)}
.asks button{min-height:28px;font-size:.8125rem;border:1px dashed var(--border-control);border-radius:9999px;padding:0 12px;background:transparent;color:var(--ink);cursor:pointer}
.asks button[aria-pressed="true"]{border-style:solid;border-color:var(--warning-ink);color:var(--warning-ink);background:var(--warning-soft);font-weight:600}
textarea{font:inherit;width:100%;max-width:75ch;min-height:64px;resize:vertical;padding:10px 12px;border:1px solid var(--border-control);border-radius:12px;background:var(--surface-frame);color:var(--ink)}
:focus-visible{outline:2px solid var(--focus-ring);outline-offset:2px}
#detail:focus{outline:none}
.plain{display:flex;flex-direction:column;gap:8px;max-width:75ch;color:var(--ink-muted)}
.plain ul{margin:0;padding-left:20px;display:flex;flex-direction:column;gap:4px}
#recap{min-height:160px;max-height:40vh;font-family:var(--mono);font-size:.8125rem;max-width:none}
.err{color:var(--critical-ink);font-size:.8125rem;padding:8px 40px 0}
.lanes{display:flex;flex-direction:column;gap:12px}
.lane{display:grid;grid-template-columns:7.5rem minmax(0,1fr);gap:12px;align-items:center}
.lane-l{font-size:.75rem;font-weight:500;color:var(--ink-muted)}
.flow{display:flex;align-items:center;gap:8px;width:max-content;padding-block:2px}
.flow .node{display:flex;flex-direction:column;gap:1px;padding:8px 12px;border:1px solid var(--border-control);border-radius:12px;background:var(--surface-frame);white-space:nowrap}
.flow .node.dim{border-style:dashed;color:var(--ink-muted)}
.flow .node small,.flow .arrow small{font-size:.75rem;color:var(--ink-muted)}
.flow .arrow{display:flex;flex-direction:column;align-items:center;color:var(--ink-muted);font-size:1.25rem;line-height:1;min-width:3rem}
.flow .arrow small{line-height:1.3;white-space:nowrap}
.choices{display:flex;flex-direction:column;gap:12px}
.card.rec{background:var(--surface-selected)}
.card b{font-weight:600}
.term{font:inherit;color:inherit;background:none;border:0;padding:0;cursor:help;text-decoration:underline dotted var(--accent);text-decoration-thickness:2px;text-underline-offset:4px}
.pop{position:fixed;z-index:30;max-width:min(360px,calc(100vw - 32px));background:var(--surface-raised);color:var(--ink);border:1px solid var(--line);border-radius:16px;padding:12px 14px;display:flex;flex-direction:column;gap:4px;box-shadow:var(--shadow-overlay)}
.pop[hidden]{display:none}
.lgloss{display:flex;flex-direction:column;gap:12px;padding-top:24px;border-top:1px solid var(--line);max-width:90ch}
.lgloss dl{margin:0;display:grid;grid-template-columns:minmax(6rem,max-content) 1fr;gap:8px 16px}
.lgloss dt{font-weight:600}
.lgloss dd{margin:0;color:var(--ink-muted)}
.lgloss .link{align-self:flex-start;text-align:left}
.toast{position:fixed;left:50%;bottom:96px;transform:translateX(-50%);z-index:20;display:flex;gap:16px;align-items:center;background:var(--ink);color:var(--surface-frame);padding:10px 16px;border-radius:16px;box-shadow:var(--shadow-overlay);max-width:calc(100vw - 32px)}
.toast[hidden]{display:none}
.toast button{min-height:28px;background:none;border:0;color:inherit;font-weight:600;text-decoration:underline;cursor:pointer}
/* figures: neutral by design, never the answer colours */
.fig{margin:0;display:flex;flex-direction:column;gap:12px;border:1px solid var(--line);border-radius:16px;padding:16px;background:var(--surface-frame);min-width:0;max-width:100%}
.fig .fict{font-size:.75rem;font-weight:500;color:var(--ink-muted)}
.fig figcaption{max-width:68ch;display:flex;flex-direction:column;gap:4px}
.fig figcaption b{font-weight:600}
.fig figcaption .cap{font-size:.8125rem;color:var(--ink-muted)}
.scroll{overflow-x:auto;max-width:100%;min-width:0}
table.map,table.cmp{border-collapse:collapse;font-size:.8125rem;width:100%}
.map th,.map td,.cmp th,.cmp td{padding:8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
.map thead th,.cmp thead th{font-size:.75rem;font-weight:500;color:var(--ink-muted)}
.map tr.grp th{font-size:.75rem;font-weight:500;color:var(--ink-muted);padding-top:16px}
.map .col,.map .val{font-family:var(--mono);font-size:.75rem;white-space:nowrap}
.map .type{display:block;font-family:var(--mono);font-size:.75rem;color:var(--ink-muted)}
.map .given{font-style:italic;color:var(--ink-muted)}
.map tbody.auto td,.map tbody.ign td{color:var(--ink-muted)}
.map tbody.ign td{font-style:italic}
.map td.to{white-space:nowrap}
.cmp th:first-child,.cmp td:first-child{width:26%;color:var(--ink-muted)}
.cmp thead th small{display:block;font-family:var(--mono);font-weight:400}
.cmp thead th b{display:block;color:var(--ink);font-size:.8125rem;font-weight:600}
.arch svg{display:block;width:100%;height:auto;min-width:560px;color:var(--ink)}
.arch .ly{fill:var(--ink-muted);font-size:11px;font-weight:500;font-family:var(--sans)}
.arch .sep{stroke:var(--line);stroke-dasharray:2 4}
.arch .nd{fill:var(--surface-frame);stroke:var(--border-control);stroke-width:1}
.arch .nt{fill:var(--ink);font-size:12.5px;font-weight:600;font-family:var(--sans)}
.arch .ns{fill:var(--ink-muted);font-size:10.5px;font-family:var(--sans)}
.arch .ln{fill:none;stroke:var(--ink-muted);stroke-width:1.3}
.arch .ln.async{stroke-dasharray:5 4}
.arch .ah{fill:var(--ink-muted)}
.arch .lbg{fill:var(--surface-frame)}
.arch .lb{fill:var(--ink);font-size:11px;font-family:var(--sans)}
.arch .edges{display:none;margin:0;padding-left:20px}
.arch .legend{font-size:.75rem;color:var(--ink-muted)}
.imgbox{border:1px solid var(--line);border-radius:8px;overflow:hidden;background:var(--surface-frame);max-width:560px}
.imgbox img{display:block;width:100%;height:auto}
details.more{max-width:68ch}
details.more summary{cursor:pointer;color:var(--accent);font-size:.8125rem;font-weight:500}
details.more div{color:var(--ink-muted);padding:8px 0 0;margin-top:6px;display:flex;flex-direction:column;gap:8px}
@media (max-width:600px){
  .map thead{display:none}
  .map tr{display:grid;grid-template-columns:1fr;padding:8px 0;border-bottom:1px solid var(--line)}
  .map td{border:0;padding:1px 0}
  .map td::before{content:attr(data-l) " : ";color:var(--ink-muted);font-size:.75rem;font-style:normal;font-family:var(--sans)}
  .map td.to{white-space:normal}
}
@media (max-width:480px){.arch .scroll{display:none}.arch .edges{display:block}}
@container (max-width:760px){.bar .keys{display:none}}
@container (max-width:560px){.bar .lbl{display:none}}
@container (max-width:380px){.bar .kbd{display:none}}
@media (max-width:900px){
  html,body{height:auto}
  body{overflow:visible}
  .app{height:auto;display:flex;flex-direction:column;padding:0 16px;overflow:visible}
  .side{display:contents}
  .side-head{order:1;padding:16px 0 12px}
  .main{order:2}
  #list{order:3;overflow:visible;padding:0}
  .side-foot{order:4;padding:0}
  .main::before{display:none}
  .bar{position:fixed;bottom:calc(16px + env(safe-area-inset-bottom))}
  .err{padding-inline:0}
  .app.show-detail #list{display:none}
  .app:not(.show-detail) .pane{display:none}
  .pane{position:static}
  #detail{height:auto;overflow:visible;padding:20px 0 96px}
  .ctxpanel{position:fixed;z-index:25;padding:20px max(16px,env(safe-area-inset-right)) 32px max(16px,env(safe-area-inset-left))}
  .back{display:inline-flex;align-self:flex-start}
  .text{font-size:1rem;font-weight:600;letter-spacing:0;line-height:1.45}
  .lane{grid-template-columns:minmax(0,1fr);gap:6px}
  .lsec-head{position:static}
  .lsec-head,.lsec-intro,.lgrp,.empty{padding-left:0}
}
@media (prefers-reduced-motion:no-preference){.card:active,.btn:active,.primary:active{transform:scale(.97);transition:transform .15s}}
</style>

<div class="app" id="app">
  <div class="side">
    <header class="side-head">
      <div class="titlerow">
        <h1 id="heading"></h1>
        <button type="button" class="ibtn" id="ctx-open" data-ctx="open" aria-controls="ctxpanel" aria-expanded="false" aria-label="Contexte" title="Contexte"><svg viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="7.5"/><path d="M10 9v5M10 6.2v.1"/></svg></button>
      </div>
      <span class="grp filters" role="group" aria-label="Filtrer la liste">
        <button type="button" class="btn" id="f-all" data-f="all" aria-pressed="true">Toutes <span class="n" id="n-all">0</span></button>
        <button type="button" class="btn" id="f-todo" data-f="todo" aria-pressed="false">À traiter <span class="n" id="n-todo">0</span></button>
        <button type="button" class="btn" id="f-exc" data-f="exc" aria-pressed="false">Exceptions <span class="n" id="n-exc">0</span></button>
      </span>
      <div class="prog" id="prog" role="progressbar" aria-label="Lignes traitées" aria-valuemin="0" aria-valuenow="0"><i id="prog-fill"></i></div>
    </header>
    <nav id="list" aria-label="Lignes à valider"></nav>
    <div class="side-foot">
      <p class="sync" id="sync" role="status">Connexion à l'enregistrement…</p>
      <span id="send-wrap" hidden><button type="button" class="primary" id="send">Envoyer mes réponses à Claude</button></span>
      <div class="recap">
        <details class="box" id="recap-box">
          <summary>Récapitulatif</summary>
          <div>
            <p class="sub">Généré à partir de vos réponses. Si l'enregistrement n'est pas disponible, copiez ce texte dans la conversation.</p>
            <textarea id="recap" readonly aria-label="Récapitulatif"></textarea>
          </div>
        </details>
        <button type="button" class="ibtn" id="copy" aria-label="Copier le récapitulatif" title="Copier le récapitulatif"><svg class="i-copy" viewBox="0 0 20 20" aria-hidden="true"><rect x="7" y="7" width="9.5" height="9.5" rx="2"/><path d="M13 7V5a1.5 1.5 0 0 0-1.5-1.5h-6A1.5 1.5 0 0 0 4 5v6a1.5 1.5 0 0 0 1.5 1.5H7"/></svg><svg class="i-ok" viewBox="0 0 20 20" aria-hidden="true"><path d="M4.5 10.5l3.5 3.5 7.5-8"/></svg></button>
      </div>
    </div>
  </div>
  <div class="main">
    <p class="err" id="err" role="alert" hidden></p>
    <div class="pane">
      <main id="detail" tabindex="-1"></main>
      <div class="bar" id="bar" role="group" aria-label="Navigation entre les lignes">
        <button type="button" class="fbtn" id="nav-prev" title="Ligne précédente (k ou ←)" aria-label="Ligne précédente"><span aria-hidden="true">←</span><span class="lbl">Précédente</span><span class="kbd" aria-hidden="true">k</span></button>
        <span class="pos" id="pos" aria-live="polite"></span>
        <button type="button" class="fbtn" id="nav-next" title="Ligne suivante (j ou →)" aria-label="Ligne suivante"><span class="lbl">Suivante</span><span aria-hidden="true">→</span><span class="kbd" aria-hidden="true">j</span></button>
        <span class="sep" aria-hidden="true"></span>
        <button type="button" class="fbtn" id="nav-todo" title="Prochaine ligne à traiter (e)" aria-label="Prochaine ligne à traiter"><span aria-hidden="true">⇥</span><span class="lbl">À traiter</span><span class="kbd" aria-hidden="true">e</span></button>
        <span class="keys" aria-hidden="true"><span class="kbd">1</span> <span class="kbd">2</span> <span class="kbd">3</span> répondre · <span class="kbd">n</span> note</span>
      </div>
      <section class="ctxpanel" id="ctxpanel" aria-labelledby="ctx-h" hidden>
        <div class="ctx-head"><h2 id="ctx-h" tabindex="-1">Contexte</h2><button type="button" class="btn" data-ctx="close">Fermer</button></div>
        <div class="ctx-body">
          <p class="eyebrow" id="eyebrow"></p>
          <p class="lede" id="lede"></p>
          <div id="context"></div>
        </div>
        <button type="button" class="primary" data-ctx="close">Voir les lignes à valider</button>
      </section>
    </div>
  </div>
</div>
<div class="pop" id="pop" role="dialog" aria-label="Définition" hidden></div>
<div class="toast" id="toast" role="status" hidden><span id="toast-msg"></span><button type="button" id="undo">Annuler</button></div>

<script>
const CONFIG = /*__CONFIG__*/{}/*__END__*/;
const ITEMS = CONFIG.items || [];
const SECTIONS = CONFIG.sections || [];
const secOf = Object.fromEntries(SECTIONS.map(s=>[s.key,s]));
const byId = Object.fromEntries(ITEMS.map(i=>[i.id,i]));
const REFS = Object.fromEntries((CONFIG.refs || []).map(r=>[r.code, r.label]));
const LS = "validating-by-checklist:"+(CONFIG.slug || "default");
const DEFAULT_LABELS = {ok:"D'accord",ko:"Pas d'accord",talk:"À discuter"};
const STATES = {ok:["✓","validée"], ko:["✕","refusée"], talk:["?","à discuter"], stale:["↻","à revalider"], none:["○","sans réponse"]};

let answers = {};
let db = null;
let local = false, localCause = "";
let filter = "all";
let cur = null;
const chain = {};
const timers = {};
const dirty = new Set();

try { answers = JSON.parse(localStorage.getItem(LS) || "{}") || {}; } catch(e) { answers = {}; }

function labelsFor(it){
  const s = secOf[it.section] || {};
  if(!it.alternative && s.labelsNoAlt) return s.labelsNoAlt;
  return s.labels || DEFAULT_LABELS;
}
function isStale(it){
  const a = answers[it.id]; if(!a || !a.choice) return false;
  if(a.sig) return a.sig !== it.sig;
  return a.rev != null && it.rev != null && a.rev !== it.rev;
}
function answerLabel(it, a){
  if(it.options && a.choice!=="talk"){ const k=a.pick||it.default; const o=it.options.find(o=>o.key===k); return o ? o.label : k; }
  return labelsFor(it)[a.choice];
}
function asksFor(it){ return (secOf[it.section] || {}).asks || null; }
function esc(v){ return String(v==null?"":v).replace(/[&<>"]/g, c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c])); }
function plain(html){ const d=document.createElement("div"); d.innerHTML=html||""; return d.textContent; }
function el(tag, cls, html){ const n=document.createElement(tag); if(cls) n.className=cls; if(html!=null) n.innerHTML=html; return n; }

function wrapWords(t, max){
  const out=[]; let cur="";
  String(t).split(/\s+/).forEach(w=>{ if(cur && (cur+" "+w).length>max){ out.push(cur); cur=w; } else cur = cur ? cur+" "+w : w; });
  if(cur) out.push(cur); return out;
}
function figMapping(f){
  const header=f.source.header, sample=Object.fromEntries(header.map((h,i)=>[h,f.source.sample[i]]));
  const cols=Object.fromEntries(f.target.columns.map(c=>[c.name,c]));
  const L=["Colonne du CSV","Valeur lue","Traitement","Colonne de la table","Enregistré"];
  const td=(i,html,cls)=>'<td data-l="'+L[i]+'"'+(cls?' class="'+cls+'"':'')+'>'+html+'</td>';
  const type=c=>'<span class="type">'+esc(c.type)+(c.nullable===false?" · not null":" · nullable")+'</span>';
  let h='<div class="scroll"><table class="map"><thead><tr>'+L.map(x=>'<th>'+x+'</th>').join("")+'</tr></thead><tbody>';
  f.links.forEach(l=>{
    const c=cols[l.to];
    h+='<tr>'+td(0, l.from!=null ? '<span class="col">'+esc(l.from)+'</span>' : '<span class="given">'+esc(l.given)+'</span>')
      +td(1,'<span class="val">'+esc(l.from!=null?sample[l.from]:"")+'</span>')
      +td(2,esc(l.how||"tel quel"))
      +td(3,'<span class="col">'+esc(l.to)+'</span>'+type(c),"to")
      +td(4,'<span class="val">'+esc(l.stored)+'</span>')+'</tr>';
  });
  h+='</tbody>';
  const auto=f.target.columns.filter(c=>c.auto);
  if(auto.length){
    h+='<tbody class="auto"><tr class="grp"><th colspan="5">Remplies sans le CSV</th></tr>';
    auto.forEach(c=>{ h+='<tr>'+td(0,"—")+td(1,"")+td(2,esc(c.auto))+td(3,'<span class="col">'+esc(c.name)+'</span>'+type(c),"to")+td(4,"")+'</tr>'; });
    h+='</tbody>';
  }
  if((f.target.keys||[]).length){
    h+='<tbody class="auto"><tr class="grp"><th colspan="5">Clés et index</th></tr>';
    f.target.keys.forEach(k=>{ h+='<tr>'+td(0,"—")+td(1,"")+td(2,esc(k.kind))+td(3,'<span class="col">'+esc(k.cols.join(", "))+'</span>'+(k.ref?'<span class="type">→ '+esc(k.ref)+'</span>':""),"to")+td(4,"")+'</tr>'; });
    h+='</tbody>';
  }
  if((f.ignored||[]).length){
    h+='<tbody class="ign"><tr class="grp"><th colspan="5">Colonnes du CSV ignorées</th></tr>';
    f.ignored.forEach(i=>{ h+='<tr>'+td(0,'<span class="col">'+esc(i.col)+'</span>')+td(1,'<span class="val">'+esc(sample[i.col])+'</span>')+td(2,"ignorée : "+esc(i.why))+td(3,"—")+td(4,"")+'</tr>'; });
    h+='</tbody>';
  }
  return h+'</table></div>';
}
let archSeq=0;
function figArchitecture(f){
  const uid="ah"+(++archSeq), CW=250, NW=176, NH=50, RH=108, PL=118, TOP=12;
  const cols=Math.max(...f.nodes.map(n=>n.col))+1;
  const W=PL+12+cols*CW-(CW-NW), H=f.layers.length*RH;
  const pos={}; f.nodes.forEach(n=>{ const x=PL+n.col*CW, y=n.row*RH+TOP; pos[n.id]={x,y,cx:x+NW/2,n}; });
  let s='<svg viewBox="0 0 '+W+' '+H+'" role="img" aria-label="'+esc(f.claim)+'"><defs><marker id="'+uid+'" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path class="ah" d="M0,0 L10,5 L0,10 z"/></marker></defs>';
  f.layers.forEach((l,i)=>{ if(i) s+='<line class="sep" x1="0" x2="'+W+'" y1="'+(i*RH)+'" y2="'+(i*RH)+'"/>'; wrapWords(l,13).forEach((t,j,a)=>{ s+='<text class="ly" x="4" y="'+(i*RH+TOP+NH/2+4+(j-(a.length-1)/2)*13)+'">'+esc(t)+'</text>'; }); });
  const ends={}, add=(id,side,e,ox)=>{ (ends[id+side]=ends[id+side]||[]).push({e,ox}); };
  f.edges.forEach(e=>{ const a=pos[e.from], b=pos[e.to]; if(a.n.row===b.n.row) return;
    const down=b.n.row>a.n.row; add(e.from, down?"b":"t", e, b.cx); add(e.to, down?"t":"b", e, a.cx); });
  const offset=(id,side,e)=>{ const g=ends[id+side].slice().sort((p,q)=>p.ox-q.ox); const i=g.findIndex(x=>x.e===e); return (i-(g.length-1)/2)*30; };
  const labels=[];
  f.edges.forEach(e=>{
    const a=pos[e.from], b=pos[e.to]; let d, mx, my, lines;
    if(a.n.row===b.n.row){
      const right=b.x>a.x, x1=right?a.x+NW:a.x, x2=right?b.x:b.x+NW, y=a.y+NH/2;
      d='M'+x1+','+y+' L'+x2+','+y; mx=(x1+x2)/2; my=y; lines=wrapWords(e.label,11);
    } else {
      const down=b.n.row>a.n.row;
      const x1=a.cx+offset(e.from,down?"b":"t",e), y1=down?a.y+NH:a.y, x2=b.cx+offset(e.to,down?"t":"b",e), y2=down?b.y:b.y+NH, dy=(y2-y1)/2;
      d='M'+x1+','+y1+' C'+x1+','+(y1+dy)+' '+x2+','+(y2-dy)+' '+x2+','+y2; mx=(x1+x2)/2; my=(y1+y2)/2; lines=wrapWords(e.label,24);
    }
    mx+=e.dx||0; my+=e.dy||0;
    s+='<path class="ln'+(e.async?" async":"")+'" d="'+d+'" marker-end="url(#'+uid+')"/>';
    labels.push({mx,my,lines});
  });
  labels.forEach(({mx,my,lines})=>{
    const w=Math.max(...lines.map(t=>t.length))*5.9+10, h=lines.length*13+4, top=my-h/2;
    s+='<rect class="lbg" x="'+(mx-w/2)+'" y="'+top+'" width="'+w+'" height="'+h+'" rx="3"/>';
    lines.forEach((t,i)=>{ s+='<text class="lb" text-anchor="middle" x="'+mx+'" y="'+(top+13+i*13)+'">'+esc(t)+'</text>'; });
  });
  f.nodes.forEach(n=>{
    const p=pos[n.id];
    s+='<rect class="nd" x="'+p.x+'" y="'+p.y+'" width="'+NW+'" height="'+NH+'" rx="12"/>';
    s+='<text class="nt" text-anchor="middle" x="'+p.cx+'" y="'+(p.y+(n.sub?21:30))+'">'+esc(n.label)+'</text>';
    if(n.sub) s+='<text class="ns" text-anchor="middle" x="'+p.cx+'" y="'+(p.y+37)+'">'+esc(n.sub)+'</text>';
  });
  s+='</svg>';
  const names=Object.fromEntries(f.nodes.map(n=>[n.id,n.label]));
  const list='<ol class="edges">'+f.edges.map(e=>'<li>'+esc(names[e.from])+' → '+esc(names[e.to])+' : '+esc(e.label)+(e.async?" (asynchrone)":"")+'</li>').join("")+'</ol>';
  return '<div class="arch"><div class="scroll">'+s+'</div>'+list+'<span class="legend">Trait plein : appel direct. Pointillés : asynchrone, via la file de jobs.</span></div>';
}
function figCompare(f){
  let h='<div class="scroll"><table class="cmp"><thead><tr><th>Critère</th>'+f.options.map(o=>'<th>'+(o.tag?'<small>'+esc(o.tag)+'</small>':'')+'<b>'+esc(o.label)+'</b></th>').join("")+'</tr></thead><tbody>';
  f.rows.forEach((r,i)=>{ h+='<tr><td>'+esc(r)+'</td>'+f.options.map(o=>'<td>'+esc(o.cells[i])+'</td>').join("")+'</tr>'; });
  return h+'</tbody></table></div>';
}
function figImage(f){ return '<div class="imgbox"><img src="'+esc(f.src)+'" alt="'+esc(f.alt)+'" loading="lazy"></div>'; }
function figLanes(f){
  const step = st=>st.t ? '<span class="node'+(st.dim?" dim":"")+'"><b>'+esc(st.t)+'</b>'+(st.s?'<small>'+esc(st.s)+'</small>':'')+'</span>'
    : '<span class="arrow"><span aria-hidden="true">⟶</span>'+(st.a?'<small>'+esc(st.a)+'</small>':'')+'</span>';
  return '<div class="lanes">'+f.lanes.map(l=>'<div class="lane"><span class="lane-l">'+esc(l.label)+'</span><div class="scroll"><div class="flow">'+l.steps.map(step).join("")+'</div></div></div>').join("")+'</div>';
}
const FIG = {mapping:figMapping, architecture:figArchitecture, compare:figCompare, image:figImage, lanes:figLanes};
function figure(f){
  const fig=el("figure","fig");
  if(f.fictive) fig.appendChild(el("span","fict",f.fictive===true?"Exemple fictif":esc(f.fictive)));
  fig.appendChild(el("div",null,(FIG[f.kind]||(()=>""))(f)));
  const cap=el("figcaption",null,"<span><b>Ce que montre la figure.</b> "+f.claim+"</span>"+(f.caption?'<span class="cap">'+f.caption+'</span>':""));
  fig.appendChild(cap);
  return fig;
}

function answered(it){ return !!(answers[it.id] && answers[it.id].choice) && !isStale(it); }
function exception(it){ return answered(it) && (answers[it.id].choice==="ko" || answers[it.id].choice==="talk"); }
function stateOf(it){ return isStale(it) ? "stale" : answered(it) ? answers[it.id].choice : "none"; }
function rowVisible(it, filter){ return filter==="todo" ? !answered(it) : filter==="exc" ? exception(it) : true; }
function groupsOf(key){ return [...new Set(ITEMS.filter(i=>i.section===key).map(i=>i.group || ""))]; }
function listOrder(){
  const out = [];
  SECTIONS.filter(s=>!s.readonly).forEach(s=>groupsOf(s.key).forEach(g=>ITEMS.forEach(i=>{ if(i.section===s.key && (i.group||"")===g) out.push(i.id); })));
  return out;
}
const ORDER = listOrder();
function navIds(filter, curId){ return ORDER.filter(id=>id===curId || rowVisible(byId[id], filter)); }
function bulkRest(sectionKey){
  const prev = {};
  ITEMS.filter(i=>i.section===sectionKey && !answered(i)).forEach(i=>{
    const a = answers[i.id];
    prev[i.id] = a ? {...a} : undefined;
    answers[i.id] = {choice:"ok", note:(a && a.note) || "", ask:"", pick:"", rev:i.rev, sig:i.sig};
  });
  return prev;
}
function undoBulk(prev, written){
  Object.keys(prev).forEach(id=>{
    const now = answers[id] || {}, w = written && written[id];
    if(w && (now.choice!==w.choice || (now.pick||"")!==(w.pick||"") || (now.note||"")!==(w.note||""))) return;
    if(prev[id]) answers[id] = prev[id]; else delete answers[id];
    persist(id);
  });
}

function glyph(it){ const s=stateOf(it); return '<span class="st" data-s="'+s+'" role="img" aria-label="'+STATES[s][1]+'">'+STATES[s][0]+'</span>'; }
function hasFigure(it){ return !!(it.figure || (it.options || []).some(o=>o.figure)); }

function renderList(){
  let h = "";
  SECTIONS.filter(s=>!s.readonly).forEach(s=>{
    const its = ITEMS.filter(i=>i.section===s.key);
    if(!its.some(i=>rowVisible(i, filter))) return;
    const done = its.filter(answered).length, rest = its.filter(i=>!answered(i)).length;
    h += '<div class="lsec"><div class="lsec-head"><b>'+esc(s.title)+' <span class="n">'+done+'/'+its.length+'</span></b>'
      + (s.bulk && rest ? '<button type="button" class="link" data-rest="'+esc(s.key)+'">'+esc(s.bulk)+' ('+rest+')</button>' : '')
      + '</div>' + (s.intro ? '<p class="lsec-intro">'+s.intro+'</p>' : '');
    groupsOf(s.key).forEach(g=>{
      const rows = its.filter(i=>(i.group||"")===g && rowVisible(i, filter));
      if(!rows.length) return;
      if(g) h += '<h3 class="lgrp">'+esc(g)+'</h3>';
      rows.forEach(it=>{
        h += '<button type="button" class="row'+(answered(it)?" answered":"")+'" id="row-'+esc(it.id)+'" data-sel="'+esc(it.id)+'" aria-current="'+(cur===it.id)+'">'
          + glyph(it) + '<span class="id">'+esc(it.id)+'</span><span class="t1">'+esc(plain(it.text))+'</span>'
          + (hasFigure(it) ? '<span class="chip">visuel</span>' : '')
          + (it.flag ? '<span class="chip" title="'+esc(it.flag)+'">!</span>' : '') + '</button>';
      });
    });
    h += '</div>';
  });
  if(filter==="all") SECTIONS.filter(s=>s.readonly).forEach(s=>{
    h += '<button type="button" class="row ro answered" id="row-ro-'+esc(s.key)+'" data-sel="ro:'+esc(s.key)+'" aria-current="'+(cur==="ro:"+s.key)+'"><span class="st" aria-hidden="true">·</span><span class="t1">'+esc(s.title)+'</span></button>';
  });
  if(!h) h = '<p class="empty">Aucune ligne dans ce filtre.</p>';
  const box = document.getElementById("list");
  keepState(box, ()=>{ box.innerHTML = h; });
}

function controls(it){
  const a = answers[it.id], stale = isStale(it), choice = (a && !stale && a.choice) || "", L = labelsFor(it);
  const card = (c, pick, title, tag, body, fig)=>{
    const on = !!choice && choice!=="talk" && (pick ? (a.pick||it.default)===pick : choice===c);
    return '<button type="button" class="card'+(c==="ok" && !choice ? " rec" : "")+'" id="btn-'+esc(it.id)+'-'+(pick ? "o-"+esc(pick) : c)+'" data-id="'+esc(it.id)+'" data-c="'+c+'"'+(pick ? ' data-pick="'+esc(pick)+'"' : '')+' aria-pressed="'+on+'">'
      + (tag ? '<small>'+esc(tag)+'</small>' : '') + '<b>'+esc(title)+'</b>' + (body ? '<span>'+body+'</span>' : '') + (fig ? figure(fig).outerHTML : '') + '</button>';
  };
  let h = '<div class="choices">';
  if(it.options){
    h += '<div class="cards" role="group" aria-label="Options '+esc(it.id)+'">'
      + it.options.slice().sort((x,y)=>(y.key===it.default)-(x.key===it.default))
          .map(o=>card(o.key===it.default ? "ok" : "ko", o.key, o.label, o.key===it.default ? ((secOf[it.section] || {}).labels || DEFAULT_LABELS).ok : "Autre option", o.text, o.figure)).join("")
      + '</div>';
  } else if(it.alternative){
    h += '<div class="cards" role="group" aria-label="Réponse '+esc(it.id)+'">'
      + card("ok", "", labelsFor(it).ok, "", "", null) + card("ko", "", labelsFor(it).ko, "", it.alternative, null) + '</div>';
  } else {
    h += '<div class="ctl" role="group" aria-label="Réponse '+esc(it.id)+'">'
      + ["ok","ko"].map(c=>'<button type="button" id="btn-'+esc(it.id)+'-'+c+'" data-id="'+esc(it.id)+'" data-c="'+c+'" aria-pressed="'+(c===choice)+'">'+esc(L[c])+'</button>').join("")
      + '</div>';
  }
  h += '<div class="ctl quiet"><button type="button" id="btn-'+esc(it.id)+'-talk" data-id="'+esc(it.id)+'" data-c="talk" aria-pressed="'+(choice==="talk")+'">'+esc(L.talk)+'</button>';
  const AK = asksFor(it);
  if(AK && choice==="talk"){
    h += '<span class="asks" role="group" aria-label="Ce qui vous manque, '+esc(it.id)+'"><span>Ce qui vous manque :</span>'
      + Object.entries(AK).map(([k,lab])=>'<button type="button" id="ask-'+esc(it.id)+'-'+esc(k)+'" data-ask="'+esc(k)+'" data-id="'+esc(it.id)+'" aria-pressed="'+(!!a && a.ask===k)+'">'+esc(lab)+'</button>').join("")
      + '</span>';
  }
  h += '</div>';
  const showNote = choice==="ko" || choice==="talk" || (a && a.note);
  h += '<textarea id="note-'+esc(it.id)+'" data-id="'+esc(it.id)+'" placeholder="Votre précision" aria-label="Note '+esc(it.id)+'"'+(showNote?"":" hidden")+'>'+esc((a && a.note) || "")+'</textarea></div>';
  return h;
}

function termsIn(it){
  const src = [it.text, it.consequence, it.alternative].concat((it.options || []).map(o=>o.text)).filter(Boolean).join(" ").replace(/<[^>]+>/g, " ");
  return (CONFIG.glossary || []).filter(g=>g.term && new RegExp("(^|[^\\p{L}])"+g.term.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")+"s?(?![\\p{L}])", "iu").test(src));
}
function linkTerms(html){
  const terms = (CONFIG.glossary || []).map(g=>g.term).filter(Boolean).sort((x,y)=>y.length-x.length);
  const done = new Set();
  let skip = 0;
  return String(html || "").split(/(<[^>]*>)/).map(part=>{
    if(part.startsWith("<")){ const m = part.match(/^<(\/?)(code|a|button)\b/i); if(m) skip += m[1] ? -1 : 1; return part; }
    if(skip > 0 || !part) return part;
    let out = "", rest = part;
    while(rest){
      let best = null;
      terms.forEach(t=>{
        if(done.has(t)) return;
        const m = new RegExp("(^|[^\\p{L}])("+t.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")+"s?)(?![\\p{L}])", "iu").exec(rest);
        if(m && (!best || m.index+m[1].length < best.i)) best = {t, i:m.index+m[1].length, w:m[2]};
      });
      if(!best){ out += rest; break; }
      done.add(best.t);
      out += rest.slice(0, best.i) + '<button type="button" class="term" data-term="'+esc(best.t)+'" aria-expanded="false">'+best.w+'</button>';
      rest = rest.slice(best.i + best.w.length);
    }
    return out;
  }).join("");
}

let gloAll = false;
function glossBlock(it){
  const GL = CONFIG.glossary || [], terms = termsIn(it);
  const refs = (it.ref && it.ref.match(/[\w-]+/g) || []).filter(c=>REFS[c]);
  if(!(terms.length || refs.length || GL.length)) return "";
  const dl = list=>'<dl>'+list.map(g=>'<dt>'+esc(g.term)+'</dt><dd>'+g.definition+'</dd>').join("")+'</dl>';
  let h = '<section class="lgloss" aria-labelledby="lg-h"><h3 id="lg-h">'+(gloAll ? "Glossaire complet" : "Termes de cette ligne")+'</h3>';
  if(gloAll) h += dl(GL);
  else if(terms.length) h += dl(terms);
  else if(!refs.length) h += '<p class="sub">Aucun terme du glossaire dans cette ligne.</p>';
  if(!gloAll && refs.length) h += '<dl>'+refs.map(c=>'<dt>'+esc(c)+'</dt><dd>'+esc(REFS[c])+'</dd>').join("")+'</dl>';
  if(GL.length) h += '<button type="button" class="link" data-glo="1" aria-expanded="'+gloAll+'">'+(gloAll ? "Ne montrer que les termes de cette ligne" : "Voir le glossaire complet ("+GL.length+")")+'</button>';
  return h + '</section>';
}

function keepState(box, render){
  const a = document.activeElement, focusId = a && a.id && box.contains(a) ? a.id : null;
  const sel = a && a.tagName==="TEXTAREA" ? [a.selectionStart, a.selectionEnd] : null;
  const open = [...box.querySelectorAll("details[id]")].filter(d=>d.open).map(d=>d.id);
  render();
  open.forEach(id=>{ const d = document.getElementById(id); if(d) d.open = true; });
  const n = focusId && document.getElementById(focusId);
  if(n && document.activeElement !== n){
    n.focus({preventScroll:true});
    if(sel) try { n.setSelectionRange(sel[0], sel[1]); } catch(e) {}
  }
}
function renderDetail(id){
  const box = document.getElementById("detail");
  keepState(box, ()=>drawDetail(box, id));
}
function drawDetail(box, id){
  closePop();
  if(id && id.startsWith("ro:")){
    const s = secOf[id.slice(3)] || {};
    box.innerHTML = '<button type="button" class="btn back" data-back="1">← Liste</button><h2>'+esc(s.title)+'</h2><div class="plain">'+(s.html || "")+'</div>';
    return;
  }
  const it = byId[id];
  if(!it){ box.innerHTML = '<p class="empty">Aucune ligne.</p>'; return; }
  const s = secOf[it.section] || {}, nav = navIds(filter, it.id), a = answers[it.id];
  const tip = (it.ref && it.ref.match(/[\w-]+/g) || []).filter(c=>REFS[c]).map(c=>c+" : "+REFS[c]).join("\n");
  let h = '<button type="button" class="btn back" data-back="1">← Liste</button>'
    + '<div class="meta">'+glyph(it)+'<span class="id">'+esc(it.id)+'</span><span>'+esc(s.title)+(it.group?' · '+esc(it.group):'')+'</span>'
    + (it.flag ? '<span class="chip">'+esc(it.flag)+'</span>' : '')
    + (it.ref ? '<span class="ref"'+(tip?' title="'+esc(tip)+'"':'')+'>source : '+esc(it.ref)+'</span>' : '')
    + '</div>'
    + '<p class="text">'+linkTerms(it.text)+'</p>';
  if(it.consequence) h += '<p class="sub"><b>Conséquence.</b> '+it.consequence+'</p>';
  if(it.reply) h += '<p class="sub"><b>Réponse à votre note.</b> '+it.reply+'</p>';
  if(isStale(it)) h += '<p class="stale">Cette ligne a changé depuis votre réponse (« '+esc(answerLabel(it,a))+' »). Merci de la revalider.</p>';
  if(it.details) h += '<details class="more" id="more-'+esc(it.id)+'"><summary>'+(it.detailsLabel||"Contexte et raisons du choix")+'</summary><div>'+it.details+'</div></details>';
  box.innerHTML = h;
  if(it.figure) box.appendChild(figure(it.figure));
  box.insertAdjacentHTML("beforeend", controls(it) + glossBlock(it));
}

function closePop(){
  const pop = document.getElementById("pop");
  if(!pop || pop.hidden) return;
  pop.hidden = true;
  document.querySelectorAll('.term[aria-expanded="true"]').forEach(t=>t.setAttribute("aria-expanded","false"));
}
function openPop(btn){
  const g = (CONFIG.glossary || []).find(x=>x.term===btn.dataset.term); if(!g) return;
  closePop();
  const pop = document.getElementById("pop"), r = btn.getBoundingClientRect();
  pop.innerHTML = '<b>'+esc(g.term)+'</b><p>'+g.definition+'</p>';
  pop.hidden = false;
  pop.style.top = (r.bottom + 6)+"px";
  pop.style.left = Math.max(16, Math.min(r.left, window.innerWidth - pop.offsetWidth - 16))+"px";
  btn.setAttribute("aria-expanded","true");
}

function nextTodo(){
  const start = Math.max(ORDER.indexOf(cur), -1);
  for(let k=1; k<=ORDER.length; k++){ const id = ORDER[(start+k) % ORDER.length]; if(!answered(byId[id])) return id; }
  return null;
}

function snapshotTouches(prev, next, id){
  const a = prev[id] || {}, b = next[id] || {};
  return ["choice","note","ask","pick","sig"].some(k=>(a[k]||"")!==(b[k]||""));
}
function refresh(opts){
  const done = ITEMS.filter(answered).length, exc = ITEMS.filter(exception).length;
  const prog = document.getElementById("prog");
  prog.setAttribute("aria-valuemax", ITEMS.length); prog.setAttribute("aria-valuenow", done);
  prog.title = done+"/"+ITEMS.length+" traitées · "+exc+" exception(s)";
  document.getElementById("prog-fill").style.width = (ITEMS.length ? 100*done/ITEMS.length : 0)+"%";
  document.getElementById("n-all").textContent = ITEMS.length;
  document.getElementById("n-todo").textContent = ITEMS.length - done;
  document.getElementById("n-exc").textContent = exc;
  const nav = navIds(filter, cur), i = nav.indexOf(cur);
  document.getElementById("pos").textContent = i < 0 ? "" : (i+1)+" / "+nav.length;
  document.getElementById("nav-prev").disabled = i <= 0;
  document.getElementById("nav-next").disabled = i < 0 ? !nav.length : i >= nav.length-1;
  document.getElementById("nav-todo").disabled = !nextTodo();
  renderList();
  if(!opts || opts.detail !== false) renderDetail(cur);
  recap();
}

function select(id, opts){
  if(!id) return;
  cur = id;
  setCtx(false);
  document.getElementById("app").classList.add("show-detail");
  refresh();
  document.getElementById("detail").scrollTop = 0;
  const top = document.querySelector(".main").getBoundingClientRect().top + window.scrollY;
  if(window.scrollY > top) window.scrollTo({top});
  const list = document.getElementById("list"), row = list.querySelector('[aria-current="true"]');
  if(row){
    const r = row.getBoundingClientRect(), l = list.getBoundingClientRect();
    if(r.top < l.top + 48 || r.bottom > l.bottom) list.scrollTop += r.top - l.top - l.height/3;
  }
  if(opts && opts.focus) document.getElementById("detail").focus({preventScroll:true});
}
function move(step){
  const nav = navIds(filter, cur), i = nav.indexOf(cur);
  const j = i < 0 ? 0 : i + step;
  if(j >= 0 && j < nav.length) select(nav[j]);
}
function setFilter(f){
  filter = f;
  document.querySelectorAll("[data-f]").forEach(b=>b.setAttribute("aria-pressed", String(b.dataset.f===f)));
  const visible = navIds(f, null);
  const curHidden = !cur || (cur.startsWith("ro:") ? f!=="all" : !rowVisible(byId[cur], f));
  if(curHidden && visible.length) cur = visible[0];
  refresh();
}

function recap(){
  const lines = [CONFIG.title || "Validation"];
  SECTIONS.filter(s=>!s.readonly).forEach(s=>{
    const its = ITEMS.filter(i=>i.section===s.key);
    const ok = its.filter(i=>answered(i) && answers[i.id].choice==="ok").length;
    lines.push("", s.key+" : "+ok+"/"+its.length+" validées");
    its.forEach(i=>{
      const a = answers[i.id]; if(!a || !answered(i)) return;
      const ask = a.ask && asksFor(i) ? " ["+asksFor(i)[a.ask]+"]" : "";
      if(a.choice==="ko"||a.choice==="talk") lines.push(i.id+" "+answerLabel(i,a).toUpperCase()+ask+(a.note?" — "+a.note:""));
      else if(a.note) lines.push(i.id+" OK, note — "+a.note);
    });
  });
  const todo = ITEMS.filter(i=>!answered(i)).map(i=>i.id);
  lines.push("", todo.length ? "Non traitées : "+todo.join(", ") : "Toutes les lignes sont traitées.");
  document.getElementById("recap").value = lines.join("\n");
}

function showErr(msg){ const e=document.getElementById("err"); e.textContent=msg; e.hidden=false; }

function localOnly(message, cause){
  local = true;
  localCause = cause || "";
  const sync = document.getElementById("sync");
  sync.className = "sync local";
  sync.textContent = message;
  document.getElementById("send-wrap").hidden = true;
}

function liveAgain(){
  local = false;
  localCause = "";
  const sync = document.getElementById("sync");
  sync.className = "sync live";
  sync.textContent = "Enregistrement rétabli : vos réponses sont de nouveau enregistrées à chaque clic.";
  document.getElementById("err").hidden = true;
  refreshSend();
}

function persist(id){
  const sb = document.getElementById("send");
  if(sb && sb.disabled && sb.textContent === "Envoyé à Claude"){ sb.disabled = false; sb.textContent = "Envoyer mes réponses à Claude"; }
  refreshSend();
  try { localStorage.setItem(LS, JSON.stringify(answers)); } catch(e) {}
  if(!db) return;
  dirty.add(id);
  const a = answers[id] ? {...answers[id]} : null;
  const done = chain[id] = (chain[id] || Promise.resolve()).then(()=>{
    const ref = db.doc("answers/"+id);
    return a ? ref.set({choice:a.choice||"", note:a.note||"", ask:a.ask||"", pick:a.pick||"", rev:a.rev==null?null:a.rev, sig:a.sig||"", updatedAt:new Date().toISOString()}) : ref.delete();
  }).then(()=>{
    if(chain[id]===done && !timers[id]) dirty.delete(id);
    if(localCause==="write") liveAgain();
  }).catch(e=>{
    showErr("L'enregistrement de "+id+" a échoué ("+((e&&e.code)||"erreur")+"). Votre réponse reste dans cette page : copiez le récapitulatif dans la conversation.");
    localOnly("Enregistrement interrompu : copiez le récapitulatif dans la conversation, ou réessayez une réponse.", "write");
  });
  return chain[id];
}

function choose(id, c, pick){
  const it = byId[id], cur = answers[id] || {};
  if(cur.choice===c && (cur.pick||"")===(pick||"") && !isStale(it)){ if(cur.note){ answers[id]={choice:"",note:cur.note,rev:it.rev,sig:it.sig}; } else { delete answers[id]; } }
  else answers[id] = {choice:c, pick:pick||"", note:cur.note||"", ask:c==="talk"?(cur.ask||""):"", rev:it.rev, sig:it.sig};
  refresh(); persist(id);
  if(answers[id] && (c==="ko"||c==="talk") && answers[id].choice===c) document.getElementById("note-"+id).focus();
}

let toastTimer = null, lastBulk = null;
function toast(msg){
  document.getElementById("toast-msg").textContent = msg;
  document.getElementById("toast").hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(()=>{ document.getElementById("toast").hidden = true; lastBulk = null; }, 6000);
}

document.addEventListener("click", ev=>{
  const b = ev.target.closest("button");
  if(!(b && b.classList.contains("term")) && !ev.target.closest("#pop")) closePop();
  if(!b) return;
  if(b.classList.contains("term")) return b.getAttribute("aria-expanded")==="true" ? closePop() : openPop(b);
  if(b.dataset.glo){ gloAll = !gloAll; renderDetail(cur); document.querySelector("#detail [data-glo]").focus(); return; }
  if(b.dataset.c && b.dataset.id) return choose(b.dataset.id, b.dataset.c, b.dataset.pick);
  if(b.dataset.ask && b.dataset.id){
    const a = answers[b.dataset.id]; if(!a) return;
    a.ask = a.ask===b.dataset.ask ? "" : b.dataset.ask;
    refresh(); persist(b.dataset.id); document.getElementById("note-"+b.dataset.id).focus(); return;
  }
  if(b.dataset.sel) return select(b.dataset.sel, {focus:true});
  if(b.dataset.ctx){ setCtx(b.dataset.ctx==="open", true); return; }
  if(b.dataset.back){ document.getElementById("app").classList.remove("show-detail"); const r=document.querySelector('#list [aria-current="true"]'); if(r) r.focus(); return; }
  if(b.dataset.f) return setFilter(b.dataset.f);
  if(b.id==="nav-prev") return move(-1);
  if(b.id==="nav-next") return move(1);
  if(b.id==="nav-todo") return select(nextTodo());
  if(b.dataset.rest){
    const s = secOf[b.dataset.rest], prev = bulkRest(b.dataset.rest), ids = Object.keys(prev);
    refresh(); ids.forEach(persist);
    lastBulk = {prev, written:Object.fromEntries(ids.map(id=>[id, {...answers[id]}]))};
    toast(ids.length+" ligne(s) marquée(s) « "+labelsFor(byId[ids[0]] || {section:s.key}).ok+" ».");
    document.getElementById("undo").focus({preventScroll:true});
    return;
  }
  if(b.id==="undo"){
    if(lastBulk){ undoBulk(lastBulk.prev, lastBulk.written); lastBulk = null; refresh(); }
    document.getElementById("toast").hidden = true; return;
  }
});

document.addEventListener("keydown", ev=>{
  if(ev.key==="Escape"){ const p = document.getElementById("pop"); if(p && !p.hidden) closePop(); else if(!document.getElementById("ctxpanel").hidden) setCtx(false, true); return; }
  if(ev.target.closest && ev.target.closest("textarea,input,select,[contenteditable]")) return;
  if(ev.metaKey || ev.ctrlKey || ev.altKey) return;
  const it = document.getElementById("ctxpanel").hidden ? byId[cur] : null;
  if(ev.key==="j" || ev.key==="ArrowRight") move(1);
  else if(ev.key==="k" || ev.key==="ArrowLeft") move(-1);
  else if(ev.key==="e") select(nextTodo());
  else if(ev.key==="n" && it){ const ta = document.getElementById("note-"+it.id); ta.hidden = false; ta.focus(); }
  else if((ev.key==="1" || ev.key==="2" || ev.key==="3") && it){
    const bs = [...document.querySelectorAll("#detail button[data-c]")].filter(x=>x.dataset.id===it.id);
    const target = ev.key==="3" ? bs.find(x=>x.dataset.c==="talk") : bs.filter(x=>x.dataset.c!=="talk")[+ev.key-1];
    if(target) target.click();
  }
  else return;
  ev.preventDefault();
});
window.addEventListener("scroll", closePop, true);

document.addEventListener("input", ev=>{
  const ta = ev.target; if(ta.tagName!=="TEXTAREA" || !ta.dataset.id) return;
  const id = ta.dataset.id, it = byId[id];
  const prev = answers[id] || {};
  answers[id] = {choice:prev.choice||"", pick:prev.pick||"", note:ta.value, ask:prev.ask||"", rev:prev.rev!=null?prev.rev:it.rev, sig:prev.choice?(prev.sig||""):it.sig};
  recap(); dirty.add(id);
  clearTimeout(timers[id]); timers[id] = setTimeout(()=>{ timers[id]=null; persist(id); }, 900);
});
document.addEventListener("focusout", ev=>{
  const ta = ev.target; if(ta.tagName!=="TEXTAREA" || !ta.dataset.id) return;
  if(timers[ta.dataset.id]){ clearTimeout(timers[ta.dataset.id]); timers[ta.dataset.id]=null; persist(ta.dataset.id); }
});

async function flush(){
  Object.keys(timers).forEach(id=>{ if(timers[id]){ clearTimeout(timers[id]); timers[id]=null; persist(id); } });
  await Promise.all(Object.values(chain));
}

let comments = null;
async function refreshSend(){
  const wrap = document.getElementById("send-wrap");
  if(!comments || !db || local){ wrap.hidden = true; return; }
  try { wrap.hidden = (await comments.canSendToClaude()) !== "available"; } catch(e) { wrap.hidden = true; }
  if(local) wrap.hidden = true;
  if(!wrap.hidden) document.getElementById("sync").textContent = "Réponses enregistrées à chaque clic. Quand vous avez fini, envoyez-les à Claude avec le bouton ci-dessous.";
}

document.getElementById("send").addEventListener("click", async ev=>{
  ev.stopPropagation();
  const b = ev.currentTarget;
  b.disabled = true; b.textContent = "Envoi…";
  try {
    await flush();
    const done = ITEMS.filter(answered).length, exc = ITEMS.filter(exception).length;
    const anchor = await comments.anchorFor(b);
    await comments.sendToClaude({anchor, text:"J'ai répondu sur la fiche : "+done+"/"+ITEMS.length+" lignes traitées, "+exc+" exception(s). Relis les réponses (collection answers) et passe à l'étape suivante."});
    b.textContent = "Envoyé à Claude";
    document.getElementById("sync").textContent = "Envoyé. Si vous changez une réponse, renvoyez-les.";
  } catch(e) {
    b.disabled = false; b.textContent = "Envoyer mes réponses à Claude";
    showErr("L'envoi à Claude a échoué ("+((e&&e.code)||"erreur")+"). Vos réponses sont enregistrées : dites à Claude dans la conversation que vous avez fini.");
    refreshSend();
  }
});
document.getElementById("copy").addEventListener("click", async ev=>{
  const b = ev.currentTarget, ta = document.getElementById("recap");
  recap();
  try { await navigator.clipboard.writeText(ta.value); b.classList.add("done"); b.setAttribute("aria-label", "Copié"); }
  catch(e) { document.getElementById("recap-box").open = true; ta.focus(); ta.select(); b.setAttribute("aria-label", "Texte sélectionné : copiez-le"); }
  setTimeout(()=>{ b.classList.remove("done"); b.setAttribute("aria-label", "Copier le récapitulatif"); }, 2500);
});
document.addEventListener("visibilitychange", ()=>{ if(!document.hidden) refreshSend(); });
window.addEventListener("focus", refreshSend);

function setCtx(open, moveFocus){
  const panel = document.getElementById("ctxpanel"), opener = document.getElementById("ctx-open");
  if(panel.hidden === !open) return;
  panel.hidden = !open;
  opener.setAttribute("aria-expanded", String(open));
  if(!moveFocus) return;
  if(open) document.getElementById("ctx-h").focus({preventScroll:true}); else opener.focus({preventScroll:true});
}

document.title = CONFIG.title || document.title;
document.getElementById("eyebrow").textContent = CONFIG.eyebrow || "";
document.getElementById("heading").textContent = CONFIG.heading || CONFIG.title || "";
document.getElementById("lede").innerHTML = CONFIG.lede || "";
document.getElementById("context").innerHTML = CONFIG.context || "";
cur = nextTodo() || ORDER[0] || null;
refresh();
setCtx(!ITEMS.some(answered));

(async ()=>{
  const sync = document.getElementById("sync");
  try { db = (window.claude && window.claude.use) ? await window.claude.use("db") : null; } catch(e) { db = null; }
  if(!db){
    localOnly("Enregistrement local uniquement : copiez le récapitulatif dans la conversation.");
    return;
  }
  sync.className="sync live";
  sync.textContent="Réponses enregistrées à chaque clic. Rien à copier : dites à Claude que vous avez fini.";
  try { comments = (window.claude && window.claude.use) ? await window.claude.use("comments") : null; } catch(e) { comments = null; }
  refreshSend();
  db.collection("answers").onSnapshot(snap=>{
    const next = {};
    snap.docs.forEach(d=>{ const v=d.data(); if(v && byId[d.id]) next[d.id]={choice:v.choice||"", note:v.note||"", ask:v.ask||"", pick:v.pick||"", rev:v.rev==null?undefined:v.rev, sig:v.sig||""}; });
    dirty.forEach(id=>{ if(answers[id]) next[id]=answers[id]; else delete next[id]; });
    const touched = snapshotTouches(answers, next, cur);
    answers = next;
    refresh({detail:touched});
  }, e=>{
    localOnly("Enregistrement interrompu ("+((e&&e.code)||"erreur")+") : copiez le récapitulatif dans la conversation.");
  });
})();
</script>
```
