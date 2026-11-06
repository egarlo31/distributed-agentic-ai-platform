# DAICP Data and Knowledge Audit Catalog

**Prepared:** October 28, 2026  
**Language:** English  
**Purpose:** Review candidate sources calmly before downloading, indexing, training, or evaluating.

This is an audit workbook in Markdown, not a declaration that any source is approved.
It includes datasets, technical-document collections, experimental environments and
unresolved discovery leads. These categories must not be counted as interchangeable datasets.
This expanded catalog consolidates the earlier data-source investigation and new search results.

## Navigation

- [Source index](#source-index)
- [Individual source cards](#individual-source-cards)
- [Audit procedure](#audit-procedure)
- [Decision rubric](#decision-rubric)
- [Audit record template](#audit-record-template)
- [Acquisition order](#acquisition-order)

## Evidence and Status Rules

- **Public description reviewed:** publisher documentation/card or official repository was inspected; underlying records may remain inaccessible.
- **Previously reviewed:** retained from the earlier source investigation; not re-counted or re-downloaded here.
- **Lead only / Hold:** existence or announcement found, but access/provenance/rights remain unresolved.
- All sources start **Not audited** at artifact level. A visible preview is not a completed data audit.
- Counts and sizes are source-reported. Missing quantities are intentionally not guessed.
- License labels report publisher statements, not independent clearance of upstream material.
- Gated conditions were not accepted. Account information was not submitted. No bulk data was downloaded.
- RAG knowledge, SFT targets, and held-out evaluation must remain separately controlled.
- Priority is a proposed fit for DAICP, not an empirical quality score.

## Source Index

| Audit ID | Source | Kind / proposed use | Priority | Artifact audit |
|---|---|---|---|---|
| AUD-001 | [Open5GS troubleshooting](https://open5gs.org/open5gs/docs/troubleshoot/01-simple-issues/) | RAG: services, configuration, connectivity checks; pair with deployed Open5GS version | P0 | Not audited |
| AUD-002 | [O-RAN SC documentation](https://docs.o-ran-sc.org/en/latest/) | RAG extension for O-RAN incidents | P0 for O-RAN scope | Not audited |
| AUD-003 | [3GPP TS 23.501](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/18.10.00_60/ts_123501v181000p.pdf) | RAG: NF responsibilities, interfaces and dependencies | P0, rights review | Not audited |
| AUD-004 | [3GPP specifications portal](https://portal.3gpp.org/Specifications.aspx?WiUid=740005&q=1) | RAG: registration/session procedures and expected interactions | P0, rights review | Not audited |
| AUD-005 | [3GPP TS 24.501](https://portal.3gpp.org/desktopmodules/Specifications/SpecificationDetails.aspx?specificationId=3370) | RAG: message semantics, protocol causes and state behavior | P1 | Not audited |
| AUD-006 | [3GPP TS 28.552 reference](https://www.itu.int/itu-t/workprog/wp_a5_out.aspx?isn=9919) | RAG: explain relevant measurements rather than indexing arbitrary numeric streams | P1 | Not audited |
| AUD-007 | [CoreOps](https://huggingface.co/datasets/zixuan0615/CoreOps) | Primary operational development/evaluation; derive SFT only from independent training runs | P0 | Not audited |
| AUD-008 | [TeleLogs](https://huggingface.co/datasets/netop/TeleLogs) | RAN RCA evaluation and optional task-specific training | P1 | Not audited |
| AUD-009 | [TelecomTS](https://huggingface.co/datasets/AliMaatouk/TelecomTS) | KPI interpretation, controlled anomaly examples, optional SFT | P1 | Not audited |
| AUD-010 | [TeleQnA](https://huggingface.co/datasets/netop/TeleQnA) | Prefer as knowledge evaluation, not RCA ground truth or indexed answer bank | P1 evaluation | Not audited |
| AUD-011 | [TeleQuAD v4](https://github.com/EricssonResearch/TeleQuAD/tree/main/extractive/v4) | Retrieval/answer grounding and abstention experiments | Conditional | Not audited |
| AUD-012 | [Tele-Eval](https://huggingface.co/datasets/AliMaatouk/Tele-Eval) | Optional broad telecom adaptation, or evaluation if kept entirely held out | P2 | Not audited |
| AUD-013 | [Tele-Data](https://huggingface.co/datasets/AliMaatouk/Tele-Data) | Optional filtered knowledge discovery or continued-pretraining research | P2; not initial download | Not audited |
| AUD-014 | [TSpec-LLM](https://huggingface.co/datasets/rasoul-nikbakht/TSpec-LLM) | Candidate RAG extraction source, preserving sections, versions, tables and provenance | Conditional | Not audited |
| AUD-015 | [SPEC5G](https://github.com/SysNetS/SPEC5G) | Protocol NLP experiments; not an incident-resolution dataset | P2 | Not audited |
| AUD-016 | [srsRAN documentation](https://docs.srsran.com/projects/project/en/latest/) | RAG for a matching srsRAN-based experimental deployment | Conditional | Not audited |
| AUD-017 | [TeleLogsAgent](https://huggingface.co/datasets/netop/TeleLogsAgent) | Evaluation first; later assess permitted training examples for tool-oriented troubleshooting. | P1 | Not audited |
| AUD-018 | [Telco Troubleshooting Agentic Challenge](https://huggingface.co/datasets/netop/Telco-Troubleshooting-Agentic-Challenge) | Candidate task/evaluation source; training eligibility depends on the specific release and rules. | P1 | Not audited |
| AUD-019 | [ORAN-Bench-13K](https://github.com/prnshv/ORAN-Bench-13K) | O-RAN knowledge evaluation; not operational incident RCA ground truth. | P1 | Not audited |
| AUD-020 | [ORANBench subset](https://huggingface.co/datasets/prnshv/ORANBench) | Small initial O-RAN knowledge evaluation. | P1 | Not audited |
| AUD-021 | [TeleTables](https://huggingface.co/datasets/netop/TeleTables) | Evaluate table extraction and grounded interpretation; optional strictly separate training subset. | P1 | Not audited |
| AUD-022 | [TeleMath](https://huggingface.co/datasets/netop/TeleMath) | Secondary evaluation of numerical reasoning; does not directly measure RCA. | P2 | Not audited |
| AUD-023 | [5G-NIDD](https://github.com/yushan1986/5g-nidd) | Security-related observations and attack evaluation; compare with existing SRC-001 before acquisition. | P1 security | Not audited |
| AUD-024 | [Colosseum O-RAN COMMAG](https://github.com/wineslab/colosseum-oran-commag-dataset) | Additional RAN performance observations and configuration-to-performance analysis. | P2 | Not audited |
| AUD-025 | [RCAEval](https://huggingface.co/datasets/phamquiluan/RCAEval) | Complementary RCA methodology and transfer experiments; not telecom-specific evidence. | P2 | Not audited |
| AUD-026 | [Loghub](https://github.com/logpai/loghub) | Parsing robustness, anomaly detection and background log adaptation; not a ready-made 5G RAG corpus. | P2 | Not audited |
| AUD-027 | [AIOps Challenge 2020](https://github.com/NetManAIOps/AIOps-Challenge-2020-Data) | Complementary fault-localization/multisource experiments. | P2 conditional | Not audited |
| AUD-028 | [CICIoT2023](https://www.unb.ca/cic/datasets/iotdataset-2023.html) | Optional security stress tests only; not native 5G-core RCA data. | P3 optional | Not audited |
| AUD-029 | [free5GC](https://github.com/free5gc/free5gc) | RAG from reviewed version-matched architecture/configuration material; possible future owned testbed generation. | P2 documentation | Not audited |
| AUD-030 | [UERANSIM documentation](https://github.com/aligungr/UERANSIM/wiki) | RAG for simulator configuration and interpretation of simulator-side failures. | P1 documentation | Not audited |
| AUD-031 | [Wireless Fault Localization Challenge](https://signalprocessingsociety.org/publications-resources/data-challenges/root-cause-analysis-wireless-network-faults-localization) | Potential telecom-specific fault-localization lead. | P2 lead only | Not audited |
| AUD-032 | [AIOps 2022 community mirror](https://zenodo.org/records/19176851) | Discovery lead only, not a primary-source-approved training collection. | Hold | Not audited |

## Individual Source Cards

### AUD-001 — [Open5GS troubleshooting](https://open5gs.org/open5gs/docs/troubleshoot/01-simple-issues/)

**Priority:** P0  
**Description / published scope:** Official operational troubleshooting instructions  
**Proposed DAICP use:** RAG: services, configuration, connectivity checks; pair with deployed Open5GS version  
**Access and license evidence:** Public page; confirm applicable website/document license before corpus redistribution or training. Code license is not blanket website permission

**Specific audit questions and limits:** Match the software version used by CoreOps; distinguish operational troubleshooting documentation from code license terms.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-002 — [O-RAN SC documentation](https://docs.o-ran-sc.org/en/latest/)

**Priority:** P0 for O-RAN scope  
**Description / published scope:** Architecture, RIC, OAM, SMO, integration and testing documentation  
**Proposed DAICP use:** RAG extension for O-RAN incidents  
**Access and license evidence:** [Documentation license](https://docs.o-ran-sc.org/en/n-release/license.html) explicitly states CC BY 4.0; distinguish documentation from software licenses

**Specific audit questions and limits:** Match O-RAN SC release and component to actual incidents. Documentation under CC BY 4.0 must not be conflated with differently licensed software.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-003 — [3GPP TS 23.501](https://www.etsi.org/deliver/etsi_ts/123500_123599/123501/18.10.00_60/ts_123501v181000p.pdf)

**Priority:** P0, rights review  
**Description / published scope:** 5GS system architecture; example publication is Release 18 V18.10.0, not claimed latest  
**Proposed DAICP use:** RAG: NF responsibilities, interfaces and dependencies  
**Access and license evidence:** Public access is not a blanket reuse license; see [3GPP legal matters](https://www.3gpp.org/about-us/legal-matters)

**Specific audit questions and limits:** Verify the selected release matches the testbed; inspect PDF extraction quality and distinguish normative requirements from explanatory text.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-004 — [3GPP specifications portal](https://portal.3gpp.org/Specifications.aspx?WiUid=740005&q=1)

**Priority:** P0, rights review  
**Description / published scope:** Includes TS 23.502 procedures  
**Proposed DAICP use:** RAG: registration/session procedures and expected interactions  
**Access and license evidence:** Select exact release/version compatible with the experimental system; rights review

**Specific audit questions and limits:** Select exact TS 23.502 versions; preserve procedure identifiers and NF interactions. A portal entry is a discovery route, not a downloaded corpus.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-005 — [3GPP TS 24.501](https://portal.3gpp.org/desktopmodules/Specifications/SpecificationDetails.aspx?specificationId=3370)

**Priority:** P1  
**Description / published scope:** NAS protocol for 5GS, Stage 3  
**Proposed DAICP use:** RAG: message semantics, protocol causes and state behavior  
**Access and license evidence:** Public portal; same rights/version considerations

**Specific audit questions and limits:** Preserve cause-code tables and state-machine context during conversion; check protocol-release compatibility.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-006 — [3GPP TS 28.552 reference](https://www.itu.int/itu-t/workprog/wp_a5_out.aspx?isn=9919)

**Priority:** P1  
**Description / published scope:** 5G performance measurements  
**Proposed DAICP use:** RAG: explain relevant measurements rather than indexing arbitrary numeric streams  
**Access and license evidence:** Use official publication and exact version; rights review

**Specific audit questions and limits:** Retrieve the actual official specification; the linked reference record is not the full measurement definition. Preserve units and measurement conditions.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-007 — [CoreOps](https://huggingface.co/datasets/zixuan0615/CoreOps)

**Priority:** P0  
**Description / published scope:** Experimental Open5GS/ContainerLab/UERANSIM testbeds with 22 and 97 NF instances; detection, classification, RCA and remediation tasks  
**Proposed DAICP use:** Primary operational development/evaluation; derive SFT only from independent training runs  
**Access and license evidence:** Card states CC BY 4.0; public repository. Code and data terms are distinct

**Specific audit questions and limits:** Verify fault injection success versus observable effects; inspect temporal alignment, overlapping faults and shared runs across 22NF/97NF settings. Labels and mitigation hints remain privileged.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-008 — [TeleLogs](https://huggingface.co/datasets/netop/TeleLogs)

**Priority:** P1  
**Description / published scope:** Synthetic 5G drive-test RCA; configurations, user-plane measurements and eight predefined root causes; train/test partitions  
**Proposed DAICP use:** RAN RCA evaluation and optional task-specific training  
**Access and license evidence:** MIT metadata, gated access, explicit author request against public redistribution; inspect and accept actual access terms

**Specific audit questions and limits:** Check access conditions and official split rules. Inspect simulator assumptions and repeated scenarios; do not label this synthetic drive-test dataset as production incident evidence.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-009 — [TelecomTS](https://huggingface.co/datasets/AliMaatouk/TelecomTS)

**Priority:** P1  
**Description / published scope:** 32,000 windows, 128 timesteps, 18 channels; card reports 2,210,185 QA instances; real and synthetic anomalies  
**Proposed DAICP use:** KPI interpretation, controlled anomaly examples, optional SFT  
**Access and license evidence:** MIT metadata, visible JSONL/Parquet preview; 1.27 GB reported by Hub

**Specific audit questions and limits:** Separate observed KPIs from anomaly labels, diagnosis-bearing descriptions, tickets, answers and generated reasoning. Split original scenarios before expanding QA pairs.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-010 — [TeleQnA](https://huggingface.co/datasets/netop/TeleQnA)

**Priority:** P1 evaluation  
**Description / published scope:** 10,000 multiple-choice telecom knowledge questions  
**Proposed DAICP use:** Prefer as knowledge evaluation, not RCA ground truth or indexed answer bank  
**Access and license evidence:** MIT metadata; access currently gated

**Specific audit questions and limits:** Separate knowledge-testing accuracy from RCA ability. Keep answer keys and explanations out of evaluation-time retrieval; check overlap with other standards-derived corpora.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-011 — [TeleQuAD v4](https://github.com/EricssonResearch/TeleQuAD/tree/main/extractive/v4)

**Priority:** Conditional  
**Description / published scope:** 4,485 manually annotated extractive questions, contexts, answer offsets and impossible-question flag  
**Proposed DAICP use:** Retrieval/answer grounding and abstention experiments  
**Access and license evidence:** Public repository; an explicit applicable data license was not established in the reviewed README

**Specific audit questions and limits:** Confirm applicable data license. Audit answer offsets and unanswerable examples; group related questions by source document before splitting.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-012 — [Tele-Eval](https://huggingface.co/datasets/AliMaatouk/Tele-Eval)

**Priority:** P2  
**Description / published scope:** 750,000 open-ended QA pairs generated with Mixtral from Tele-Data and filtered  
**Proposed DAICP use:** Optional broad telecom adaptation, or evaluation if kept entirely held out  
**Access and license evidence:** MIT metadata; inspect original source rights and provenance

**Specific audit questions and limits:** Synthetic QA is not expert-verified RCA. Audit generated-answer accuracy, source overlap and train/evaluation contamination before selecting any training subset.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-013 — [Tele-Data](https://huggingface.co/datasets/AliMaatouk/Tele-Data)

**Priority:** P2; not initial download  
**Description / published scope:** Approximately 2.5 billion tokens from standards, arXiv, Wikipedia and Common Crawl sources  
**Proposed DAICP use:** Optional filtered knowledge discovery or continued-pretraining research  
**Access and license evidence:** MIT metadata is the publisher declaration, not independent clearance of every upstream item; viewer flags a custom loading script

**Specific audit questions and limits:** Filter to selected 5G tasks before downloading broadly. Inspect upstream source rights and metadata, historical releases, duplicates and custom loading code.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-014 — [TSpec-LLM](https://huggingface.co/datasets/rasoul-nikbakht/TSpec-LLM)

**Priority:** Conditional  
**Description / published scope:** 3GPP documentation processed into Markdown/DOCX; card reports coverage through April 2025  
**Proposed DAICP use:** Candidate RAG extraction source, preserving sections, versions, tables and provenance  
**Access and license evidence:** CC BY-NC 4.0 metadata and gated license acceptance; verify underlying rights and intended use

**Specific audit questions and limits:** Verify non-commercial compatibility and accepted terms. Review conversion fidelity, duplicated specification releases and document hierarchy.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-015 — [SPEC5G](https://github.com/SysNetS/SPEC5G)

**Priority:** P2  
**Description / published scope:** Protocol-specification NLP dataset and downstream tasks  
**Proposed DAICP use:** Protocol NLP experiments; not an incident-resolution dataset  
**Access and license evidence:** Apache-2.0 repository declaration; inspect individual data artifacts and upstream specification rights

**Specific audit questions and limits:** Determine which NLP downstream task matches DAICP. Specification-classification or summarization labels must not be presented as incident RCA truth.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-016 — [srsRAN documentation](https://docs.srsran.com/projects/project/en/latest/)

**Priority:** Conditional  
**Description / published scope:** RAN implementation documentation including troubleshooting  
**Proposed DAICP use:** RAG for a matching srsRAN-based experimental deployment  
**Access and license evidence:** Public documentation; applicable document permissions not verified in this review

**Specific audit questions and limits:** Confirm applicable document license, software branch and deployment relevance. Do not substitute implementation-specific srsRAN assumptions for Open5GS behavior.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-017 — [TeleLogsAgent](https://huggingface.co/datasets/netop/TeleLogsAgent)

**Priority:** P1  
**Description / published scope:** 5G RCA benchmark and framework emphasizing structured tool use; public card reviewed.  
**Proposed DAICP use:** Evaluation first; later assess permitted training examples for tool-oriented troubleshooting.  
**Access and license evidence:** MIT metadata; gated access; explicit publisher request against public redistribution.

**Specific audit questions and limits:** Inspect tool schemas and permitted train/test usage. Do not confuse this benchmark environment with an implemented DAICP agent. Check overlap with TeleLogs.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-018 — [Telco Troubleshooting Agentic Challenge](https://huggingface.co/datasets/netop/Telco-Troubleshooting-Agentic-Challenge)

**Priority:** P1  
**Description / published scope:** Wireless/IP network diagnosis and troubleshooting challenge; public card reviewed.  
**Proposed DAICP use:** Candidate task/evaluation source; training eligibility depends on the specific release and rules.  
**Access and license evidence:** MIT metadata; gated access and publisher request against public redistribution.

**Specific audit questions and limits:** Inspect challenge rules, train/test labels, tool interfaces and overlap with TeleLogsAgent. Exact sample count and download size not independently verified.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-019 — [ORAN-Bench-13K](https://github.com/prnshv/ORAN-Bench-13K)

**Priority:** P1  
**Description / published scope:** Authors report 13,952 generated MCQs from 116 O-RAN specification documents; [paper](https://arxiv.org/abs/2407.06245).  
**Proposed DAICP use:** O-RAN knowledge evaluation; not operational incident RCA ground truth.  
**Access and license evidence:** Repository public. Confirm the full benchmark artifact license and underlying specification rights.

**Specific audit questions and limits:** Group by original document; keep answer keys out of the index. Identify applicable O-RAN versions and generated-question errors.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-020 — [ORANBench subset](https://huggingface.co/datasets/prnshv/ORANBench)

**Priority:** P1  
**Description / published scope:** 1,500 MCQs sampled from ORAN-Bench-13K, 500 per difficulty level.  
**Proposed DAICP use:** Small initial O-RAN knowledge evaluation.  
**Access and license evidence:** Dataset README states MIT.

**Specific audit questions and limits:** This is a derivative subset, not 1,500 additional independent examples. Never train on the parent and evaluate on this subset without removing overlap.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-021 — [TeleTables](https://huggingface.co/datasets/netop/TeleTables)

**Priority:** P1  
**Description / published scope:** 500 MCQs paired with 371 tables from 13 3GPP specifications; multiple table representations and reported human review.  
**Proposed DAICP use:** Evaluate table extraction and grounded interpretation; optional strictly separate training subset.  
**Access and license evidence:** MIT metadata; gated access; review the card and actual acceptance terms.

**Specific audit questions and limits:** Preserve table captions, row/column headers and units. Split by table/document. Do not present the correct option or generated answer as retrieved technical evidence.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-022 — [TeleMath](https://huggingface.co/datasets/netop/TeleMath)

**Priority:** P2  
**Description / published scope:** Telecommunications mathematical problem-solving benchmark; [publisher paper](https://arxiv.org/abs/2506.10674).  
**Proposed DAICP use:** Secondary evaluation of numerical reasoning; does not directly measure RCA.  
**Access and license evidence:** MIT metadata; gated access; publisher requests no public redistribution.

**Specific audit questions and limits:** Check units, numerical tolerances, executable calculations and whether reference code is required. Keep problem variants together across partitions.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-023 — [5G-NIDD](https://github.com/yushan1986/5g-nidd)

**Priority:** P1 security  
**Description / published scope:** Publisher repository for 5G network intrusion detection; links to public DOI and IEEE DataPort distribution.  
**Proposed DAICP use:** Security-related observations and attack evaluation; compare with existing SRC-001 before acquisition.  
**Access and license evidence:** Public discovery route: [dataset DOI](https://doi.org/10.23729/e80ac9df-d9fb-47e7-8d0d-01384a415361). Artifact license/access to confirm; article license is not automatically data license.

**Specific audit questions and limits:** Determine whether it duplicates or derives from sources already present locally. Attack class is not a verified root-cause explanation. Do not run attack scripts during a data audit.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-024 — [Colosseum O-RAN COMMAG](https://github.com/wineslab/colosseum-oran-commag-dataset)

**Priority:** P2  
**Description / published scope:** Experimental O-RAN slicing/scheduling dataset; README describes 4 BSs, 40 UEs and 3 slices per BS.  
**Proposed DAICP use:** Additional RAN performance observations and configuration-to-performance analysis.  
**Access and license evidence:** Public repository; exact dataset license to confirm before training or redistribution.

**Specific audit questions and limits:** Inspect radio technology and experimental vintage; O-RAN naming does not prove modern 5G-SA compatibility. Scheduling configurations are not fault labels. Split full experiments.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-025 — [RCAEval](https://huggingface.co/datasets/phamquiluan/RCAEval)

**Priority:** P2  
**Description / published scope:** 735 failure cases across microservice systems; metrics and, depending on suite, logs/traces. Publisher provides Parquet and [framework](https://github.com/phamquiluan/RCAEval).  
**Proposed DAICP use:** Complementary RCA methodology and transfer experiments; not telecom-specific evidence.  
**Access and license evidence:** MIT metadata on dataset card. Publisher reports approximately 3.4 GB Parquet download.

**Specific audit questions and limits:** Separate domain-transfer evaluation from 5G claims. Case names and manifest columns encode root cause: sanitize runtime IDs and paths. TORAI is a processed RE2 derivative, not automatically new independent cases.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-026 — [Loghub](https://github.com/logpai/loghub)

**Priority:** P2  
**Description / published scope:** Collection of system logs including multiple production/laboratory systems; annotated availability varies by dataset.  
**Proposed DAICP use:** Parsing robustness, anomaly detection and background log adaptation; not a ready-made 5G RAG corpus.  
**Access and license evidence:** Publisher describes research/academic availability; preserve attribution and inspect collection/member terms.

**Specific audit questions and limits:** Choose relevant members such as OpenStack or Linux instead of downloading every system. Some members lack anomaly labels. Inspect sensitive strings, templates, repeated sessions and source-specific licenses.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-027 — [AIOps Challenge 2020](https://github.com/NetManAIOps/AIOps-Challenge-2020-Data)

**Priority:** P2 conditional  
**Description / published scope:** Publisher README links Stage One data; describes failures, business/infrastructure metrics and traces. Stage Two is marked unavailable.  
**Proposed DAICP use:** Complementary fault-localization/multisource experiments.  
**Access and license evidence:** README restricts use to non-commercial purposes unless otherwise agreed.

**Specific audit questions and limits:** Check download-link health, original archive checksum and Chinese field meanings. Do not claim Stage Two is available. Existing mirrored editions need independent provenance checks.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-028 — [CICIoT2023](https://www.unb.ca/cic/datasets/iotdataset-2023.html)

**Priority:** P3 optional  
**Description / published scope:** UNB publisher describes 33 attacks in seven categories on an IoT topology of 105 devices.  
**Proposed DAICP use:** Optional security stress tests only; not native 5G-core RCA data.  
**Access and license evidence:** Publisher provides download route; exact artifact terms and download form to inspect.

**Specific audit questions and limits:** Domain mismatch is substantial. Preserve acquisition groups; prevent device identifiers and labels from making detection trivial. Do not count flows as independent incidents.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-029 — [free5GC](https://github.com/free5gc/free5gc)

**Priority:** P2 documentation  
**Description / published scope:** Official open-source 5G-core implementation repository.  
**Proposed DAICP use:** RAG from reviewed version-matched architecture/configuration material; possible future owned testbed generation.  
**Access and license evidence:** Public repository; inspect license for each code/document artifact. Documentation endpoint was not retrievable in this review.

**Specific audit questions and limits:** Do not import free5GC behavior as proof of Open5GS behavior. Repository is not itself an incident dataset. Any new fault-injection collection is a separate experiment.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-030 — [UERANSIM documentation](https://github.com/aligungr/UERANSIM/wiki)

**Priority:** P1 documentation  
**Description / published scope:** Official UE/gNB simulator documentation; relevant to the CoreOps testbed stack.  
**Proposed DAICP use:** RAG for simulator configuration and interpretation of simulator-side failures.  
**Access and license evidence:** Public wiki; specific document reuse permissions to confirm.

**Specific audit questions and limits:** Match version, configuration and simulation limitations. Distinguish simulator defects from actual network faults; this source is technical knowledge, not labeled RCA examples.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-031 — [Wireless Fault Localization Challenge](https://signalprocessingsociety.org/publications-resources/data-challenges/root-cause-analysis-wireless-network-faults-localization)

**Priority:** P2 lead only  
**Description / published scope:** IEEE SPS announcement of the ICASSP 2022 wireless root-cause localization challenge.  
**Proposed DAICP use:** Potential telecom-specific fault-localization lead.  
**Access and license evidence:** Announcement verified; dataset files, current download route, schema and license not verified.

**Specific audit questions and limits:** Resolve original host access and rights first. Do not approve or count this source as acquired data based on an announcement.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

### AUD-032 — [AIOps 2022 community mirror](https://zenodo.org/records/19176851)

**Priority:** Hold  
**Description / published scope:** Zenodo depositor describes a re-upload of an earlier competition archive; 9.5 GB reported.  
**Proposed DAICP use:** Discovery lead only, not a primary-source-approved training collection.  
**Access and license evidence:** Third-party mirror, not original publisher. Original authority and reuse permissions unresolved.

**Specific audit questions and limits:** Verify identity with original organizer, exact hashes, upstream terms and any missing files. A DOI does not establish redistribution authority. Prefer publisher-controlled alternatives.

**Record during inspection:** exact revision; files/formats; compressed and extracted
sizes; actual record count; independent incident/run/document count; raw languages;
label origin; missingness; duplicate rates; license evidence; applicable software/release.

- [ ] Retrieve and archive the applicable source card/license without changing originals.
- [ ] Inspect a small sample and document safe input fields versus target/label fields.
- [ ] Confirm the task matches a selected DAICP failure family.
- [ ] Identify source/acquisition groups and possible cross-dataset overlap.
- [ ] Decide permitted uses separately: RAG / SFT / evaluation / neither.
- [ ] Record decision, reviewer, date and unresolved issues.

**Decision:** Pending  
**Reviewer / date:** To be completed  
**Notes:** To be completed

## Audit Procedure

1. **Identity and access:** use the publisher route, record revision and terms. Start with metadata and one small sample.
2. **Provenance:** determine whether records are measured, simulated, injected, manually annotated or LLM-generated. Record mixed origins per field.
3. **Integrity:** hash downloads; compare published checksums; record archives and extracted sizes. Keep raw originals immutable.
4. **Schema:** inventory files and fields. Audit types, encodings, timezone, sampling rates, units, sequence lengths and truncation.
5. **Independence:** count acquisitions/incidents/documents, not only rows, tokens or generated questions. Detect near-duplicates and derivatives.
6. **Ground truth:** distinguish observed symptoms, injected faults, scenario labels and independently verified causes. Inspect overlapping faults and benign examples.
7. **Leakage:** inspect filenames, IDs, descriptions, tickets, explanations, labels, target columns and precomputed statistics. Text can contain the answer even when its field name appears harmless.
8. **Preparation fit:** the current knowledge indexer accepts UTF-8 Markdown/text/reStructuredText. Audit PDF/DOCX conversions and tables separately. Numeric telemetry needs an observation adapter, not blind text ingestion.
9. **Splits:** assign independent groups before chunking, overlapping windows, augmentation or QA expansion. Keep related acquisitions and document variants together where required by the experiment.
10. **Pilot:** test relevance and failure-family coverage on a small reviewed subset. Record a decision before scaling downloads or training.

### Failure-Family Coverage Matrix

Fill this matrix with actual evidence after inspection. An empty cell means unknown,
not absence. Multiple datasets covering the same symptom may add little new coverage.

| Family | Operational observations | Relevant technical knowledge | Verified training targets | Independent test cases | Gaps |
|---|---|---|---|---|---|
| NF registration / discovery | To audit | To audit | To audit | To audit | To audit |
| Core connectivity / availability | To audit | To audit | To audit | To audit | To audit |
| Authentication / session setup | To audit | To audit | To audit | To audit | To audit |
| Resource contention / degradation | To audit | To audit | To audit | To audit | To audit |
| RAN interference / mobility / throughput | To audit | To audit | To audit | To audit | To audit |
| Security / anomalous traffic | To audit | To audit | To audit | To audit | To audit |
| Benign / missing or contradictory evidence | To audit | To audit | To audit | To audit | To audit |

## Decision Rubric

Do not collapse these gates into a single attractive score:

| Gate | Accept when | Otherwise |
|---|---|---|
| Provenance/access | Owner, artifact identity and permitted access are established | Hold |
| License | Intended use and any restrictions are documented | Conditional / Hold |
| Task fit | Adds evidence for a selected failure family or a clearly labeled auxiliary test | Reject or auxiliary-only |
| Ground truth | The label means what the intended evaluation claims it means | Restrict task / Hold |
| Leakage | Safe inputs can be separated from answers and privileged metadata | Redesign adapter / Reject |
| Independence | Train/test groups and cross-source derivatives can be traced | Hold evaluation claims |
| Technical feasibility | Data can be inspected/processed within the available resources | Smaller pilot / Defer |

Record distinct permissions: a source may be approved for evaluation but not training,
or for local research but not redistribution. Never silently treat missing terms as approval.

## Audit Record Template

Copy this record below the relevant source card after inspecting actual artifacts.

```yaml
audit_id: AUD-XXX
status: not_audited
reviewer: null
review_date: null
source_url: null
publisher: null
revision_or_commit: null
artifact_paths: []
sha256: []
license_statement_url: null
intended_use_review: pending
access_conditions: null
download_bytes: null
extracted_bytes: null
formats: []
languages: []
software_versions: []
standard_releases: []
record_count: null
independent_group_count: null
group_definition: null
observation_fields: []
target_or_privileged_fields: []
annotation_method: null
label_reliability_findings: []
timezone_and_units: null
missingness_findings: []
duplicate_and_overlap_findings: []
sensitive_data_findings: []
proposed_split: null
conversion_or_adapter_required: null
approved_for_rag: false
approved_for_sft: false
approved_for_evaluation: false
redistribution_review: pending
blockers: []
decision_rationale: null
```

## Acquisition Order

1. **Core MVP:** inspect existing CoreOps-22NFs and matching Open5GS/UERANSIM knowledge; consider compatible 3GPP sections after rights review.
2. **Domain extension:** TeleLogs, TelecomTS and relevant O-RAN SC documentation.
3. **Quality checks:** TeleQuAD, TeleTables, TeleQnA and one O-RAN benchmark edition.
4. **Future tool-use evaluation:** TeleLogsAgent and the agentic challenge, subject to terms and future agent implementation.
5. **Optional breadth:** filtered Tele-Eval/Tele-Data, SPEC5G, Colosseum and selected RCAEval/Loghub subsets. Keep non-5G transfer results explicitly separate.
6. **Deferred:** uncertain mirrors, broken download routes, and sources without established rights or task fit.

Avoid double-counting ORANBench against its parent, GSMA repackagings against original
benchmarks, processed RCAEval suites against their raw cases, generated QA expansions
against incident counts, and multiple releases of the same specification against
independent knowledge coverage. The existing local SRC-001 source should also receive
an artifact-level provenance audit; its publisher record was not revalidated in this expansion.

## Completion Criteria

The first milestone is a small approved set covering chosen failure families, with
reproducible acquisition, clear rights, safe input adapters, and an independent test
partition. Dataset volume alone is not a completion criterion. No source in this
catalog is automatically approved for ingestion, training or evaluation.
