# LiquiLens MCP: source-cited Indian bank and lender research for AI agents

[![Nine lines on one clock, year by year: stress in world markets, what India pays to borrow, gold, one district's rain and night lights, and one co-operative bank's loans, late repayments and bad loans](https://liquilens.in/sample/instrument.svg)](https://liquilens.in/sample/)

One co-operative bank in Satara, Maharashtra, under everything that reaches it. [Move through the years](https://liquilens.in/sample/).

Made for small and mid-size financial institutions, and for the software they use: co-operative banks, small finance banks, NBFCs, microfinance lenders, brokers and small funds. [What each of them can use today, free or paid](https://liquilens.in/institutions/).

## Connect and ask one question

Hosted Streamable HTTP MCP; no local server or API key for public read-only tools.
Add the products you need to Claude Code:

```sh
claude mcp add --transport http liquilens https://api.liquilens.in/mcp
claude mcp add --transport http seiche https://api.seiche.info/mcp
claude mcp add --transport http undertow https://api.seiche.info/undertow/mcp
```

**Try this first:** What changed in ESAF Small Finance Bank's NPAs? Cite the filing, reporting period and missing disclosures.

[Try it in your browser](https://liquilens.in/start/?task=bank) ·
[Cursor configuration](https://liquilens.in/agents/cursor.json) ·
[Codex commands](https://liquilens.in/agents/codex.txt) ·
[Free three-product starter kit and skill](https://liquilens.in/agents/#connect)

For a connected review, ask for institution evidence → funding context → BTC
exit estimates, with each source date, coverage gap and limitation kept separate.
Client/model costs and fair-use limits may apply. Research calls do not execute trades.

**Endpoint:** `https://api.liquilens.in/mcp` (streamable HTTP, no auth, no install)

LiquiLens is the institution-evidence product of **LIQUILENS PRIVATE LIMITED**,
a registered company in India (CIN **U62011RJ2026PTC116792**). One company, three
connected products: LiquiLens investigates institutions, Seiche explains funding
conditions, and Undertow examines market liquidity. People and AI agents can
follow an exposure across all three while retaining each product's source dates,
coverage gaps and research limits. International access does not imply universal
market coverage or a shared score.

Read the [company and investor story](https://liquilens.in/investors/) and the
[shared company profile](https://liquilens.in/company-profile.json).

**Try it live:** [liquilens.in/developers](https://liquilens.in/developers/) ·
**REST catalog:** [api.liquilens.in/api](https://api.liquilens.in/api)

LiquiLens serves filed asset quality, capital, liquidity and funding figures for Indian lenders, each tied to the
lender's own filing, with free research access by API and MCP. A machine-readable historical-evidence boundary is
served beside every claim.
Anonymous discovery on 26 November 2026 (UTC) returned MCP 1.8.4 with 28 read-only tools
and 7 guided prompts, so an agent
reads the same status, eligibility flags and cited record a human sees. The repository
contract pins the same MCP 1.8.4 at
`f2b65036e73a297cbbf44efc31079079fbade3c6`, with 28 read-only tools and 7 guided prompts.
The capability tables below describe that pinned source.

It now reads both ends of the chain: which institutions are fragile, and whether that
stress is actually crossing into the real economy: companies rolling paper and drawing
credit lines, households falling behind. Channels that cannot be read are named in
`cannot_see` rather than reported as calm.

## Add it

For Hermes and OpenClaw, use the native setup guides:

- [Hermes: configuration, connection checks and a first research task](https://liquilens.in/agents/hermes/)
- [OpenClaw: configuration, discovery checks and a first research task](https://liquilens.in/agents/openclaw/)

The current guides select thirteen research tools across LiquiLens, Seiche and
Undertow, including GIFT City, reference FX and gold scenarios. Their dated
native-client receipts retain the original nine-tool selection and exact
verification scope. Public research requires no account or API key; fair-use
limits apply and your model provider may charge separately.

The [free starter kit](https://liquilens.in/agents/) also includes a Python brief,
a manual n8n funding workflow and configurations for the clients below.

OpenClaw users can also install the optional research instructions from
[ClawHub](https://clawhub.ai/beepboop2025/skills/liquilens-trading-research):

```sh
openclaw skills install @beepboop2025/liquilens-trading-research --version 1.1.0
```

Connect the MCP servers using the OpenClaw guide first. The skill supplies task
instructions and a configuration template; installation does not configure servers
or run research. Its [source bundle](skills/liquilens-trading-research/) is MIT-0;
that license does not relicense source data or API responses.

Checked on 4 October 2026 (UTC): version 1.1.0 is public and ClawHub's
[version-pinned verification result](https://clawhub.ai/api/v1/skills/liquilens-trading-research/verify?ownerHandle=beepboop2025&version=1.1.0)
reports a passed security check with a benign, high-confidence verdict.
Its embedded detailed scanner report retains
seven findings, including medium external-transmission flags for the public MCP
URLs, and reports partial analysis. Review the [versioned security audit](https://clawhub.ai/beepboop2025/skills/liquilens-trading-research/security-audit?version=1.1.0)
before installation and use public research inputs.
Its isolated Linux install recorded the correct version and matched all
three reviewed source files. ClawHub's public verifier and the installed Linux
client's version-pinned `openclaw skills verify` now both report `pass`, with the
generated Skill Card present. The upload is unsigned and has no server-resolved
GitHub import provenance. A fresh isolated macOS install after storage recovery
also matched all three source-file hashes, and its version-pinned verification
reports `pass`. The earlier macOS timeout remains a separate failed attempt.
No model or research tool ran in these checks.
The direct MCP configuration is available independently of the ClawHub skill.

Claude Code:

    claude mcp add --transport http liquilens https://api.liquilens.in/mcp

Codex:

    codex mcp add liquilens --url https://api.liquilens.in/mcp

Gemini CLI: install this repository as an extension, which adds the hosted server.

    gemini extensions install https://github.com/beepboop2025/liquilens-mcp

Cursor: merge the [remote MCP config](https://liquilens.in/developers/recipes/cursor-mcp.json)
into `.cursor/mcp.json` for one project or `~/.cursor/mcp.json` for all projects.
The download includes the companion Seiche funding endpoint. Preserve existing entries.
For an existing Codex config, use the [TOML snippet](https://liquilens.in/developers/recipes/codex-mcp.toml)
and merge its server entries into `~/.codex/config.toml`.

Claude.ai / ChatGPT: add a custom connector or MCP app with the endpoint above where
that feature is available in your workspace.

This repository is the public discovery and documentation mirror. The hosted
implementation is maintained in a private core repository. This public mirror pins
its inspectable capability contract to the reviewed source revision above.
The [official Registry entry](https://registry.modelcontextprotocol.io/v0.1/servers/io.github.beepboop2025%2Fliquilens/versions/latest)
uses the name `io.github.beepboop2025/liquilens`. This repository's Registry
metadata revision 1.8.4 points to the public mirror and free starter kit, with
the product title and the LiquiLens mark. The hosted MCP reports version 1.8.4 at
the same endpoint, so the Registry metadata and the runtime carry one version.
They remain separately verified contracts. The pinned source and tool inventory
above describe the current runtime. Published Registry versions cannot be edited.
Version 1.8.3 was published from an older manifest in the private core repository,
so its record names that repository. Revision 1.8.4 names this public mirror again.

The current runtime separates fresh model results from reviewed filing facts:
expired filing scores are excluded from the live board, current disclosures retain
their official source and publication clocks, and inactive institutions remain
identifiable in historical evidence. Its US evidence includes the June 2026 panel
and reviewed 2026 failure notices through 25 September.

## Query source histories

The separate [source-data MCP and Python client](source-data.md) expose funding histories, bank filings and Bitcoin/Liquid settlement observations with source receipts, native units and capture clocks. Use the [live coverage table](https://liquilens.in/agents/#source-data) or import its [OpenAPI contract](https://api.seiche.info/api/v2/research-data/openapi.json).

## Run a research task

The [research recipes](https://liquilens.in/developers/#research-recipes) run with
Python 3.11+ and its standard library. No API key, LLM or Python package install is needed.
[Download and inspect `financial_research.py`](https://liquilens.in/developers/recipes/financial_research.py),
then run:

```sh
python3 financial_research.py bank-review
python3 financial_research.py bank-review --slug cosmos-ucb
python3 financial_research.py funding-brief
```

The first command discovers covered bank slugs. The second checks coverage before
retrieving that exact bank's sourced asset-quality history; an absent slug stays
`not_covered`. The funding brief calls Seiche's money-market desk. Returned evidence
retains its native source dates, eligibility, unavailable states and limitations;
a successful request does not imply fresh or complete evidence. Each run is bounded
and performs no scheduling or trading. Operators should add `--verification` so their
checks are labelled synthetic and excluded from adoption totals.

For a visual workflow, [download the n8n bank-review workflow](https://liquilens.in/developers/recipes/n8n-bank-review.json)
and follow the [import guide](https://liquilens.in/developers/recipes/n8n-bank-review.md).
It uses a manual trigger and no LLM. The guide records its execution-verification status;
a downloadable workflow does not imply acceptance into n8n's template library.

## Protocol compatibility

- `2026-07-28`: stateless requests use `server/discover`, per-request `_meta`,
  `MCP-Protocol-Version`, and mirrored `Mcp-Method` / `Mcp-Name` routing headers.
- `2025-11-25`, `2025-06-18`, and `2025-03-26`: retained legacy initialization,
  tools, prompts, notifications, batching, and ping behavior.
- Tools, prompts, and discovery responses are deterministic. Modern list responses
  carry public cache metadata.
- `resources/list` and `resources/templates/list` are supported and currently return
  empty catalogs. `resources/read` returns an explicit not-found error instead of
  inventing a resource.

## Tools

| Tool | What it serves |
|---|---|
| `bank_asset_quality_review` | Exact-slug bank review with sourced GNPA/NNPA history, percentage-point changes, distinct PCR definitions and capital/supervisory scope; no new score or credit approval |
| `bank_credit_land_stress` | Loan quality, the NPA bridge, state NPA and housing loans against a peer block, with geographic context, for exact ids; a district is not measured lending exposure; no score |
| `bank_npa_reconciliation` | Arithmetic check of a complete caller-supplied NPA movement table; keeps cash recoveries, write-offs, sales and upgrades distinct without authenticating the input |
| `banking_specialisation_coverage` | Discover covered Indian commercial, small finance and urban cooperative banks, with observed, stale, historical and absent evidence distinguished; not a census or rating |
| `corporate_transmission_board` | Is funding stress reaching nonfinancial firms? The commercial-paper market, bank credit lines, real-economy confirmation (claims, capex, inventories, openings, business bankruptcies) and a balance-sheet context channel, with a TRANSMITTING/CONTAINED verdict |
| `crypto_exposure_board` | Cited bank/crypto exposure register joined to Undertow run-risk context; display-only, never an institution score |
| `crypto_regime_board` | Compact BTC/ETH change-point state and its display-only cross-read against disclosed bank exposure |
| `economy_bond_markets` | Bond statistics and cross-product economic readings by ISO market, each with its own source dates and state; stale or restricted readings stay gaps |
| `evidence_europe` | `NAMED_CASE_FILES_CONSTRUCTION_PIT`: seven audited case files, deliberately no cohort claim; both eligibility flags false |
| `evidence_india` | `PERIOD_END_PROXY_CONSTRUCTION_PIT`: 48 institutions across two decades, misses and false alarms included; both eligibility flags false |
| `evidence_institution` | One Indian institution's construction-PIT crisis replay with sourced quarterly rows |
| `evidence_markets` | Historical-evidence status for all three markets, with `validated_backtest_eligible` and `real_money_eligible` served explicitly |
| `evidence_us` | US historical-evidence status (`CURRENT_AMENDED_CONSTRUCTION_PIT`), read live from `/api/evidence/markets`; both eligibility flags false |
| `failure_radar_board` | The live board: every Indian lender with a fresh vetted dossier, including failure PD term structure (12/24/36m), RBI action-zone status, funding fragility, market distance to default, and a watchlist tier, which is held back while the tiers are re-validated (`tier_publication` in the reply says so) |
| `failure_radar_institution` | One institution in depth: PD trajectory with drivers, PCA/SAF headroom history, forensic screen, market reading |
| `forward_odds` | Counted forward stress odds for each public-signal layer, withheld until the layer has enough observed history |
| `household_credit_board` | Is stress transmitting through household balance sheets? Fed delinquency and charge-off legs against each leg's own trailing decade, two-sided revolving-credit velocity, debt service as unscored context |
| `institution_evidence_monitor` | Bank and NBFC evidence, gaps and review alerts for one record, a watchlist or every tracked record, as of end of day; no scoring or delivery authority |
| `institution_research_coverage` | Discover institution dossiers, registry entries and reviewed filing facts with separate observed, stale, historical, subset and registry-only states; coverage is not a rating or permission to trade |
| `institution_review_packet` | One lender's deterministic evidence packet for human review, with coverage and freshness stated explicitly |
| `latest_article` | Today's exact evidence-led LiquiLens article, or a labelled historical replay when the evidence did not move |
| `lending_geography` | Co-operative bank operating areas and the dated district environment, by exact id; facts, never a score |
| `ontology_context` | Resolves a named bank, NBFC, series, market or place, or a CIN, LEI, ISIN, CUSIP or series code, to one canonical id with its links, events and the reads that serve it; routing, not evidence |
| `rbi_supervisory_tape` | RBI's newest enforcement actions, each with the date and title of RBI's press release |
| `research_network` | Bounded source discovery for connected Palimpsest, Seiche and Undertow research with availability and evidence boundaries intact |
| `stablecoin_rails_board` | Issuer peg, redemption-run, chain-concentration and rail tripwire state; missing data never becomes `CALM` |
| `universe_search` | Is a company on RBI's lists of registered NBFCs and asset reconstruction companies? By name or CIN, with the day of the list and, where a later RBI release ended the registration, the date of the order and the number of the release. A registration is not an approval |
| `verify_published_record` | Independent cryptographic verification of the as-published record |

## Prompts

| Prompt | Guided playbook |
|---|---|
| `bank_asset_quality_brief` | Discover an exact bank slug, review cited NPA history and capital scope, then reconcile only a complete disclosed movement table; preserve stale/missing evidence and supervisory gaps |
| `bank_credit_land_stress_brief` | Credit and land stress evidence for an exact institution: loan quality, the NPA bridge and dated district context; no score |
| `crypto_liquidity_briefing` | BTC/ETH regime, stablecoin rails, and disclosed bank links in one display-only evidence pack |
| `entity_briefing` | Entity briefing across products, starting from one canonical id and the reads it routes to |
| `failure_radar_briefing` | Board-level institution risk with transmission context from the public US signal layers |
| `institution_health_check` | One lender health check with the historical-evidence boundary and uncertainty attached |
| `stress_evidence_pack` | Region-specific evidence for India, the United States, Europe, or the cross-market summary |

## Paid keys

The research tools above are free and need no key. A paid LiquiLens key works on the
same MCP server and on the REST API. It adds past-date reads and history wherever every
cited source can be sold, the scoring detail behind each lender, and the source link of
every figure in bulk.

Analyst is for one person; Team is for up to five people in one company. Buyers in India
pay in rupees. Buyers elsewhere pay by card in US dollars.
[Buy a key](https://account.liquilens.in/buy/) · [All plans and prices](https://liquilens.in/pricing/)

## Data files

Six of the tables behind this research are also for sale as ready files, in Excel and CSV. Each one costs US$99 once
(Rs 4,900 plus GST in India), and all six cost US$299 (Rs 14,900 plus GST). There's no subscription.

| File | What's in it |
|---|---|
| [US bank failures](https://liquilens.in/datasets/us-bank-failures/) | Every failure since 1934, and the yearly figures the failed banks filed since 1984 |
| [US Treasury auctions](https://liquilens.in/datasets/us-treasury-auctions/) | Every auction since 1979, with what each kind of buyer took since 2000 |
| [US ETFs and their trading firms](https://liquilens.in/datasets/us-etf-dependence/) | How many firms create and redeem each ETF's shares, and how much the largest one does |
| [Indian bank accounts](https://liquilens.in/datasets/india-bank-accounts/) | Yearly accounts of India's banks since 2014, with the figures that were corrected later |
| [Cards in India](https://liquilens.in/datasets/india-card-payments/) | Cards and card payments by bank and month, since March 2022 |
| [Loans in India's districts](https://liquilens.in/datasets/india-district-loans/) | Bank loans and deposits in every district, every quarter since March 2004 |

Twelve rows of each file, every column and all sources are on its page, free and without an account. A file is for one
person, who may publish findings and charts from it with a credit. Use in a product needs a [written licence](https://liquilens.in/datasets/).

## The governance line

The generative layer explains; **deterministic screening policy scores.** Historical
diagnostics retain their served evidence status and eligibility flags and do not become
validated-backtest or real-money evidence merely because a deterministic engine produced
them. Screens, not ratings; not investment advice. Institutions without a vetted dossier
are absent by design: the tools say so rather than inventing a score.

The three historical status tokens are part of the API contract, not marketing copy:
`PERIOD_END_PROXY_CONSTRUCTION_PIT` for India,
`CURRENT_AMENDED_CONSTRUCTION_PIT` for the United States, and
`NAMED_CASE_FILES_CONSTRUCTION_PIT` for Europe. In the current release, every market
serves `validated_backtest_eligible: false` and `real_money_eligible: false`.

## Siblings from the same lab

- [Seiche](https://api.seiche.info/mcp): free, open research on dollar funding and money markets
- [groundcheck](https://groundcheck.seiche.info): claim grounding and citation verification
- Palimpsest (`https://api.seiche.info/palimpsest/mcp`): live internet-censorship signals
- [LiquiLens Undertow](https://liquilens-undertow.com/developers/): market liquidity and exit-cost research, with a Telegram front door at [t.me/undertow_LiquiLens_bot](https://t.me/undertow_LiquiLens_bot)

Product: [liquilens.in](https://liquilens.in) · Ask a first question: [liquilens.in/start](https://liquilens.in/start/)

Pages to hand to a person, free: [is this lender registered with RBI, or cancelled?](https://liquilens.in/lender-check/) · [which lenders reported this loan app?](https://liquilens.in/loan-apps/) · [what anybody could read before a lender failed](https://liquilens.in/replay/)

## Directory listing

[![AllMCPs listing](https://allmcps.com/api/badge/liquilens-the-failure-radar)](https://allmcps.com/mcp/liquilens-the-failure-radar?verify=2089e298-cdac-4926-8727-66e710e1c1fe)

This account-linked marker supports ownership review of the existing directory
record. Directory badges and cached tool counts are separate from the live MCP
contract and its evidence limits.

## Quant research agent integrations

[Native framework tools and cited quant pipeline captures](https://liquilens.in/agents/quant/) connect Seiche funding, LiquiLens bank diagnostics and Undertow market liquidity through compact read-only tables. LangChain/LangGraph, CrewAI, OpenAI Agents and Pydantic AI share one evidence contract and repeat-call revision tokens. Current published history is not an as-published vintage archive. No execution authority or institutional-adoption claim is implied.

## License

The manifests, documentation, scripts and tests in this repository are released
under the [MIT License](LICENSE); the client skill keeps its MIT No Attribution
license. The hosted service and its data are governed by separate terms: see
[NOTICE.md](NOTICE.md).
