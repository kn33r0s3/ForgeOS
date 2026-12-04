# Capability queue

## Candidate — programme-aware forest-carbon benefit access and evidence reconciliation

**State:** RESEARCH ONLY. No build, source ingestion, provider transmission, public service, contact or application is authorized.

**Need evidenced:** distinct national FRL/GCF, FCPF Terai Arc and LEAF jurisdictional mechanisms; within FCPF, separate calls for community/partnership/leasehold groups, targeted poor/marginalized groups and private forest/nursery owners; separate LEAF private-land carbon-rights route. Geographies, periods, standards, eligibility, evidence and benefit paths differ.

**Reusable capability:** reconcile a forest group, household or private parcel against the correct programme, territory, rule version, application window, evidence, approvals, safeguards, benefit form and actual disbursement. Preserve page publication, document issue, newspaper publication, programme period, source-declared effective cutoff and retrieval time separately. Flag unresolved/superseded rules.

**Existing substrate only:** ENTITY / RELATION / EVENT / EVIDENCE / CAPABILITY / ACTION; existing Signal/Evidence provenance (published_at, retrieved_at, provenance) and WorldSourceDocument source identity/access-basis seam. No new primitive, ledger, model, table or collector.

**Open evidence gates:** official BSP Operational Plan approved 2083/04/08; current LEAF BSP and official evidence for <0.5 ha aggregation/direct cash; controlling publication date/current status for the FCPF community-group 90-day call and whether the expired private-forest 21-day call was reissued; signed FCPF ERPA/amendments for 2018–2024 reporting versus 2018–2025 programme period; beneficiary-level disbursement records.

**Rights gate:** all sources remain manual-citation-only / NOT CLEARED. Current source-registry entries have expired. No automated collection until exact per-source robots/terms/purpose/fields/retention/redirect review passes.

**Next lawful step:** obtain current official BSP OP and LEAF BSP/amendments, verify versions/effective dates, then re-review source rights. No external contact or application.



## Evidence increment — online compression policy selection (TEST, 2026-12-02)

**State:** narrow experimental capability; no production action or integration authorized.

**Existing seam:** `experiments/machine_learning_proof/compression_policy_proof.py` and `online_compression_learning.py` on ForgeOS commit `7c8899f9732efaeb2197102b09979f608db5a95f`. No new primitive, model, table, service or collector.

**Observed repository evidence:** the high-entropy zlib proof selects level 3 under a 3% output-size constraint; its five held-out cases improve 5/5 (median 1.099x), and the separate persisted-policy replay reports 5/5 (median 1.086x). The three-class experiment is materially weaker: 2/3 held-out classes improve; repetitive input regresses to 0.966x, mixed is 1.013x, incompressible is 1.087x (median 1.013x).

**Independent reproduction:** same high-entropy benchmark logic, seeds, 8 MB inputs, four levels and seven-repeat medians on Python 3.13.5 / Linux x86_64 / zlib 1.3.1 selected level 3 and improved 5/5 held-out cases, median 1.063x; output size was about 0.000125% smaller. This did not execute the repository file-writing or persisted-policy loading path.

**What this supports:** online measurement can select a better deterministic operating policy for one defined workload class and preserve a choice for later use. This is TEST evidence, not neural-weight learning, general intelligence, continuous observation, universal optimization, production integration or improved FFmpeg/WebRTC performance.

**Next rung:** measure policy-selection overhead and repeat on additional held-out, real workload classes across environments; reject any policy that worsens a class or violates size/latency/resource bounds. Keep it in shadow/test mode until matched evidence supports a real integration.


## Evidence increment — GB grid-connection delivery and data reconciliation (D96, OBSERVED/REPORTED, 2026-12-02)

**State:** RESEARCH ONLY. No build, source ingestion, provider transmission, external contact, publishing or customer-specific advice is authorized.

**New source evidence:** Ofgem's 19 Nov 2026 inquiry says most projects in the reformed queue are delayed relative to pre-reform dates and requests better connection-date, reason, Construction Planning Assumption and milestone data. NESO's 30 Nov update estimates ~121 DNO Gate 2 Phase 1 offers across 26 England/Wales GSPs need extra time beyond November; 24 GSPs are expected by 29 Jan 2027 and two may require further extension. The 24 Nov NESO webinar deck describes a one-off 12-month April 2027 securities-trigger deferral for the 1 Apr 2030–31 Mar 2031 cohort, request by 5pm 4 Dec 2026; full liability remains and a later gated modification application is expected. The 121-offer population is not shown to be the same as the 2030/31 cohort.

**Source boundaries:** Ofgem qualitatively corroborates delay pressure but not the 121 count. “Delayed versus pre-reform” and “progressing in line with the current programme” use different baselines. No root cause, individual project impact, licence breach, actual generation delay or operational coordination failure is established. The TEC Register is a transmission-contract dataset and must not be used as the DNO-offer count; its aggregate stage/technology fields can duplicate entries and its Gate field is blank until countersignature. Webinar query/complaint figures lack a comparable denominator/status definition.

**Affected entities and consequence:** project developers, DNOs/iDNOs, NESO, transmission owners, investors and local authorities; connection-date uncertainty can affect project financing and construction sequencing, but project-specific loss and delivered-energy effects remain UNKNOWN.

**Reusable capability candidate:** project-specific reconciliation of ENTITY, RELATION, EVENT, EVIDENCE, CAPABILITY and ACTION across project identity, GSP, DNO/TO, Gate status, original/revised offer dates, network assessments/works, milestones, securities and source versions/times. Reuse Signal/Evidence provenance and WorldSourceDocument. No new model, table, primitive, ledger or collector.

**Rights:** Ofgem robots/terms remain inaccessible via the available browser; NESO general website terms restrict commercial copying and its robots routes were inaccessible. The NESO Open Data Licence applies only to datasets explicitly marked; it does not automatically cover the timeline page or webinar PDF. The TEC dataset is individually marked but API/redirect/robots/rate-limit/field review remains NOT CLEARED. Manual citation only.

**Next rung:** monitor the Ofgem December RIIO-3 incentive-baseline consultation and February 2027 Infrastructure Progress Report; compare project-level offer and works data only after exact source rights and field scope are cleared. No customer contact or 4 Dec request was made.

## Observed production persistence gap — Vercel web/API deployment (2026-12-02)

**State:** production DB-backed paths are NOT READY; no configuration change or paid resource is authorized.

**Observed:** exact production SHA d019f76 deploys READY, but live /api/health returns HTTP 200 with status=degraded, ready=false, db=not_configured. The build skipped PostgreSQL migrations because DATABASE_URL was unset. Vercel FastAPI uses /tmp/forge.db, explicitly documented in backend/app/database.py as per-instance ephemeral. The web database chooses unavailable without durable PostgreSQL; deployed auth requires a durable PostgreSQL URL; personal-context functions call getSql; scheduled intelligence returns 503 on Vercel+SQLite. Runtime logs show a 132-claim startup sync per observed API instance, not durable knowledge persistence.

**Existing seam:** backend/app/database.py, backend/app/main.py health/readiness, backend/app/api/scheduled.py, src/lib/db.ts, src/lib/auth/server.ts, src/lib/system/personal-context.ts and scripts/migrate.mjs. No new model, table or primitive is required.

**Next rung:** verify an already-provisioned owner-approved PostgreSQL endpoint; otherwise obtain explicit owner approval before provisioning/spend. After authorization, configure both web/API database paths, migrate, then verify health readiness, auth, personal-context writes across distinct serverless instances and scheduled intelligence. Do not treat HTTP 200 alone as ready. This blocks dependent production persistence, not unrelated Hami-wide work.



## Candidate — Nepal cross-border electricity trade and open-access settlement reconciliation

**State:** RESEARCH ONLY. No build, source ingestion, provider transmission, dispatch advice, market participation, external contact or publication authorized.

**Need evidenced:** ERC's FY2082/83 annual report (published Bhadra 2083) reports NEA-attributed annual exports ~3.877bn kWh / NPR29.32bn and imports ~1.15bn kWh / NPR10.56bn, with reported net trade surplus NPR18.76bn. The report says the transmission/distribution open-access directive 2082 was issued; supporting grievance, balancing and settlement instruments were in draft/stakeholder-feedback stages at report time. It says grid connection, metering, energy accounting, balancing and settlement are needed for effective open access. Current December 2026 implementation status is UNKNOWN.

**Winter approval reconciliation:** PIB 14 Sep approved up to 600MW through Muzaffarpur–Dhalkebar 400kV and 54MW through Tanakpur–Mahendranagar 132kV for 18h/day through 31 Dec, with January quantum to be reviewed in Dec. NEA-attributed 17 Nov reporting describes an additional 350MW IEX approval across four 132kV corridors for up to 17h/day with 05:00–08:00 and 17:00–21:00 exclusions. NEA's 28 Sep plan was reported as 1,154MW: 600+54+350+150MW RTC. The 150MW RTC basis, signed approval letters, overlap/time alignment, available transfer capacity and simultaneous deliverability are not established. The 350MW permission is one component, not the total import envelope; do not repeat the previous incomplete 350-versus-450/500 comparison as a demonstrated shortfall.

**Consequences and affected entities:** NEA, ERC, CEA/Indian Ministry of Power, IEX, transmission operators, IPPs, private traders, large consumers and electricity users. Market access requires more than permission: corridor/time-specific transfer capability, schedules, meters, energy accounting, balancing, settlement and dispute handling. The regulator's report establishes a staged capability programme, not an actual participant exclusion, failed settlement or coordination failure.

**Reusable capability:** reconcile ENTITY / RELATION / EVENT / EVIDENCE / CAPABILITY / ACTION across approval validity and time windows, corridor, transfer capability, schedules, metered flow, imbalance, settlement and disputes. Reuse existing Signal/Evidence provenance and WorldSourceDocument; no new primitive/model/table/collector.

**Data and source limits:** NEA's Transmission Directorate page last updated 3 Dec still renders daily operational reports only through 2081/09/27 (11 Jan 2025). This is a visible index freshness issue, not proof no newer data exist elsewhere. NEA homepage's energy dashboard showed 0 MWh import, 14,954 MWh export and 49,114 MWh total demand without an observation cutoff; do not treat as dated operational evidence. The September 600+54 and November 350 permissions have different channels, lines and time windows; a simple sum does not prove simultaneous availability. The 150MW RTC leg remains unverified.

**Source rights:** ERC, PIB, Radio Nepal, NEA pages/PDFs remain manual-citation-only / NOT CLEARED for automated collection, source-body retention, Signal/Evidence ingestion or provider transmission. Exact robots, terms, allowed fields, redirects, retention and licence scope were not reviewed. No registration or collection was performed.

**Next lawful step:** inspect signed CEA approvals and December review; obtain current open-access, balancing/settlement instruments and dated NEA operational/metering data; preserve source publication, effective interval, page update and retrieval separately. No operational action or external request.



## Evidence increment — Nepal beneficiary and service-record reconciliation (D93, 2026-12-05)

State: RESEARCH ONLY. No beneficiary data, source registration, ingestion, provider transmission, external contact or public action.

Evidence: NDRRMA official index lists Gorkha–Budhigandaki report #3 (page date 14 Oct; report body states 13 Oct 22:00) and #4 (page date 16 Oct; title says as of 16 Oct 10:00). The PDFs remain unread. UN Nepal/OCHA SitRep 12 (30 Oct, covering both Rasuwa–Bhotekoshi and Budhi Gandaki) records a 14–15 Oct, 52 km joint mission and explicitly reports beneficiary-verification difficulty compounded by information-sharing gaps between municipalities and district authorities. It also records continuing access constraints, resettlement complexity on land acquired for Budhi Gandaki Hydropower, and river-course changes. NRCS Bulletins 02/03 (14/17 Oct) report household-level and infrastructure observations with different cutoffs/methods not reconciled here.

Important source-time issue: UN SitRep 12 cites NDRRMA report #3 as “12 October”; NDRRMA's official #3 page/body says 13 October 2026, 22:00. This is a documented citation-date mismatch, not yet a demonstrated source revision or error. Preserve page publication/listing date, report sequence, body-declared cutoff, secondary citation date and retrieval time separately.

Consequence and capability: beneficiary eligibility and recovery planning can be delayed when municipal/district records are not shared or verified consistently. Candidate reusable capability: reconcile ENTITY / RELATION / EVENT / EVIDENCE / CAPABILITY / ACTION across beneficiary/service records with stable identity only where lawful, geography, household/person unit, authority, eligibility/verification state, service date, source cutoff, supersession and explicit UNKNOWN conflicts. Reuse existing Signal/Evidence and identity/provenance seams. No new table, primitive, collector or duplicate ledger.

Existing seam: Signal already stores canonical URL, publication/retrieval timestamps, provenance, collection status and supersession. ObserverEngine currently assigns published_at from metadata.published_at or metadata.timestamp, while retrieval time uses metadata.retrieved_at or metadata.timestamp; a generic timestamp can therefore be copied into publication time. research_evidence_assessment compares publication date to retrieval time. Trace the full normalization → validation → Evidence writer → serializer path before any schema change.

Rights: NDRRMA, UN and NRCS source-specific robots/terms, retention and provider-use scopes were not reviewed; manual citation only / NOT CLEARED for automated collection, body persistence or provider transmission. No personal beneficiary records accessed.

Next: retrieve and inspect official #3/#4 PDFs and compare body cutoffs/revisions with UN/NRCS accounts; review public verification forms/data dictionaries and exact source rights before any collection. No D-number or UNKNOWN_MAP projection edit was made.
