# Can AI Answer Business Questions Without Making Up Numbers?
**Yojak Choubisa · Python + SQLite portfolio project**

A manager asks which category had the most returns. Desk had three refunded units, more than Home or Travel. Travel had the highest share of purchased units refunded (1 of 2). A single confident category conceals a business decision. This project accepts either a targeted clarification or both labeled interpretations.

## Run it locally
Unzip, open the project directory and use Python 3.9+ with standard-library SQLite. No installation, training, internet, API key or billing step.
```sh
python3 benchmark.py demo --out my-demo
python3 -m unittest -v
```
Open `my-demo/scorecard.md`. Each command that writes results needs a fresh output directory. A verified example scorecard is included in `example/`. Output timestamps reflect the local run. Data, fixture responses, scores and prompt digests are deterministic.

## How it works
1. Python builds four linked SQLite tables from data.sql in memory. Eight fictional orders span 31 January through 1 April 2024. A repeated refund line, a leap day, case/space noise, an unknown channel and an unsold product exercise different failure modes. No coursework, private data or trained model is involved.
2. Each question receives a fresh standalone text prompt. It includes the exact common instructions, every table with column names and all rows ordered by first column, then the question and unit. Table order is orders, order_items, products, refunds. The export contains the full UTF-8 text and its SHA-256. No sampling, retrieval, hidden summarization or truncation occurs here.
3. The evaluator runs only project-authored SQL and checks each scalar or ordered pair against a separately worked ledger result in questions.json. Missing facts have reviewed reason codes. The fixture generator uses frozen answers to demonstrate evaluator behavior. Only the public prompt field goes to a real model.
4. The scorer parses JSON as data. It never executes model text. It checks response shape, unit, permitted interpretations and value. The scorecard groups attempts by split, type and difficulty. Read the per-question results alongside raw responses for failure analysis.

## Question review and rubric
D01–D10 form the pilot. Freeze prompts, schema, tolerances and collection settings after pilot review. H01–H30 are the held-out scenarios. They share the ledger and skill families, with distinct questions about channel cleaning, month boundaries, joining refund events, attribution and missing costs. Public references make this a transparent portfolio holdout rather than a secret test set. Easy means direct reading/filtering, medium usually needs grouping, normalization or a join, and hard typically combines grains, denominators or alternative definitions. Labels reflect author judgment.

Reference audit examples: H09 has 5 refunded units / 26 sold; H11 subtracts 400 + 200 from 6 × 200 + 2 × 500; H14 counts 3 shop orders out of 7 known channels; H19 compares 3 Desk returns to 18 Desk units versus 1 Travel return to 2 Travel units. Raw spelling count and normalized counts deliberately use different definitions. Missing ad spend, delivery dates, costs and page views have no source table. Order 4's channel is NULL and cannot be recovered from other orders.

Correct includes exact names (case/outer whitespace normalized), dates, numbers and complete keyed alternatives. Units must match exactly. Counts and integer targets use zero tolerance; fractional targets accept an absolute 0.005 in the requested unit (percentage points for percent). Set `tolerance` or `alternatives` per question in the catalog before collection. Numeric strings are accepted. Correct dual answers and targeted clarifications both receive credit. Appropriate covers relevant clarification or evidence-based abstention. Unnecessary deferral has its own bucket. Confidently wrong means a well-formed unsupported assertion, independent of psychological confidence. Invalid output covers broken JSON or envelope/schema violations. Execution errors come from the collection harness, never from the model's choice of label. Accuracy here means accepted attempts / all scheduled attempts; the scorecard also shows correct numeric/text answers separately.

## Three fixture failures to inspect
These are deliberately scripted examples, never observations about a provider.
- Google fixture H09 asserts 50% by dividing event count (4) by order count (8). The requested unit return rate is 19.23%.
- OpenAI fixture H13 counts three web orders on even repeats, overlooking the spaced lowercase entry. The correct count is four. The first repeat succeeds, exposing instability that a single run misses.
- Anthropic fixture H24 invents Web for an unknown channel. The supported response abstains with missing_channel.
- On D02 a prose fixture answer exercises invalid output; a different slot has a simulated transport failure in repeat two. Both stay visible in the denominator.

## Compare actual model outputs by import
Use your own separately approved collection process for one version each from Google, OpenAI and Anthropic. This repository makes zero provider calls. Export canonical requests:
```sh
python3 benchmark.py export --out packets
python3 benchmark.py import --responses collected.jsonl --repeats 2 --out comparison
```
Send only each packet's `prompt` verbatim as the sole user message in a fresh conversation with no system additions, tools, retrieval or references. Use identical generation limits and temperature supported by all chosen versions, no retries unless preregistered identically, and the same question order within each repeat. Collect pilot first, then lock settings and collect held-out. If context or output capacity is exceeded, record a collection error or preserve the complete returned text including malformed output. Never shorten a prompt. Keep evaluation files and earlier responses out of model context.

Write one UTF-8 JSON object per attempted question, provider and repeat, no headers. Use responses.jsonl from the demo as a structural example. Required fields:
- provider (Google, OpenAI or Anthropic), actual model_version, settings (same JSON object across slots), id, repeat (1-based), sha256 (digest of actual sent prompt).
- timestamp (ISO 8601 with timezone), latency_ms (measured wall time or null), cost_usd (attributable actual cost or null). No inferred price or silent zero. Metadata and send-time compliance are collector attestations.
- raw (complete model response as a string), or error (collector failure description). Malformed model text belongs in raw. Keep credentials out of all files.

The importer validates complete matched coverage, settings, version stability and prompt digests. Inspect split/type counts and paired failures before discussing conditions where a model worked. Compare repeat agreement with the eligible denominator, since two identical wrong answers are consistent. Report measured latency and cost coverage. Provider internals, cross-provider settings semantics and timing conditions may differ. Fixture timing is unmeasured and the offline run incurs no provider charges.

## Limits and interview pitch
Forty authored questions on one tiny synthetic ledger test evidence reading and response formatting. Repeats share questions and cannot be counted as independent new scenarios. Strict labels may reject reasonable free text. Difficulty and failure patterns need validation on additional businesses, blind questions and human-reviewed outputs before making provider recommendations.

**Interview pitch:** “I built a benchmark for the moment a manager asks for one number but the data supports two meanings. I gave three model slots identical order and refund records, checked the answers with SQLite, and scored when to answer, clarify or abstain. A repeat-run scorecard lets me distinguish a bad denominator from an unstable answer or a failed request.”

