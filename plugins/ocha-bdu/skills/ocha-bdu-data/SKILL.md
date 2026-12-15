---
name: ocha-bdu-data
description: OCHA humanitarian funding data from its official public sources — the CERF data hub (cerf.data.unocha.org), the CBPF data hub (cbpf.data.unocha.org), the Pooled Funds Data Hub (pfdata.unocha.org) and the FTS dashboard. Use to check a figure someone supplied (“Kenya, humanitarian fund, $2,287,000”: which fund, which allocation, which date, does it match?), to find and contrast figures across the three fund hubs, and to pull tables as CSV for charts and infographics — allocations by country, fund, allocation round, sector or cluster, agency and partner; contributions by donor; GHO funding, coverage, requirements and donor rankings from FTS. Trigger on CERF, CBPF, pooled fund(s), country-based pooled fund, humanitarian fund, regional fund, ESAHF, RhPF, allocation, “check this figure”, “verify these numbers”, “where does this number come from”, funding infographic, FTS, “pull the FTS data”, funding figures, top donors, donor ranking, coverage, prioritized requirements. For published FTS figures use the dashboard; verify any FTS API (api.hpc.tools) figure against it the same day.
---

# OCHA funding data

Four public sources, no keys, standard-library Python. Two scripts in this skill’s `scripts/`
folder:

| Script | Reads |
|---|---|
| `ocha_data.py` | the three **pooled-fund** hubs: CERF, CBPF, and the combined Pooled Funds hub |
| `fts.py` | the **FTS** dashboard (GHO funding, requirements, coverage, donors) |

Run them from the project folder, so the CSVs land beside the work (`./ocha_data/`, `./fts_data/`;
`--out` to change). Downloads are cached in the output folder for six hours; `--refresh` ignores
the cache. In the shared plugin, the scripts sit in this skill’s `scripts/` folder; on Javi’s Mac
that is `~/.claude/skills/ocha-bdu-data/scripts/`.

## The two pooled-fund sites — why two similar names

They are closely related, and share their data:

- **CBPF data hub** (cbpf.data.unocha.org) — the older site, **CBPFs only**. OCHA’s donor
  visibility team goes here first for **donor data on the CBPFs** (who gave what to which fund).
  It runs on the CBPF API, which also holds the project-level detail this skill reads.
- **Pooled Funds Data Hub** (pfdata.unocha.org) — the newer **umbrella portal for CBPFs and CERF
  together**, linked from the CBPF hub. Use it to see both funds side by side, and for the
  operational level: by country, month, sector, partner type and location.
- **CERF data hub** (cerf.data.unocha.org) is CERF’s own site, built on the same files and lookups.

Both CBPF and pfdata show the same “last updated” stamp, from the same back end, so their figures
agree. They differ in grain: the pfdata download files are summaries, filed by country, so they
can’t say which fund window (Kenya vs Kenya (ESAHF)) or which emergency a figure belongs to. For
that, use the CBPF hub (projects and allocation rounds) or the CERF hub (projects).

Donor contributions to the CBPFs agree between the two sites (checked 2025 and 2026, Nov 2026: totals
within a few hundred dollars, from rounding). Only labels differ: “United States” on the CBPF hub is
“United States of America” on pfdata, the two sites swap the labels “PRIVATE SECTOR” and “Private
Contributions”, and a donor missing from pfdata’s donor list shows as “donor id N”. For donor
figures on the CBPFs, quote the CBPF hub’s names.

## Which source for what

| Need | Source | Command |
|---|---|---|
| Is this pooled-fund figure right? | all three hubs at once | `ocha_data.py check` |
| CERF by country, agency, sector, emergency, allocation | CERF data hub (project level) | `ocha_data.py cerf` |
| A CBPF by allocation round, partner, partner type, cluster | CBPF data hub (project level) | `ocha_data.py cbpf` |
| CERF and CBPF side by side, per country or month | Pooled Funds hub (summary files) | `ocha_data.py allocations` |
| Who gave to CERF or a CBPF | Pooled Funds hub | `ocha_data.py contributions` |
| GHO funding, coverage, requirements, top donors | FTS dashboard | `fts.py` |
| Funding for one emergency (e.g. Ebola 2026) | FTS PreCheck dashboard, the emergency’s one-pager (browser) | see “Emergency pages on the dashboard” |
| Cross-check of one emergency, or an emergency without a dashboard page | FTS API, by keyword (e.g. EBOLA2026) | `fts.py keyword` |

## Check a figure

```bash
python3 …/ocha_data.py check --country Kenya --amount 2,287,000 --year 2026
python3 …/ocha_data.py check --country DRC --amount 59,050,000 --year 2026 --fund cerf --keyword ebola
```

It looks at every level a figure could come from — project, allocation (CERF application or CBPF
allocation round), all of a country’s projects matching the keyword, the year total, and the
Pooled Funds hub’s country-month rows — and answers **MATCH: yes**, with the fund, level, date and
reference of each hit, or **MATCH: no** with the closest figures. A figure written as 2,287,000 is
treated as rounded to the thousand (±500); a round 6,000,000 allows ±500,000, and the answer says
“rounded” with the exact source amount. Override with `--tolerance`.

`--keyword` is a regular expression on CERF’s emergency type and on project and allocation titles
(`'ebola|evd|mve'` catches the French CBPF titles too). Always pass it when the figure is about one
emergency: without it, an allocation of the same size for a different crisis can match.

Report a check like this: *“Kenya Humanitarian Fund $2,287,000 = Kenya (ESAHF), the CBPF window of
the East and Southern Africa Humanitarian Fund, allocation ‘Ebola EVD Preparedness’, $2,287,327.51,
approved October 2026 (CBPF data hub, data as of 11 Nov 2026). Match: yes, rounded.”*

**Never change the figures in someone’s sheet.** A mismatch is a finding: say what the source
says, and let Javi decide.

## Pull tables

```bash
python3 …/ocha_data.py cerf --year 2026 --emergency Ebola --by agency     # or country, sector, application, window, project
python3 …/ocha_data.py cbpf --year 2026 --country Uganda --by allocation  # or partner, partner_type, cluster, fund, project
python3 …/ocha_data.py cbpf --year 2026 --country DRC --keyword 'ebola|evd|mve' --by partner
python3 …/ocha_data.py allocations --year 2026 --by country               # CERF + CBPF per country (or month, fund_type)
python3 …/ocha_data.py contributions --year 2026 --fund cerf --by donor   # paid and pledged
python3 …/ocha_data.py funds Kenya                                        # which funds exist for a country
python3 …/ocha_data.py status                                             # the hubs’ data date
```

Every CSV row names its fund. `cbpf` without `--country` or `--fund-id` reads every fund for the
year and takes minutes; give a country.

## What the figures mean — get these right

- **Which fund.** A country can have several. Kenya’s own CBPF is closed; Kenya’s money now comes
  through **“Kenya (ESAHF)”**, a window of the regional East and Southern Africa Humanitarian Fund.
  The same goes for Uganda (ESAHF) and the RhPF windows (Chad, Haiti, Colombia…). Always say which
  fund a figure came from, by the name the source uses. “Humanitarian Fund” in a sheet usually
  means the CBPF window for that country.
- **The Pooled Funds hub cannot tell you which fund.** Its summary files file a regional window’s
  money under the plain country (Kenya, not Kenya (ESAHF)), and carry no emergency type or title.
  Use it to contrast CERF and CBPF per country and month; use the CERF and CBPF hubs for anything
  about one fund, allocation or emergency.
- **Dates.** CERF: the USG’s approval date per project; an application’s date is its last project.
  CBPF: each project’s approval date; an allocation round runs over weeks, so its CBPF hub date is
  the latest project, and the Pooled Funds hub files it in that month. The HC’s planned date in
  the allocation list can be months earlier.
- **Approved, not disbursed.** All hub amounts are approved budgets. CBPF projects still under
  approval are not in them.
- **CERF sectors are CERF’s own** (Health, WASH, Common Services, Food Assistance…). A sheet that
  says “enabling services” or “Logistics (Health)” used another breakdown; compare totals, not labels.
- **CERF agency names** are short names (WHO, UNICEF, UNDSS). CBPF partners are full names.

## FTS — the global funding dashboard

```bash
python3 …/fts.py headline              # requirements, funding, coverage, pledges, data date -> headline.json
python3 …/fts.py donors --top 15       # donor table -> donors.csv, ranking -> ranking.csv
python3 …/fts.py page                  # every visual on the one-pager, one CSV each
python3 …/fts.py visual PAGE ID        # one visual
python3 …/fts.py find TEXT             # search every page (hidden ones too) for visuals by title
python3 …/fts.py pages | visuals [PAGE]
python3 …/fts.py tables                # the named tables below
python3 …/fts.py table plans           # one table -> fts_plans.csv; `table all` for every one
```

| Table | What it holds |
|---|---|
| `plans` | every GHO plan: funding, requirements, coverage, plan type |
| `plan-groups` | GHO totals by plan group (HRPs, flash appeals, RRPs, other) |
| `years` | inside, outside and total humanitarian funding, requirements, coverage, 2024–2026 |
| `gho-sectors`, `gho-countries` | GHO funding, requirements and coverage by global sector / country |
| `gho-donors`, `gho-recipients` | GHO funding by donor / recipient organization |
| `sectors`, `countries` | all humanitarian funding (inside and outside GHO) by sector / country |
| `donors`, `recipients` | all humanitarian funding by donor / recipient organization |
| `donor-types`, `recipient-types` | by type: governments, pooled funds… / UN, NGOs… |
| `earmarking` | earmarked vs unearmarked share |
| `prio-sectors`, `prio-plans` | PRIORITIZED GHO by global sector / plan (with % of each plan prioritized) |
| `prio-donors`, `prio-recipients` | PRIORITIZED GHO funding by donor (with pledges) / recipient organization |

**What “the whole dashboard” covers.** Every page of the report can be read, hidden ones included
(the emergency one-pagers for Ebola, Venezuela, Nepal…; list them with `fts.py pages`). Every table
in the list above shows the dashboard’s **default view: 2026, global, pledges and outgoing flows
excluded**. Other years or one country need the dashboard’s filters, which these commands don’t
set. The tables use different measures, so their totals differ (GHO funding is $15.7bn in
`plan-groups` and $14.1bn in `gho-donors`, Nov 2026): quote a total from the same table as its
rows, and state the data date.

The **OCHA FTS Visualization Tool (PreCheck)** is a public Power BI report and the source of truth
for OCHA’s published funding figures:
get its link with `fts.py link` (never paste the link itself here: its coded part looks like a
key to secret scanners, which flagged this public repo on 19 Nov 2026).
`fts.py` rebuilds each visual’s query from the report definition (its fields plus the report’s,
page’s and visual’s filters and the page’s slicer settings), so each figure matches the dashboard.
Tables come out flat: one row per item, no subtotal rows (add them up yourself).
**Always state the data date** with any figure; `headline` returns it.

### Three views: everything, GHO, prioritized — pick the one the question needs

The dashboard answers “how funded is X?” three ways, and the numbers differ a lot. Before quoting a
figure, decide which view the person needs, and always name the view next to the figure.

| View | Dashboard page (button) | Counts | Use it for |
|---|---|---|---|
| **Everything** | “Snapshot of Total Humanitarian Funding” (Global Overview, page `49cdf51d0dd63383b99b`) | all humanitarian funding: inside the GHO plus outside it | how much money went to X in total |
| **GHO** | “Snapshot of GHO Plans” (GHO Overview / GHO Details, page `9fc1ea690b6b64c05d51`) | only funding against the GHO plans, with their full requirements | how well funded the appeal is; coverage and unmet |
| **Prioritized** | “Financial Tracker of the 2026 Prioritized GHO – 87 Million Lives Campaign” (page `590cff7c154827063455`) | only the hyper-prioritized part of the GHO | anything tied to the 87 Million Lives campaign |

Named tables per view: **everything** → `sectors`, `countries`, `donors`, `recipients`; **GHO** →
`gho-sectors`, `gho-countries`, `gho-donors`, `gho-recipients`, `plans`; **prioritized** →
`prio-sectors`, `prio-plans`, `prio-donors`, `prio-recipients`. There is no prioritized table by
country: the prioritized page’s location tables show the full GHO.

- **Inside the GHO** are all its plan types: HNRPs/HRPs, **flash appeals**, regional refugee plans
  and other plans. A flash appeal launched during the year joins the GHO; it is not “outside”.
- **Outside the GHO** is funding FTS records that counts against no GHO plan: the Red Cross and
  Red Crescent Movement’s own appeals, crises with no GHO plan, aid given straight to governments,
  NGO work outside the plans, activities in a plan country beyond the plan’s scope, and global or
  regional funding tied to no plan ($7.5bn of $23.3bn in 2026, Nov 2026). It has no requirement,
  so **coverage and “unmet” exist only for the GHO and prioritized views**.
- **The gap between views can be large.** GBV, data as of 24 Nov 2026: GHO 30.9% covered
  ($174.2M of $564.5M, 69% unmet); prioritized 63.4% covered ($157.4M of $248.1M, 37% unmet);
  plus $43.4M given to GBV outside the GHO. A colleague’s “70% unmet” was the GHO view.
- **Prioritized sectors don’t cover the whole requirement.** The asterisked requirement column
  adds up to $20.35bn across named sectors; the other $4.58bn is “Not specified” (plans that don’t
  split their prioritized needs by sector), which together make the $24.93bn total (Nov 2026).
  `prio-sectors` has these “Various” rows at the end. Mention it when quoting a prioritized sector.
- **Several pages look alike.** The report has duplicates and drafts (e.g. “OnePager
  (Plans-Prioritized) V2”, whose sector table shows the full GHO despite its name). Quote only the
  three pages above, and check a table’s column headers say “(Prioritized)” before calling it so.
- **Links to a view:** the buttons switch pages without changing the address, so a copied URL
  always opens the first page. Give `fts.py link <page id>` instead.

**Anything on the dashboard is reachable.** If no named table fits, `fts.py find TEXT` searches
every visual on every page, hidden ones included, by title; then `fts.py visual PAGE ID` reads it.
Never report a dashboard figure as unavailable before running `find`.

### Emergency pages on the dashboard: look there first

**The PreCheck dashboard is the more reliable source, also for single emergencies** (Javier,
17 Nov 2026). It has one-pagers for some emergencies (Ebola, Venezuela, Nepal, Iran, Cuba…; list them
with `fts.py pages`). They are **hidden pages**, but `fts.py` reads them like any other (since 18 Nov 2026):

```bash
python3 …/fts.py visuals aff35d160c8cbceb151d          # Ebola 2026: what the page holds
python3 …/fts.py page aff35d160c8cbceb151d             # every table on it, as CSVs
```

Use the page’s **snapshot date** (the “FTS API checksum date” card) as the data date. To show
someone the page itself: `fts.py link <page id>` prints its link.
This is the figure OCHA Comms quote. Checked 17 Nov 2026: the dashboard showed OCHA at $10.2M among
the Ebola recipients, where the API keyword count below gave $8.2M; everything else matched.

### Emergency funding by FTS keyword (API cross-check, not the published figure)

**The FTS API may not match the latest published figures.** Use this only to cross-check, or when
an emergency has no dashboard page. FTS tags an emergency’s flows with a **keyword** (the 2026 Ebola
response: `EBOLA2026`). For these:

```bash
python3 …/fts.py keyword EBOLA2026 --year 2026 --by recipient   # or donor, country, sector, plan, flow
```

It reads every flow of the year from the FTS API (~25,000 flows, a few minutes the first time,
then cached for six hours), keeps those carrying the keyword, and counts them the way OCHA Comms
does: **paid + commitment, incoming + internal flows, no de-duplication**. Checked 17 Nov 2026:
$486.3M for EBOLA2026, against the $487M OCHA Comms quoted, with WHO and iMC Worldwide matching
their sheet to the dollar. Pledges are excluded.

Because this is the API, not the PreCheck dashboard, **always say a keyword figure came from the
FTS API, with the date it was read**. The rule below still holds for everything else. Counting
internal flows means money passing through a pooled fund can appear twice (into the fund, then
out of it); that is how the published figure is built, so don’t remove it, but don’t add a
keyword total to dashboard figures either.

**The FTS API: matches now, but always verify.** The public API (`api.hpc.tools`) used to
disagree with the dashboard: in September 2026 it said $23.42bn / $12.27bn / 52.4% where the
dashboard said $24.94bn / $13.36bn / 53.5%, and put Sweden ~$190M light. After the FTS team rebuilt
the dashboard, a check on 25 Nov 2026 found them in line: total funding $23.35bn vs $23.34bn,
outside GHO $7.48bn both, GHO requirements $35.06bn both (37 plans), Sweden $907.0M both. Two
things still differ:
- **Donor grouping.** The dashboard groups a government’s agencies under one “(grouped)” name; the
  API lists them apart (Sweden = Government of Sweden + Sida; US = Government + State Department).
  Group them before comparing. Small remainders stay (US, EC, Switzerland: $12–24M, under 1%).
- **No prioritized figures** in the API: the 87 Million Lives view exists only on the dashboard.

**Always verify before relying on the API.** Compare the totals with `fts.py` the same day, since
the two have drifted apart before. If a figure must match what OCHA publishes, quote `fts.py`.

FTS figures and pooled-fund hub figures are different things: FTS tracks all humanitarian funding
by plan and donor; the hubs track what CERF and the CBPFs allocated. Don’t add one to the other.

- **Prioritized vs total.** The 87 Million Lives campaign uses the **prioritized** figures (the
  hyper-prioritized GHO). “Total GHO” is the full appeal. Never mix them in one frame.
- **$23 billion vs $24.94 billion.** $23bn is the GHO 2026 prioritized requirement **at launch**
  (Dec 2025), the figure the USG uses publicly. The dashboard shows it **as revised since**. Both
  are official; coverage and shortfall depend on which is the denominator, so never pair $23bn with
  the dashboard’s coverage %. Ask which is wanted.
- **Funding excludes pledges and announcements.** Neither is money received; the dashboard ranks
  on funding only. Show them, if at all, as a separate label.
- **Donor categories.** A donor *ranking* means the Donor category (governments and institutions)
  only, not Private Sector, Multilateral Banks or Other.
- **Names.** For anything public use UN short names; the European Commission keeps its own name.
- **“People prioritized”** is the GHO’s own term for the 87 million. Avoid “assistance”.

## When it breaks

- **Pooled-fund hubs:** `reference/sources.md` lists every endpoint, field and trap, and how to
  find a moved endpoint (open the hub, watch the network tab). A `404` or `not JSON` names the URL.
- **FTS:** `reference/fts_report_map.md` (which visual holds what) and `reference/fts_decoding.md`
  (the Power BI format). Cluster host moved → 404; visual ids changed → “visual not found”, list
  them with `fts.py visuals`; a figure empty → check the data date first, and if the dashboard
  stopped refreshing, that is the finding.

## Where else the FTS client lives

This skill’s `scripts/ocha_fts_pbi.py` is the one copy of the dashboard reader.

- `UN-OCHA/fts_funding_data_BDU` (GitHub; `gho-prioritized-tracker-BDU` until 25 Nov 2026) — the daily
  GitHub Action that publishes the FTS figures as data files (prioritized CSVs for Datawrapper, and
  the tables behind the FTS funding agent in Copilot). It has no copy of its own since 15 Dec 2026:
  each run fetches `ocha_fts_pbi.py` from this skill in the published plugin repository. A fix
  published here reaches it the next morning. Don’t move or rename the file, or change its public
  functions, without updating that repository in the same change.
- `~/OCHA DMU Dropbox/<your-name>/Projects/2026/UNGA81/UNGA81_87M_Event/tooling/data_pipeline/`
  — the 87 Million Lives figures workbook. No copy of its own since 15 Dec 2026: it imports this
  skill’s `ocha_fts_pbi.py` from `~/.claude/skills/ocha-bdu-data/scripts/` (or `OCHA_FTS_PBI_DIR`). OCHA BDU internal content: only the BDU can open it. For more information, contact ochavisual@un.org.

<!-- bdu-suggest-change:start -->
**Suggesting a change to this skill.** If the person corrects you or states a rule that would apply to other jobs too, or you find this skill is wrong or missing something, say so once, at the end of your reply. Don’t do this for changes that only concern the current job, and don’t edit the skill yourself, because the next update would overwrite it. Leave out anything confidential from the job. Say:

> This could be worth adding to the OCHA BDU skills. If you agree, copy this message and send it to Javi:
> **Skill:** ocha-bdu-data
> **Proposed rule:** [the rule, in one or two sentences]
> **Why:** [what happened, with one example]
<!-- bdu-suggest-change:end -->
