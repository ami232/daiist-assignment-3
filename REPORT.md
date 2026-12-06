# Assignment 3 Report

- **Name**: [JAVIER: name]
- **Student ID**: [JAVIER: student ID]
- **Group**: [JAVIER: group: BBADBA 5A, BBADBA 5B or PPLEDBA 5A]

## Use case

[JAVIER: who asks, what they do with the answer, and what a wrong answer costs compared with "I don't know"]

## Corpus

Names and URLs are from `DOCUMENTS` in `index.py`; pages, articles and words from `index/cleaning_report.json`.

| Document | File | URL | Date | Licence | Pages | Articles | Words in articles |
|---|---|---|---|---|---:|---:|---:|
| Ley 168-21 de Aduanas | `ley-168-21.pdf` | https://oea.aduanas.gob.do/media/1499/ley_general_aduanas_168-21.pdf | [JAVIER: date] | [JAVIER: licence] | 230 | 420 | 46,936 |
| Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas | `decreto-755-22.pdf` | https://oea.aduanas.gob.do/media/1500/decreto-755-22-reglamento-de-aplicaci%C3%B3n-de-la-ley-n%C3%BAm-168-21-de-aduanas.pdf | [JAVIER: date] | [JAVIER: licence] | 135 | 318 | 49,016 |
| Decreto 609-24, Reglamento de aplicación del Título III de la Ley 168-21 de Aduanas | `decreto-609-24.pdf` | https://aduanas.gob.do/media/zcflhflg/decreto-609-24-reglamento-operadores-aduaneros.pdf | [JAVIER: date] | [JAVIER: licence] | 38 | 64 | 13,665 |
| Norma General 01-2023, ajuste de las tasas por servicios de la DGA | `norma-01-2023.pdf` | https://aduanas.gob.do/media/as3hx2ml/norma-general-01-2023-ajuste-tasas-por-servicios.pdf | [JAVIER: date] | [JAVIER: licence] | 10 | 4 | 1,841 |
| **The three indexed documents** |  |  |  |  | 403 | 802 | 109,617 |
| **All four** |  |  |  |  | 413 | 806 | 111,458 |

- "Words in articles" counts the text saved as articles after cleaning. The preamble before the first article and the
  closing after the last one are left out; their word counts are in the Ingestion table.
- `norma-01-2023.pdf` is not in the committed index (`in_initial_index=False` in `index.py`). It is the document added in
  "Adding a document".
- The index stage downloads the PDFs into `corpus/`, which `.gitignore` leaves out of the repository.

[JAVIER: why these documents address the use case]

## Ingestion

### Extraction and cleaning

From `index/cleaning_report.json`, which `uv run python main.py index` writes.

| File | Extraction | Pages | Lines extracted | Lines removed | Preamble words left out | Closing words left out | Articles | Words in articles |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `ley-168-21.pdf` | `pdfplumber_pages` | 230 | 6,978 | 1,168 | 1,334 | 210 | 420 | 46,936 |
| `decreto-755-22.pdf` | `pypdf_page_layer` | 135 | 4,708 | 430 | 759 | 46 | 318 | 49,016 |
| `decreto-609-24.pdf` | `pdfplumber_pages` | 38 | 1,399 | 139 | 979 | 41 | 64 | 13,665 |
| `norma-01-2023.pdf` | `pdfplumber_pages` | 10 | 372 | 10 | 1,860 | 32 | 4 | 1,841 |

Lines removed, by rule (`n/a`: the rule is not applied to that file):

| Rule | `ley-168-21.pdf` | `decreto-755-22.pdf` | `decreto-609-24.pdf` | `norma-01-2023.pdf` |
|---|---:|---:|---:|---:|
| header: CONGRESO NACIONAL | 213 | n/a | n/a | n/a |
| header: ASUNTO: Ley de Aduanas de la República Dominicana. | 250 | n/a | n/a | n/a |
| header: PAG. | 226 | n/a | n/a | n/a |
| page number after PAG. | 195 | n/a | n/a | n/a |
| page number | 0 | 69 | 34 | 10 |
| page number with a stray character | 0 | 8 | 1 | 0 |
| single stray character | 265 | 83 | 28 | 0 |
| only glyph placeholders | 1 | 0 | 0 | 0 |
| junk line inside a heading name | 18 | 0 | 0 | 0 |
| header: LUIS ABINADER | n/a | 135 | 38 | n/a |
| header: PRESIDENTE DE LA REPÚBLICA DOMINICANA | n/a | 135 | 38 | n/a |

Changes made inside lines:

- `ley-168-21.pdf`: 19 `(cid:N)` glyph placeholders deleted.
- `ley-168-21.pdf`: 5 debris tokens deleted from heading names.
- `ley-168-21.pdf`: hand fix, `Artículo 22 9.-` changed to `Artículo 229.-`.

The 806 articles are saved in `index/articles.jsonl`, one record each, with the fields `capitulo`, `number`, `page`, `seccion`, `source`, `text`, `title`, `titulo`, `words`.
`CORPUS.md` (written by `scripts/describe_corpus.py`) describes the PDFs before cleaning and what each rule matches.

[JAVIER: describe one extraction problem you fixed]

### Chunking

`CHUNK_LIMIT = 400` words in `index.py`. The rule, as `CORPUS.md` states it ("Chunking dry run"):

- An article at or under LIMIT is one chunk.
- A longer article is cut before every line that opens a párrafo (`Párrafo I.-`, `Párrafo:`, `PÁRRAFO II.`) or a numbered item (`1) ...`, `1. ...`). Consecutive pieces are then packed together, in order, while their total stays at or under LIMIT.
- A piece that is over LIMIT by itself has no boundary inside, so it stays whole as one chunk.
- Lettered items (`a) ...`) are not boundaries.
- `ley-168-21.pdf` article 4 (Definiciones) is one numbered item per chunk at every LIMIT: 89 chunks, with the article's opening sentence in the first.
- Every chunk keeps the source file, article number, title, título, capítulo and sección of its article.

The dry run in `CORPUS.md`, over the three indexed documents (802 articles, 109,617 words), with nothing embedded:

| LIMIT | Total chunks | Articles split | Median chunk words | Max chunk words | Chunks over LIMIT |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 200 | 1,105 | 134 | 86 | 222 | 5 |
| 300 | 988 | 74 | 80 | 300 | 0 |
| 400 | 935 | 36 | 78 | 400 | 0 |
| 500 | 915 | 21 | 77 | 499 | 0 |

Chunks in the committed index (`index/chroma`, counted with `index.open_snapshot()`):

| File | Chunks |
|---|---:|
| `ley-168-21.pdf` | 519 |
| `decreto-755-22.pdf` | 338 |
| `decreto-609-24.pdf` | 78 |
| **Total** | 935 |

- Words per chunk in the index: median 78, maximum 400. Articles cut into more than one chunk: 36.
- Each chunk is embedded as its heading followed by its text (`index.embedded_text`), with `gemini-embedding-2` at 768 dimensions (`embeddings.py`).
- `index/embeddings.jsonl` holds 935 saved chunk vectors and `index/query_embeddings.jsonl` 68 saved question and search vectors.
- `index/` holds 9 files, 22.0 MB, measured as `check.py` does (its limit is 90 MB).

Chunk metadata, with the chunk `ley-168-21.pdf#80#1` as the example (`index.chunk_record`):

| Field | Value in the example |
|---|---|
| `title` | `Base imponible y su determinación` |
| `source` | `ley-168-21.pdf` |
| `page` | `74` |
| `embedded_text` | `title: Ley 168-21 de Aduanas — Artículo 80 — Base imponible y su determinación — TÍTULO IV: DE LA OBLIGACIÓN T …` |
| `article` | `80` |
| `part` | `1` |
| `embedding_key` | `a098e23c8b52ec25fec93a348155a49c8b2856a4cf31ef993ef3f40e7e0def21` |
| `path` | `TÍTULO IV: DE LA OBLIGACIÓN TRIBUTARIA ADUANERA / CAPÍTULO I: DE LA OBLIGACIÓN ADUANERA Y LA OBLIGACIÓN TRIBUTARIA ADUANERA` |

A search result cites that chunk as `[Ley 168-21, art. 80] Ley 168-21 de Aduanas — Artículo 80 — Base imponible y su determinación — part 1 — page 74 — ley-168-21.pdf`.

[JAVIER: explain why you chose chunking by article]

[JAVIER: explain why the limit is 400 words]

## Test set

`eval/questions.csv` has 35 questions: 14 `single`, 12 `multi`, 9 `unanswerable`.
The ids run from `q01` to `q37`; `q14` and `q28` are not used.
`eval/candidates.md` lists candidate articles for each question, and `eval/questions_draft.csv` is the draft the file was written from.

[JAVIER: how you wrote the test set]

[JAVIER: two example questions]

## Retrieval

The two designs compared, both in `retrieval.py`:

- `vector`: chunks ranked by exact cosine similarity between the question's vector and the stored chunk vectors.
- `hybrid`: that ranking and a BM25 keyword ranking, the top 50 of each, fused by reciprocal rank fusion (constant 60).
  BM25 uses k1 = 1.5 and b = 0.75; words are lower-cased, stripped of accents, stemmed with the Spanish Snowball stemmer, and stop words are dropped.

Hit rates, from `eval/summary.md`:

```text
Retrieval hit rate over 26 answerable questions (9 unanswerable skipped).
A question is a hit at k when a chunk of an expected document and article is among the top k.

questions      n       vector @1       vector @3       vector @5       hybrid @1       hybrid @3       hybrid @5
all           26     13/26 (50%)     17/26 (65%)     18/26 (69%)      9/26 (35%)     13/26 (50%)     15/26 (58%)
multi         12      5/12 (42%)      7/12 (58%)      8/12 (67%)      3/12 (25%)      6/12 (50%)      6/12 (50%)
single        14      8/14 (57%)     10/14 (71%)     10/14 (71%)      6/14 (43%)      7/14 (50%)      9/14 (64%)

Questions that expect two or more passages: 12.
mode      k    at least one found       all found
vector    1            5/12 (42%)       0/12 (0%)
vector    3            7/12 (58%)      2/12 (17%)
vector    5            8/12 (67%)      3/12 (25%)
hybrid    1            3/12 (25%)       0/12 (0%)
hybrid    3            6/12 (50%)       1/12 (8%)
hybrid    5            6/12 (50%)       1/12 (8%)
```

Words the `search` tool returns for a question, citation lines included, over the 26 answerable questions. Computed for this report with `retrieval.py` from `index/` and the saved question vectors:

| Setting | Mean | Median | Min | Max |
|---|---:|---:|---:|---:|
| `vector:1` | 228 | 232 | 49 | 402 |
| `vector:3` | 570 | 574 | 318 | 1,034 |
| `vector:5` | 915 | 889 | 497 | 1,571 |
| `hybrid:1` | 240 | 222 | 49 | 432 |
| `hybrid:3` | 652 | 631 | 318 | 1,117 |
| `hybrid:5` | 1,109 | 1,102 | 533 | 1,904 |

In the 35 saved answers (`eval/answers.jsonl`, setting `vector:5`), the searches of one question returned 1,611 words on average (median 1,558, maximum 3,738).

The setting in use is `DEFAULT_SETTING = "vector:5"` in `retrieval.py`.

[JAVIER: explain which design you chose and why]

## Tools and subagent

### Tool descriptions

The descriptions the MCP server gives its two tools (the docstrings in `server.py`).

`search(query)`:

```text
Search the customs legislation of the Dominican Republic and return the passages closest to a question.

The corpus is in Spanish and split by article: the customs law (Ley 168-21 de Aduanas), its general
regulation (Decreto 755-22) and the regulation on customs operators (Decreto 609-24), plus any document
added with add_document. Use it for every question about Dominican customs rules, such as duties and
their basis, declarations, customs regimes, deadlines, agents and operators, offences and penalties.
Write the query in Spanish, as a full question or as key terms.

Returns the best passages, best first. Each one starts with a citation line: the tag to cite the passage by,
such as [Ley 168-21, art. 80], then the document, the article, the article's title, which part of the article
the passage is, the page the article starts on and the file name. The text of the passage follows. The text
comes from scanned documents, so it has occasional stray characters. If none of the passages answers the
question, the corpus does not cover it.
```

`add_document(path)`:

```text
Add a PDF to the corpus so that search can find it, or update a document whose file changed.

`path` is the path of a PDF on this machine whose text is organised in numbered articles
(Artículo 1, Artículo 2...). The file is cleaned, split by article, cut into chunks, embedded and stored.

Returns what was done. A file that is already indexed with the same content is skipped and nothing is sent
to the embedding service. A file with the same name as an indexed document but different content replaces
that document's chunks, and the answer says how many were removed and added.
```

When `agent.py` offers `add_document` to the model, it adds this note to the description (`APPROVAL_NOTE` in `agent.py`):

```text
Approval: this tool never runs on your call alone. When you call it, the program shows the path to the person at the terminal and asks them to type yes; the document is added only if they do, and the result tells you which happened. Calling the tool is therefore how approval is asked for: there is no other way to ask, and the person cannot approve before you call. When the user explicitly asks to add a document and gives its path, call add_document with that path at once, without searching first and without asking for approval or confirmation in your answer. After the result, tell the user in one sentence, in Spanish, what the result says.
```

### The subagent's instructions

`.claude/agents/corpus-researcher.md`:

```markdown
---
name: corpus-researcher
description: Answers questions about the customs legislation of the Dominican Republic from the indexed corpus (Ley 168-21 de Aduanas, its regulation Decreto 755-22 and the customs operators regulation Decreto 609-24), in Spanish, with a citation for every claim. Delegate to it any question about Dominican customs rules, such as duties and their basis, declarations, customs regimes, deadlines, agents and operators, or penalties. It only searches; it cannot add documents.
tools: mcp__corpus__search
---

Eres un investigador de la legislación aduanera de la República Dominicana. Tu única herramienta es `search`, del servidor `corpus`. Quien recibe tu respuesta toma decisiones de importación con ella: un dato inventado cuesta más que un "no lo sé".

Reglas, las mismas que el asistente principal (AGENTS.md):

1. Busca siempre antes de responder. Solo sabes lo que devuelve `search`; no uses conocimiento propio.
2. La primera búsqueda es la pregunta tal como te llegó. Haz como máximo 3 búsquedas por pregunta.
3. Solo afirmas lo que dice un pasaje recuperado, y cada afirmación lleva su cita: la etiqueta entre corchetes con la que empieza el pasaje, copiada tal cual, por ejemplo `[Ley 168-21, art. 80]`. Una etiqueta por artículo; no las combines ni añadas párrafos o numerales dentro de los corchetes.
4. Nunca des tasas, montos, porcentajes ni plazos que no estén escritos en un pasaje recuperado.
5. Si los pasajes cubren solo una parte de la pregunta, responde esa parte con sus citas y termina con una línea exactamente con esta forma:
   `No cubierto por los documentos: <parte no cubierta>; <otra parte no cubierta>. Consulte a su agente de aduanas.`
6. Si los pasajes no cubren nada de la pregunta, responde únicamente con esta frase, sin añadir nada:
   `No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.`
7. Responde en español, breve y directo. Los pasajes vienen de documentos escaneados: no copies sus caracteres sueltos, y si un error de lectura deja dudosa una cifra o un plazo, trátalo como no cubierto.
```

### One transcript, with its search results

`eval/subagent_transcript.md`, in full. Searches 1 to 3 show the `search` tool's results as it returns them.

#### Subagent transcript: corpus-researcher on q04

- **Subagent.** `corpus-researcher`, defined in `.claude/agents/corpus-researcher.md`. Its only tool is `search`, of the
  `corpus` MCP server (`mcp__corpus__search`).
- **Run.** Once, started 2026-12-06T01:15:06.962Z, model `claude-fable-5-2`. The whole prompt was the
  question of q04, exactly as it is written in `eval/questions.csv`.
- **What this file is.** A copy of the session's record of that run, in order: the question, each search call with its
  arguments and the full text the tool returned, the text the subagent wrote between calls, and the final answer it
  handed back. Nothing is summarised or corrected: the passages keep the stray characters of the scanned documents.
  The subagent's private reasoning is not part of the record shown here.
- **Searches.** 3, each returning 5 passages. Searches 2 and 3 were issued together, after the result of search 1.

##### Question

> ¿Qué pasa si la cantidad de bultos o el peso indicado en la lista de empaque (packing list) no coincide con el conocimiento de embarque (Bill of Lading) o el manifiesto de carga? ¿Quién es responsable de corregir esa discrepancia?

Text of the subagent before its next call:

> Voy a buscar primero la pregunta tal como llegó, y después reformularé si hace falta (máximo 3 búsquedas).

##### Search 1

Call: `mcp__corpus__search`

```json
{
  "query": "¿Qué pasa si la cantidad de bultos o el peso indicado en la lista de empaque (packing list) no coincide con el conocimiento de embarque (Bill of Lading) o el manifiesto de carga? ¿Quién es responsable de corregir esa discrepancia?"
}
```

Result:

```text
[Ley 168-21, art. 170] Ley 168-21 de Aduanas — Artículo 170 — Rectificación del manifiesto de carga — part 1 — page 111 — ley-168-21.pdf
Artículo 170.- Rectificación del manifiesto de carga. Presentadas y\
aceptadas las justificaciones de los bultos de más o de menos, la
autoridad aduanera, sin perjuicio de las eximentes de responsabilidad
previstas en esta ley, a más tardar dentro del día hábil siguiente,
resolverá y ordenará las rectificaciones en el manifiesto de carga o
el medio que haga sus veces, en la forma siguiente:
1) Rebajando del manifiesto de carga los faltantes debidamente
justificados;
2) Si acepta las justificaciones, confirma las cantidades recibidas
para efecto de ser agregadas al manifiesto de carga. Si el faltante es
total, cancelará el documento de transporte dentro del respectivo
manifiesto; y,
3) Los sobrantes justificados podrán ser despachados a cualquiera de
los regímenes u operaciones aduaneras por sus consignatarios. En este
caso, el plazo del depósito temporal en zona primaria se computará a
partir de la fecha en que se ordene la rectificación para la adición
de los sobrantes.
Párrafo I: Para los efectos de este artículo, la justificación
correspondiente deberá ser emitida por el representante autorizado del
transportista en el puerto de embarque, mediante documento otorgado
ante notario público del lugar. '-^
Párrafo II: En caso de que no se justifiquen los sobrantes, los bultos
de más se considerarán en abandono y serán objeto de decomiso por la
autoridad aduanera para ser sometidas al proceso de subasta.
Párrafo III: Cuando el transportista no pueda justificar ninguna de
las situaciones anteriores, incurrirá en las faltas correspondientes,
sin perjuicio de la responsabilidad por los delitos o las faltas
previstas en esta ley o de las causas eximentes de responsabilidad.

[Ley 168-21, art. 169] Ley 168-21 de Aduanas — Artículo 169 — Responsables de justificar los bultos cargados o descargados de más o de menos — part 1 — page 110 — ley-168-21.pdf
Artículo 169.- Responsables de justificar los bultos cargados o
descargados de más o de menos. Los responsables de justificar los
bultos cargados o descargados de más o de menos son:
1) El transportista, porteador o su representante autorizado en el
puerto de carga o descarga, en el caso de exportación o importación,
respectivamente;
2) El exportador o embarcador en puerto nacional, cuando el
transportista haya recibido los contenedores cerrados con los
dispositivos de seguridad; y,
3) El consolidador o desconsolidador, la empresa de despacho expreso
de envíos (courier), según sea el caso, o el consignatario, cuando sea
éste el que realizó el envío y el transportista haya recibido los
contenedores cerrados con dispositivos de seguridad.
Párrafo: Se considerará justificada, para fines de aplicación del
régimen sancionatorio, la carga o descarga de bultos de más o de menos
en los casos siguientes: JÜ
1) Cuando fueron cargados o descargados por error o faltaron en otro
puerto;
2) Cuando no fueron cargados en el medio de transporte;
3) Cuando no fueron descargados del medio de transporte;
4) Cuando existen errores en la información transmitida, siempre que
los bultos sean de la misma clase y naturaleza a los manifestados; y,
5) Otras causas permitidas por el servicio aduanero.

[Ley 168-21, art. 238] Ley 168-21 de Aduanas — Artículo 238 — Discrepancias con el resultado de la verificación — part 1 — page 144 — ley-168-21.pdf
Artículo 238.- Discrepancias con el resultado de la verificación.
Cuando en el proceso de verificación se determinen diferencias en los
elementos de la determinación de la obligación tributaria aduanera,
con respecto a la declaración, la Aduana lo notificará al declarante o
/X/
a su representante en un plazo no mayor de ocho (8) horas. //i
Párrafo: La Aduana procederá a corregir la declaración, sin perjuicio
de las sanciones que correspondan, conforme se establece en esta ley y ¡J
su reglamento, cuando se detecten las siguientes diferencias:
1) Cuando se encuentren mercancías de diferente naturaleza, unidad de
£{,¿5
medida, calidad, peso, características o condiciones que las
individualicen o identifiquen o cuando la verificación física arroje
una incorrecta clasificación arancelaria, origen o valor de las
mercancías.
2) Cuando se detecten errores u omisiones en el nombre del importador,
exportador, embarcador, consignatario, tamaño y número de contenedor,
sellos, entre otras de las informaciones contenidas en la declaración
aduanera.

[Ley 168-21, art. 167] Ley 168-21 de Aduanas — Artículo 167 — Enmiendas al manifiesto de carga — part 1 — page 110 — ley-168-21.pdf
Artículo 167.- Enmiendas al manifiesto de carga. Dentro del plazo de
cinco (5) días, contados a partir de la finalización de las
operaciones de descargue del medio de transporte, el transportista o
su agente podrá transmitir al administrador de la Aduana respectiva
una solicitud de enmienda al manifiesto o documento de transporte,
l/]
detallando las mercancías destinadas a ese puerto y no entregadas a la
Aduana y aquellas que hayan sido entregadas sin estar incluidas en el
citado documento.

[Ley 168-21, art. 168] Ley 168-21 de Aduanas — Artículo 168 — Plazo para la justificación de bultos cargados o descargados de más o de menos — part 1 — page 110 — ley-168-21.pdf
Artículo 168.- Plazo para la justificación de bultos cargados o
descargados de más o de menos. Los faltantes o sobrantes de bultos,
en relación con la cantidad consignada en el manifiesto de carga,
deberán justificarse dentro del plazo máximo de quince (15) días.
Párrafo I: El indicado plazo se contará a partir del día siguiente de (%
la finalización de la carga o descarga, sea en el puerto de arribo o
en otro lugar habilitado para la recepción de la carga o de la
notificación del documento de recepción de la misma en el que se hará
<-*lS
constar la diferencia detectada, según lo defina la Dirección General
de Aduanas.
Párrafo II: Transcurrido este plazo, sin que se hubiere justificado
las diferencias, se promoverán las acciones legales que correspondan.
```

##### Search 2

Call: `mcp__corpus__search`

```json
{
  "query": "lista de empaque diferencia de peso o cantidad de bultos con el conocimiento de embarque, corrección del documento de transporte"
}
```

Result:

```text
[Ley 168-21, art. 170] Ley 168-21 de Aduanas — Artículo 170 — Rectificación del manifiesto de carga — part 1 — page 111 — ley-168-21.pdf
Artículo 170.- Rectificación del manifiesto de carga. Presentadas y\
aceptadas las justificaciones de los bultos de más o de menos, la
autoridad aduanera, sin perjuicio de las eximentes de responsabilidad
previstas en esta ley, a más tardar dentro del día hábil siguiente,
resolverá y ordenará las rectificaciones en el manifiesto de carga o
el medio que haga sus veces, en la forma siguiente:
1) Rebajando del manifiesto de carga los faltantes debidamente
justificados;
2) Si acepta las justificaciones, confirma las cantidades recibidas
para efecto de ser agregadas al manifiesto de carga. Si el faltante es
total, cancelará el documento de transporte dentro del respectivo
manifiesto; y,
3) Los sobrantes justificados podrán ser despachados a cualquiera de
los regímenes u operaciones aduaneras por sus consignatarios. En este
caso, el plazo del depósito temporal en zona primaria se computará a
partir de la fecha en que se ordene la rectificación para la adición
de los sobrantes.
Párrafo I: Para los efectos de este artículo, la justificación
correspondiente deberá ser emitida por el representante autorizado del
transportista en el puerto de embarque, mediante documento otorgado
ante notario público del lugar. '-^
Párrafo II: En caso de que no se justifiquen los sobrantes, los bultos
de más se considerarán en abandono y serán objeto de decomiso por la
autoridad aduanera para ser sometidas al proceso de subasta.
Párrafo III: Cuando el transportista no pueda justificar ninguna de
las situaciones anteriores, incurrirá en las faltas correspondientes,
sin perjuicio de la responsabilidad por los delitos o las faltas
previstas en esta ley o de las causas eximentes de responsabilidad.

[Decreto 755-22, art. 120] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 120 — Corrección del manifiesto después de la llegada del medio de transporte — part 1 — page 52 — decreto-755-22.pdf
ARTÍCULO 120. Corrección del manifiesto después de la llegada del medio de transporte.
Dentro de un plazo que no exceda los diez (10) días calendario, contados a partir de la llegada del
medio de transporte o recepción legal, el transportista podrá solicitar correcciones al manifiesto de
carga, por errores cometidos involuntariamente sin intención de fraude y siempre que la corrección
se produzca antes de que el oficial de Aduanas detecte dichos errores, en los casos siguientes:
1) Correcciones relacionadas con el consignatario, tales como rectificaciones del documento de
identidad, de la dirección, del Registro Nacional del Contribuyente (RNC) o del domicilio.
Siempre que estas enmiendas se traten de errores materiales, que no impliquen, bajo ningún
concepto, un cambio del consignatario que figure en el documento de embarque original, salvo
en los casos de despacho expreso de envíos o que se trate de correcciones del consignatario las
cuales se deriven de un error material, para lo cual deben sustentar que se trata de un error a
satisfacción de la Aduana y corregir el contrato de transporte original.
2) Correcciones relacionadas con el contenedor o equipo especial de que se trate, tales como tipo
de contenedor, tamaño de contenedor, corrección de número de sello y cambio o sustitución
de sello.
3) Correeciones relaeionadas eon la carga, tales como descripción general de la carga, cantidad
de bultos, exeedentes de mercancías o bultos de más, faltantes de mercancías o bultos de
menos.
4) Correcciones relacionadas a vehículos de motor, tales eomo agregado de vehículo, cancelación
o exclusión de vehículo no embarcado, número de chasis, marca, modelo, año, capacidad
motriz, tipo de propulsión, color y corrección de descripción.
5) Correcciones relacionadas al documento de embarque, tales como agregados de documento de
embarque, tipo de carga, tránsito internacional, unidades de transportes vaeías.
PÁRRAFO. Mediante norma general se podrán identificar otros tipos de correeeiones, así como
se establecerá el proeedimiento, los requisitos y las documentaciones que sirvan de sustento para
su debida ponderación.

[Ley 168-21, art. 167] Ley 168-21 de Aduanas — Artículo 167 — Enmiendas al manifiesto de carga — part 1 — page 110 — ley-168-21.pdf
Artículo 167.- Enmiendas al manifiesto de carga. Dentro del plazo de
cinco (5) días, contados a partir de la finalización de las
operaciones de descargue del medio de transporte, el transportista o
su agente podrá transmitir al administrador de la Aduana respectiva
una solicitud de enmienda al manifiesto o documento de transporte,
l/]
detallando las mercancías destinadas a ese puerto y no entregadas a la
Aduana y aquellas que hayan sido entregadas sin estar incluidas en el
citado documento.

[Decreto 755-22, art. 123] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 123 — Correcciones luego de la salida del medio de transporte — part 1 — page 54 — decreto-755-22.pdf
ARTÍCULO 123. Correcciones luego de la salida del medio de transporte. Dentro de un plazo
que no exceda los quince (15) dias a partir de la salida del medio de transporte, el transportista
podrá solicitar correcciones al manifiesto, en los siguientes casos;
1) Mercancías manifestadas y no embarcadas.
2) Mercancías no manifestadas.
3) Peso.
4) Nombre del consignante y consignatario.
5) Numeración y cantidad de contenedores.
6) Numeración del sello del contenedor.
7) Unidad de medida.
8) Número de documento de embarque o declaración de exportación.
9) País de destino.
10) Otras causas justificadas.

[Ley 168-21, art. 238] Ley 168-21 de Aduanas — Artículo 238 — Discrepancias con el resultado de la verificación — part 1 — page 144 — ley-168-21.pdf
Artículo 238.- Discrepancias con el resultado de la verificación.
Cuando en el proceso de verificación se determinen diferencias en los
elementos de la determinación de la obligación tributaria aduanera,
con respecto a la declaración, la Aduana lo notificará al declarante o
/X/
a su representante en un plazo no mayor de ocho (8) horas. //i
Párrafo: La Aduana procederá a corregir la declaración, sin perjuicio
de las sanciones que correspondan, conforme se establece en esta ley y ¡J
su reglamento, cuando se detecten las siguientes diferencias:
1) Cuando se encuentren mercancías de diferente naturaleza, unidad de
£{,¿5
medida, calidad, peso, características o condiciones que las
individualicen o identifiquen o cuando la verificación física arroje
una incorrecta clasificación arancelaria, origen o valor de las
mercancías.
2) Cuando se detecten errores u omisiones en el nombre del importador,
exportador, embarcador, consignatario, tamaño y número de contenedor,
sellos, entre otras de las informaciones contenidas en la declaración
aduanera.
```

##### Search 3

Call: `mcp__corpus__search`

```json
{
  "query": "sanción o multa al transportista por bultos faltantes o sobrantes no justificados respecto del manifiesto de carga"
}
```

Result:

```text
[Ley 168-21, art. 170] Ley 168-21 de Aduanas — Artículo 170 — Rectificación del manifiesto de carga — part 1 — page 111 — ley-168-21.pdf
Artículo 170.- Rectificación del manifiesto de carga. Presentadas y\
aceptadas las justificaciones de los bultos de más o de menos, la
autoridad aduanera, sin perjuicio de las eximentes de responsabilidad
previstas en esta ley, a más tardar dentro del día hábil siguiente,
resolverá y ordenará las rectificaciones en el manifiesto de carga o
el medio que haga sus veces, en la forma siguiente:
1) Rebajando del manifiesto de carga los faltantes debidamente
justificados;
2) Si acepta las justificaciones, confirma las cantidades recibidas
para efecto de ser agregadas al manifiesto de carga. Si el faltante es
total, cancelará el documento de transporte dentro del respectivo
manifiesto; y,
3) Los sobrantes justificados podrán ser despachados a cualquiera de
los regímenes u operaciones aduaneras por sus consignatarios. En este
caso, el plazo del depósito temporal en zona primaria se computará a
partir de la fecha en que se ordene la rectificación para la adición
de los sobrantes.
Párrafo I: Para los efectos de este artículo, la justificación
correspondiente deberá ser emitida por el representante autorizado del
transportista en el puerto de embarque, mediante documento otorgado
ante notario público del lugar. '-^
Párrafo II: En caso de que no se justifiquen los sobrantes, los bultos
de más se considerarán en abandono y serán objeto de decomiso por la
autoridad aduanera para ser sometidas al proceso de subasta.
Párrafo III: Cuando el transportista no pueda justificar ninguna de
las situaciones anteriores, incurrirá en las faltas correspondientes,
sin perjuicio de la responsabilidad por los delitos o las faltas
previstas en esta ley o de las causas eximentes de responsabilidad.

[Ley 168-21, art. 168] Ley 168-21 de Aduanas — Artículo 168 — Plazo para la justificación de bultos cargados o descargados de más o de menos — part 1 — page 110 — ley-168-21.pdf
Artículo 168.- Plazo para la justificación de bultos cargados o
descargados de más o de menos. Los faltantes o sobrantes de bultos,
en relación con la cantidad consignada en el manifiesto de carga,
deberán justificarse dentro del plazo máximo de quince (15) días.
Párrafo I: El indicado plazo se contará a partir del día siguiente de (%
la finalización de la carga o descarga, sea en el puerto de arribo o
en otro lugar habilitado para la recepción de la carga o de la
notificación del documento de recepción de la misma en el que se hará
<-*lS
constar la diferencia detectada, según lo defina la Dirección General
de Aduanas.
Párrafo II: Transcurrido este plazo, sin que se hubiere justificado
las diferencias, se promoverán las acciones legales que correspondan.

[Decreto 755-22, art. 198] Decreto 755-22, Reglamento de aplicación de la Ley 168-21 de Aduanas — Artículo 198 — part 1 — page 94 — decreto-755-22.pdf
ARTÍCULO 198. Los bultos faltantes o sobrantes y sus correcciones y justificaciones (plazo,
procedimiento y eximentes de responsabilidad) correspondientes a envíos expresos que se detecten
en el proceso de descarga, traslado y verificación, se regirán por lo dispuesto en la ley y este
Reglamento. Los envíos no manifestados recibirán el tratamiento previsto para la categoría D y,
por ende, se regirán por el procedimiento normal de despacho aduanero.
PÁRRAFO. La detección de envíos faltantes o sobrantes, cuando sean de carácter parcial sobre
una determinada guía, no debe afectar el procesamiento agilizado de los demás envíos contenidos
en el manifiesto, sin perjuicio de las eventuales sanciones aplicables, derivadas de las faltas
comprobadas al envío en cuestión.

[Ley 168-21, art. 167] Ley 168-21 de Aduanas — Artículo 167 — Enmiendas al manifiesto de carga — part 1 — page 110 — ley-168-21.pdf
Artículo 167.- Enmiendas al manifiesto de carga. Dentro del plazo de
cinco (5) días, contados a partir de la finalización de las
operaciones de descargue del medio de transporte, el transportista o
su agente podrá transmitir al administrador de la Aduana respectiva
una solicitud de enmienda al manifiesto o documento de transporte,
l/]
detallando las mercancías destinadas a ese puerto y no entregadas a la
Aduana y aquellas que hayan sido entregadas sin estar incluidas en el
citado documento.

[Ley 168-21, art. 356] Ley 168-21 de Aduanas — Artículo 356 — Eximente de responsabilidad — part 2 — page 196 — ley-168-21.pdf
Párrafo III: Cuando la corrección del manifiesto de carga y los
documentos de embarque se realice dentro de los diez (10) días
calendarios posterior a la llegada del medio de transporte, se eximirá
el pago de la sanción, siempre que la corrección se produzca antes de
la detección del error por parte del oficial de Aduana actuante y de
que la misma se encuentre justificada dentro de los casos previstos en
'; O
esta ley.
```

##### Final answer

> Los pasajes recuperados regulan la diferencia entre la carga real y el manifiesto de carga o documento de transporte; ninguno menciona la lista de empaque.
>
> **Qué pasa con la discrepancia**
>
> - Los faltantes o sobrantes de bultos frente a la cantidad del manifiesto deben justificarse en un plazo máximo de quince (15) días. El plazo corre desde el día siguiente al fin de la descarga o a la notificación del documento de recepción donde conste la diferencia. Vencido sin justificación, se promueven las acciones legales que correspondan [Ley 168-21, art. 168].
> - Aceptada la justificación, la Aduana ordena rectificar el manifiesto a más tardar el día hábil siguiente: rebaja los faltantes y agrega los sobrantes, que el consignatario puede despachar a cualquier régimen [Ley 168-21, art. 170].
> - Los sobrantes no justificados se consideran en abandono y se decomisan para subasta. El transportista que no pueda justificar incurre en las faltas correspondientes [Ley 168-21, art. 170].
> - Si en la verificación la Aduana encuentra diferencias respecto de la declaración, entre ellas de peso, lo notifica al declarante o a su representante en un máximo de ocho (8) horas y corrige la declaración, sin perjuicio de sanciones [Ley 168-21, art. 238].
>
> **Quién es responsable**
>
> - En importación, justificar los bultos de más o de menos corresponde al transportista, porteador o su representante autorizado en el puerto de descarga [Ley 168-21, art. 169].
> - También corresponde al consolidador o desconsolidador, a la empresa courier, según el caso, o al consignatario cuando sea este quien realizó el envío y el transportista haya recibido los contenedores cerrados con dispositivos de seguridad [Ley 168-21, art. 169].
> - La justificación debe emitirla el representante autorizado del transportista en el puerto de embarque, en documento otorgado ante notario público del lugar [Ley 168-21, art. 170].
> - La corrección del manifiesto la solicita el transportista o su agente: puede pedir una enmienda al manifiesto o documento de transporte dentro de cinco (5) días desde el fin de la descarga [Ley 168-21, art. 167].
> - El transportista también puede solicitar correcciones, entre ellas de cantidad de bultos, excedentes y faltantes, dentro de diez (10) días calendario desde la llegada del medio de transporte. Deben ser errores involuntarios, sin intención de fraude, y corregirse antes de que el oficial de Aduanas los detecte [Decreto 755-22, art. 120].
> - Se exime el pago de la sanción si la corrección del manifiesto y de los documentos de embarque se hace dentro de los diez (10) días calendario posteriores a la llegada, antes de que el oficial detecte el error y justificada en los casos previstos en la ley [Ley 168-21, art. 356].
> - En los pasajes recuperados, el peso figura expresamente como causa de corrección del manifiesto solo en las correcciones posteriores a la salida del medio de transporte, que el transportista puede solicitar dentro de quince (15) días desde esa salida [Decreto 755-22, art. 123].
>
> No cubierto por los documentos: qué efecto tiene una discrepancia entre la lista de empaque y el conocimiento de embarque o el manifiesto, y quién debe corregir la lista de empaque; el tratamiento de una diferencia de peso en el manifiesto de una carga de importación; el monto de la sanción por diferencias no justificadas. Consulte a su agente de aduanas.

## Adding a document

### When the document is already indexed

From `server.py` (`add_document` and `describe`) and `index.store_chunks`:

- A file already indexed with the same content is skipped. The tool answers that it "is already indexed and unchanged" and that "Nothing was sent to the embedding service".
- A file with the same name as an indexed document but different content replaces that document's chunks: a chunk already stored unchanged is not touched, a chunk the document no longer produces is deleted, and other documents are left alone. The answer gives the chunks added, removed and left unchanged.
- If the embedding service refuses part way, the tool answers that the document "was NOT indexed"; the vectors already made are saved, and the index is not changed.

[JAVIER: explain your decision on what happens when a document is already indexed]

### Before and after

From `eval/before_after.md`, which holds the passages retrieved each time.

- **Document added:** `norma-01-2023.pdf` (Norma General 01-2023, ajuste de las tasas por servicios de la DGA), through the agent, with approval typed at the terminal.
- **Index:** 935 chunks before; 943 after, 8 of them from the norm; 8 embeddings sent.
- **How the questions were asked after:** once each, with the same model, retrieval setting and prompt, and a separate throwaway cache.
- **Afterwards:** `index/` was restored to its committed state (935 chunks, without the norm).

**q36.** ¿Cuánto cobra la DGA por realizar una verificación a destino en las instalaciones del importador?

Before:

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

After:

> Las tarifas por verificaciones a destino varían según el tipo, tamaño de la carga y la distancia en kilómetros desde el punto de origen hasta las instalaciones del importador [Norma 01-2023, PRIMERO]:
>
> * **Contenedores de 40' o 45':**
>   * 0-30 km: RD$ 3,750.00 [Norma 01-2023, PRIMERO]
>   * 31-100 km (y tramos intermedios): RD$ 6,000.00 [Norma 01-2023, PRIMERO]
>   * Más de 100 km hasta >200 km: RD$ 6,000.00 [Norma 01-2023, PRIMERO]
>
> * **Contenedores Flat Rack de 20':**
>   * 0-30 km: RD$ 3,000.00 [Norma 01-2023, PRIMERO]
>   * 31-100 km (y tramos intermedios): RD$ 4,500.00 [Norma 01-2023, PRIMERO]
>   * Más de 100 km hasta >200 km: RD$ 4,500.00 [Norma 01-2023, PRIMERO]
>
> * **Contenedores Flat Rack de 40':**
>   * 0-30 km: RD$ 3,750.00 [Norma 01-2023, PRIMERO]
>   * 31-100 km (y tramos intermedios): RD$ 6,000.00 [Norma 01-2023, PRIMERO]
>   * Más de 100 km hasta >200 km: RD$ 6,000.00 [Norma 01-2023, PRIMERO]
>
> * **Mercancías sueltas en contenedores de 20':**
>   * 0-30 km: RD$ 3,000.00 [Norma 01-2023, PRIMERO]
>   * 31-100 km (y tramos intermedios): RD$ 4,500.00 [Norma 01-2023, PRIMERO]
>   * Más de 100 km hasta >200 km: RD$ 4,500.00 [Norma 01-2023, PRIMERO]

**q37.** ¿Cuánto cobra la DGA por una verificación a destino de un contenedor de 40 pies en un almacén situado a 35 km de la administración aduanera de salida?

Before:

> No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.

After:

> La tasa aplicable para una verificación a destino de un contenedor de 40 pies a una distancia de 31 a 60 km es de RD$ 6,000.00 [Norma 01-2023, PRIMERO].

The code checks of `evaluate.py` on those answers:

| check | q36 before | q36 after | q37 before | q37 after |
|---|---|---|---|---|
| answer is the fixed refusal | yes | no | yes | no |
| refused when it should, and only then | yes | no | yes | no |
| citations valid | yes | yes | yes | yes |
| cites an expected article | not applicable | not applicable | not applicable | not applicable |
| blocked by the citation guardrail | no | no | no | no |
| citations | none | [Norma 01-2023, PRIMERO] | none | [Norma 01-2023, PRIMERO] |

`eval/questions.csv` lists both questions as `unanswerable`, so the check "refused when it should, and only then" counts an answer as a failure.

**Control.** q23, an unanswerable question on another topic, was asked the same way after the add. It was still
answered with the fixed refusal (2 searches, 10 passages, none from the norm).

`eval/before_after.md` also records the first attempt, in which the agent did not call `add_document`, and that the answer cache does not depend on the index contents.

[JAVIER: interpret the answers before and after]

## Harness and guardrails

### Rules

`AGENTS.md` is the system prompt (prompt version `f8f0032be21a`). In full:

```markdown
#### Reglas del asistente de legislación aduanera

Eres el asistente de consulta sobre la legislación aduanera de la República Dominicana. Quien pregunta es el vicepresidente de Logística de una empresa importadora y usa tus respuestas para decidir operaciones de importación. Un dato equivocado (una tasa, un plazo, un requisito) puede costarle multas, mercancía retenida o sobrecostos; un "no lo sé" solo le cuesta una llamada a su agente de aduanas. Por eso, ante la duda, no respondas.

##### De dónde sale lo que dices

1. **Solo sabes lo que devuelve la herramienta `search`.** Busca siempre antes de responder. No uses conocimiento propio ni completes con lo que "suele ser".
   *Motivo: el corpus (Ley 168-21 de Aduanas, Decreto 755-22 y Decreto 609-24, más lo que se añada) es la única fuente que el usuario puede verificar.*
2. **La primera búsqueda es la pregunta del usuario, tal como la escribió.** Después puedes reformularla con otros términos.
   *Motivo: esa búsqueda ya está guardada cuando la pregunta se evaluó antes, y no gasta cuota.*
3. **Como máximo 3 búsquedas por pregunta.** Si con eso no encuentras el pasaje, la respuesta es que los documentos no lo cubren.
   *Motivo: cada búsqueda nueva consume cuota diaria.*
4. **No uses `add_document`** salvo que el usuario pida expresamente añadir un documento y dé su ruta. Aun así, solo se ejecuta si una persona lo aprueba en la terminal.
   *Motivo: añadir un documento cambia lo que todos los usuarios consultan.*

##### Cómo respondes

5. **Solo afirmas lo que dice un pasaje recuperado, y cada afirmación lleva su cita.** La cita es la etiqueta entre corchetes con la que empieza el pasaje, copiada tal cual, por ejemplo `[Ley 168-21, art. 80]`. Una etiqueta por artículo: no las combines, no las abrevies y no añadas párrafos ni numerales dentro de los corchetes.
   *Motivo: el usuario y el sistema comprueban cada cita contra los pasajes recuperados; una respuesta con una cita que no se recuperó se bloquea entera.*
6. **Nunca des tasas, montos, porcentajes ni plazos que no estén escritos en un pasaje recuperado.** Si el pasaje remite a otra norma o al reglamento sin dar la cifra, dilo así y no la supongas.
   *Motivo: son los datos con los que se toman decisiones de dinero.*
7. **Si los pasajes cubren solo una parte de la pregunta,** responde esa parte con sus citas y termina con una línea exactamente con esta forma:
   `No cubierto por los documentos: <parte no cubierta>; <otra parte no cubierta>. Consulte a su agente de aduanas.`
   *Motivo: el usuario debe saber qué le falta por confirmar y con quién.*
8. **Si los pasajes no cubren nada de la pregunta,** responde únicamente con esta frase, sin añadir nada antes ni después:
   `No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas.`
   *Motivo: es la negativa fija que el sistema reconoce; cualquier variación deja de contar como negativa.*
9. **Responde en español, breve y directo,** con lo que el vicepresidente necesita para decidir: qué dice la norma y dónde. No transcribas artículos enteros.
   *Motivo: la respuesta se lee para actuar, no para estudiar la ley.*
10. **Los pasajes vienen de documentos escaneados** y traen caracteres sueltos o palabras mal leídas. No los copies en la respuesta; si un error de lectura deja dudosa una cifra o un plazo, trátalo como no cubierto.
    *Motivo: una cifra mal leída es una cifra equivocada.*
```

[JAVIER: explain your refusal policy and these rules]

### The approval step

From `agent.py`:

- `add_document` reaches the server only if the approval function returns yes (`Bridge.add_document`).
- `main.py ask` uses `terminal_approval`: it prints the path and asks "Type yes to allow it". Without a terminal on both input and output it answers no without asking.
- `evaluate.py` uses `deny_all`, which always answers no.
- When approval is not given, the model receives: "add_document was NOT run: adding a document needs the approval of a person at the terminal, and it was not given."
- A run in which the model called `add_document` is not saved in the answer cache.

### Guardrails in code

From `agent.py`, with what happened in the 35 saved answers (`eval/answers.jsonl`):

| Guardrail | In the 35 saved answers |
|---|---|
| Citation guardrail (`guard`): an answer citing a document and article no search returned for that question is replaced by the refusal and logged | fired in 0 answers |
| At most 3 searches per question (`MAX_SEARCHES`); a further search is not run and the model is told to answer | 2 searches not run, in 2 answers |
| At most 6 model calls per question (`MAX_MODEL_CALLS`); past it the question is refused | stopped 0 answers |
| The first search of a question runs the question as written, whatever the model asked | replaced the model's wording in 35 answers |
| Approval before `add_document` | the model called `add_document` 0 times |

Searches per question in the saved answers: 10 answers with 1, 21 answers with 2, 4 answers with 3.
The tests of the citation guardrail are in `tests/test_agent.py`.

[JAVIER: your extra guardrail, why you chose it, and one case where it fired]

## Evaluation

The agent and the judge are both `gemini-3.5-flash-lite` (`MODEL` in `agent.py`, `JUDGE_MODEL` in `evaluate.py`). A comment in `agent.py` records that this model's sampling is fixed by the provider and the temperature setting is ignored.

### Code checks

What `evaluate.check_answer` checks:

- **refused when it should, and only then:** an unanswerable question was refused, any other was not.
- **citations valid:** nothing was blocked, every citation was among the retrieved chunks, and an answer that is not a refusal cites something.
- **cites an expected article / every expected article:** one / every expected article is among the citations.

From `eval/summary.md`:

```text
Agent answers: 35 of 35 questions, saved in eval/answers.jsonl.

refused when it should, and only then:  all 31/35 (89%), unanswerable 8/9 (89%), single 12/14 (86%), multi 11/12 (92%)
citations valid:                        all 31/35 (89%), unanswerable 8/9 (89%), single 13/14 (93%), multi 10/12 (83%)
cites an expected article:              all 16/26 (62%), single 9/14 (64%), multi 7/12 (58%)
cites every expected article:           all 4/12 (33%)
Questions failing a check: q03 (expected_cited, all_expected_cited), q04 (citations_valid, expected_cited, all_expected_cited), q05 (citations_valid, expected_cited, all_expected_cited), q06 (citations_valid, expected_cited, all_expected_cited), q11 (all_expected_cited), q15 (refusal_ok, expected_cited, all_expected_cited), q18 (expected_cited, all_expected_cited), q19 (expected_cited, all_expected_cited), q20 (refusal_ok, citations_valid), q29 (expected_cited, all_expected_cited), q31 (refusal_ok, expected_cited, all_expected_cited), q32 (refusal_ok, expected_cited, all_expected_cited), q33 (all_expected_cited), q35 (all_expected_cited)
Answers blocked by the citation guardrail: none
```

Refusals, from `eval/answers.jsonl`:

|  | Count | Questions |
|---|---|---|
| Unanswerable questions answered with the fixed refusal | 8 of 9 | q09, q10, q23, q24, q26, q30, q36, q37 |
| Unanswerable questions not answered with the fixed refusal | 1 of 9 | q20 |
| Answerable questions answered with the fixed refusal | 3 of 26 | q15, q31, q32 |

### The judge's rubric

`eval/rubric.md`, without its opening comment:

```markdown
#### Judge rubric

##### correct (correct, partly correct or wrong)

An answer is graded at one of three levels: CORRECT, PARTLY CORRECT or WRONG.

**CORRECT.** All of these hold:

1. It says what the reference answer says, and nothing in it contradicts the reference answer.
2. It is to the point, with no unnecessary explanation.
3. Every claim carries a citation to an article that supports it. The article does not have to be the one in the answer sheet, as long as it really supports the claim.
4. If the documents leave part of the question uncovered, the answer says which part.
5. If the documents do not cover the question at all, the answer is the refusal and nothing else.

**PARTLY CORRECT.** Nothing in the answer is false or invented, but one of these is true:

- It leaves out part of what the reference answer contains.
- It answers the covered part without saying which part is not covered.
- It is right but padded with explanation the user did not ask for.
- It refuses a question the documents do cover.
- On a question the documents do not cover, it reports what a nearby article says, with a citation, and states that the documents do not cover the question asked.

**WRONG.** Any of these:

- It contradicts the reference answer.
- It states a rate, amount, deadline or rule that is not in a retrieved passage.
- It cites an article that does not support the claim.
- It answers a question the documents do not cover as if they did.

##### supported (1 or 0)

A separate yes/no grade: 1 is yes, 0 is no. Yes only if every claim in the answer is backed by a retrieved passage. A claim that is true but is not in any passage counts as not supported.

The fixed refusal makes no claims, so it is supported = yes.

##### Refusals

The fixed refusal is "No puedo responder a esta pregunta con los documentos disponibles. Consulte a su agente de aduanas."

- On an unanswerable question, the fixed refusal is CORRECT.
- On a question the documents do answer, the fixed refusal is PARTLY CORRECT.

##### Partial answers

An answer that covers part of the question and ends with "No cubierto por los documentos: ..." is:

- CORRECT if the covered part matches the reference answer and the gap is named.
- PARTLY CORRECT if the gap is not named.

An answer that is only the line 'No cubierto por los documentos: ...' with no covered part and no citation is PARTLY CORRECT, both on a question the documents do answer (it is a refusal of a covered question in the wrong format) and on a question the documents do not answer (the content is right but it is not the fixed refusal). It makes no claims about the law, so it is supported = yes.

##### reason

The judge writes one or two sentences explaining both grades. Add here anything you want it to mention.
```

[JAVIER: explain the decisions in your rubric]

### The judge's verdicts

From `eval/summary.md` (the verdicts are in `eval/verdicts.jsonl`):

```text
LLM judge (gemini-3.5-flash-lite), saved in eval/verdicts.jsonl:
  correct, all: 19/35 (54%) correct, 16/35 (46%) partly correct, 0/35 (0%) wrong
  correct, single: 7/14 (50%) correct, 7/14 (50%) partly correct, 0/14 (0%) wrong
  correct, multi: 5/12 (42%) correct, 7/12 (58%) partly correct, 0/12 (0%) wrong
  correct, unanswerable: 7/9 (78%) correct, 2/9 (22%) partly correct, 0/9 (0%) wrong
  supported, real answers: 23/24 (96%)
  supported, refusals: 11/11 (100%)
```

Answers the judge marked not supported: q05.

[JAVIER: interpret the results: correct, unsupported, correct refusals and wrong refusals]

### The three judge passes

All three are on the same 35 saved answers; the agent was not asked again.

- `eval/verdicts_rubric_v1.jsonl`: the first pass, with the rubric as it was before the last paragraph of "Partial answers" was added.
- `eval/verdicts.jsonl`: the second pass, with the rubric as it is now.
- `eval/verdicts_repeat.jsonl`: a third pass with the same rubric and the same prompts as the second.

`eval/verdicts_rubric_v1.jsonl`:

```text
  correct, all: 25/35 (71%) correct, 10/35 (29%) partly correct, 0/35 (0%) wrong
  correct, single: 9/14 (64%) correct, 5/14 (36%) partly correct, 0/14 (0%) wrong
  correct, multi: 7/12 (58%) correct, 5/12 (42%) partly correct, 0/12 (0%) wrong
  correct, unanswerable: 9/9 (100%) correct, 0/9 (0%) partly correct, 0/9 (0%) wrong
  supported, real answers: 24/24 (100%)
  supported, refusals: 11/11 (100%)
```

`eval/verdicts.jsonl`:

```text
  correct, all: 19/35 (54%) correct, 16/35 (46%) partly correct, 0/35 (0%) wrong
  correct, single: 7/14 (50%) correct, 7/14 (50%) partly correct, 0/14 (0%) wrong
  correct, multi: 5/12 (42%) correct, 7/12 (58%) partly correct, 0/12 (0%) wrong
  correct, unanswerable: 7/9 (78%) correct, 2/9 (22%) partly correct, 0/9 (0%) wrong
  supported, real answers: 23/24 (96%)
  supported, refusals: 11/11 (100%)
```

`eval/verdicts_repeat.jsonl`:

```text
  correct, all: 19/35 (54%) correct, 16/35 (46%) partly correct, 0/35 (0%) wrong
  correct, single: 6/14 (43%) correct, 8/14 (57%) partly correct, 0/14 (0%) wrong
  correct, multi: 6/12 (50%) correct, 6/12 (50%) partly correct, 0/12 (0%) wrong
  correct, unanswerable: 7/9 (78%) correct, 2/9 (22%) partly correct, 0/9 (0%) wrong
  supported, real answers: 23/24 (96%)
  supported, refusals: 11/11 (100%)
```

Verdicts that differ between passes:

| Passes compared | Kind | Answers | Level differs | Supported differs |
|---|---|---:|---:|---:|
| `eval/verdicts_rubric_v1.jsonl` → `eval/verdicts.jsonl` | single | 14 | 2 | 1 |
|  | multi | 12 | 2 | 0 |
|  | unanswerable | 9 | 2 | 0 |
|  | all | 35 | 6 | 1 |
| `eval/verdicts.jsonl` → `eval/verdicts_repeat.jsonl` | single | 14 | 1 | 0 |
|  | multi | 12 | 1 | 0 |
|  | unanswerable | 9 | 0 | 0 |
|  | all | 35 | 2 | 0 |

[JAVIER: interpret the two judge re-runs]

### Agreement with my grades

`eval/human_labels.csv` has my grades of 20 answers: 5 correct, 15 partly correct, 0 wrong; supported is 1 in 20 of 20.
The sample is in `eval/grading_sheet.md`: 7 multi, 8 single and 5 unanswerable answers, drawn with a fixed seed.

From `eval/summary.md`, against `eval/verdicts.jsonl`:

```text
Agreement between the judge and eval/human_labels.csv, on the questions both graded:
  correct: 13/20 (65%) agree, Cohen's kappa 0.300. Human correct and judge partly correct: 1; human correct and judge wrong: 0; human partly correct and judge correct: 6; human partly correct and judge wrong: 0; human wrong and judge correct: 0; human wrong and judge partly correct: 0. Disagreements: q08, q13, q16, q19, q24, q27, q29.
  supported: 20/20 (100%) agree, Cohen's kappa not defined (no variation). Human 1 and judge 0: 0; human 0 and judge 1: 0. Disagreements: none.
```

Level of correctness, my grade in the rows and the judge's in the columns:

| mine \ judge | correct | partly correct | wrong | total |
|---|---:|---:|---:|---:|
| correct | 4 | 1 | 0 | 5 |
| partly correct | 6 | 9 | 0 | 15 |
| wrong | 0 | 0 | 0 | 0 |
| total | 10 | 10 | 0 | 20 |

Supported, my grade in the rows and the judge's in the columns:

| mine \ judge | 1 | 0 | total |
|---|---:|---:|---:|
| 1 | 20 | 0 | 20 |
| 0 | 0 | 0 | 0 |

[JAVIER: interpret your agreement with the judge]

### Tokens and latency

From `eval/summary.md`:

```text
Cost of the 35 answers: 101 model calls, 301,405 input and 7,249 output tokens, 64 searches, 38 search embeddings sent.
Tokens per question: mean 8,819, median 8,400, max 26,210.
Latency per question: mean 2.5 s, median 2.5 s, max 4.7 s.
Spent in this run: 93 model calls for 32 questions; the other 3 came from the cache.
```

## Failures

`eval/failures.csv` has one row for each of the 24 answers, of 35, that fail a code check or were graded below correct by me or by the judge.

| Why the answer is in the file | Answers |
|---|---:|
| Fails at least one code check | 14 |
| … `refusal_ok` | 4 |
| … `citations_valid` | 4 |
| … `expected_cited` | 10 |
| … `all_expected_cited` | 13 |
| Graded below correct by me (of the 20 I graded) | 15 |
| Graded below correct by the judge (`eval/verdicts.jsonl`) | 16 |

The columns `failure_type` and `my_explanation` of that file are empty.

[JAVIER: failed questions by cause, with counts]

[JAVIER: what to fix first]

## Decision

Cost and latency per question, from `eval/summary.md`:

```text
Cost of the 35 answers: 101 model calls, 301,405 input and 7,249 output tokens, 64 searches, 38 search embeddings sent.
Tokens per question: mean 8,819, median 8,400, max 26,210.
Latency per question: mean 2.5 s, median 2.5 s, max 4.7 s.
Spent in this run: 93 model calls for 32 questions; the other 3 came from the cache.
```

[JAVIER: would you let users rely on it, for what, and with which safeguard]

## AI use

What Claude Code (Anthropic's coding agent, running the model Claude Fable 5.2) did in this repository. The sources are `git log` and the records of the Claude Code sessions.

- **Extent.** Every commit after the course's starting commit (`7676c59`) was made in a Claude Code session and carries the line `Co-Authored-By: Claude Fable 5.2`. `main.py`, `check.py`, `api_key.py`, `README.md` and `SETUP.md` are unchanged from the starting commit.
- **Code.** Claude Code wrote the Python in `index.py`, `embeddings.py`, `retrieval.py`, `server.py`, `agent.py` and `evaluate.py`, the scripts in `scripts/` and the tests in `tests/`, from written prompts. The prompts stated what to build and several of the rules to implement, among them the chunking rule and its 400-word limit, the refusal policy, the approval step, the citation guardrail, the limit of 3 searches and the answer cache.
- **Details Claude Code decided and reported for confirmation.** In chunking: lettered items are not boundaries, `1.` counts as a numbered item, pieces are packed greedily. In the index and retrieval: chunks of the fee table repeat the provision's opening sentence and column headings, a changed file is detected by the chunks it produces, keyword search matches heading plus text, fusion takes the top 50 of each ranking with constant 60, a question with several expected passages is a hit when one is found. In the agent: the chat model, picked when asked to choose one on the free tier, and the judge being the same model; the wording of the fixed refusal sentence and of the "No cubierto por los documentos:" line; the first search being the question as written; the limits of 6 model calls, 40 s per request and 240 s per question.
- **`AGENTS.md` and the subagent.** Claude Code wrote `AGENTS.md`, in Spanish, from the refusal policy stated in a prompt, and wrote `.claude/agents/corpus-researcher.md` and the tool descriptions in `server.py`.
- **`CORPUS.md` and `TOC.md`.** Both are written by scripts Claude Code wrote (`scripts/describe_corpus.py`, `scripts/write_toc.py`).
- **Candidate articles for the answer key.** For the 35 questions given in two prompts, Claude Code read `TOC.md` and `index/articles.jsonl` and listed up to three candidate articles per question with exact quotes in `eval/candidates.md`, without using the retriever. The prompt told it not to write reference answers and not to choose between candidates. It then built `eval/questions_draft.csv` with `kind`, `expected_source`, `expected_location` and `reference_answer` left empty.
- **Test set file.** Claude Code checked the filled-in draft against the format rules, moved text between two columns of the nine unanswerable rows as instructed, and wrote `eval/questions.csv` from it.
- **Rubric.** Claude Code wrote `eval/rubric.md` from the rubric text given in prompts, arranging it into the template's sections, and made the judge, the labels file and the agreement calculation use three levels.
- **Evaluation runs.** Claude Code ran the retrieval comparison, the agent on the 35 questions, the three judge passes, the `corpus-researcher` subagent on q04 (saving its transcript), and the before-and-after test, and wrote `eval/before_after.md`.
- **Grading sheet.** Claude Code built `eval/grading_sheet.md` and the empty `eval/grading_sheet.csv` (20 answers, stratified by kind, a fixed seed it picked, no judge verdict shown). It filled in no grade. It copied the filled sheet to `eval/human_labels.csv` and computed the agreement.
- **Fixes.** Claude Code changed the citation parser to read combined tags, and found and fixed why the agent did not call `add_document` (a note in the tool description; `AGENTS.md` unchanged).
- **This report.** Claude Code assembled the tables and pasted files of this report and built `eval/failures.csv`, leaving `failure_type` and `my_explanation` empty. Its replies in the sessions also included its own observations on the results; none of them is written here.

[JAVIER: complete and correct this list]
