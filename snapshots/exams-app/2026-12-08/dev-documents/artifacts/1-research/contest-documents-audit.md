# Contest documents audit (DATAPREV 2026 and PPSA 2025)

Status: **initial inventory on 2026-12-04, official-source checks and selected SHA-256 matches on 2026-12-07.** No PDF is stored in this repository. The original per-file reports are local and ignored by Git. `.foundation-backups/auditoria-pdf-20261204.csv` records names, hashes, pages and classes. `.foundation-backups/auditoria-pdf-conteudo-20261204.csv` records the first-page snippet and sampled-page text check. The audit scripts are in the same folder.

## Method and limits

- Source: a local package supplied by the owner (`references-exams`), 177 PDFs.
- Verified: every file starts with the `%PDF-` header and opens with `pypdf` 7.2.0 (installed for this audit with owner approval); none is encrypted; SHA-256 values are distinct (no duplicate groups); 8,962 pages in total.
- Text was extracted from three sampled pages per file (first, middle, last). Classification combines file names and the first-page text. Full-page reading, role-by-role booklet checks and signature checks were **not** performed.
- All 177 files were rehashed on 2026-12-07 and match the original inventory. The source check below compares SHA-256 of selected public files against that inventory. The initial counts retain the original filename classes. See the findings for confirmed corrections. Redistribution rights remain `UNVERIFIED`.

## Initial counts by contest and name-based class

| Class | DATAPREV 2026 | PPSA 2025 |
|---|---:|---:|
| Notices (edital, annexes) | 6 | 8 |
| Rectifications | 1 | 7 |
| Exam booklets / exam matrices | 41 | 11 |
| Answer keys (name contains "gabarito") | 2 | 1 (appeal result only) |
| Objective-exam results | 1 | 1 |
| Discursive-exam results | 0 | 5 |
| Final results | 0 | 7 |
| Appeal results | 0 | 8 |
| Exemption / registration lists | 6 | 7 |
| Affirmative-action / assessment panels | 10 | 9 |
| Communications, publications | 3 | 6 |
| Role-level pages and unclassified | 4 | 33 |
| **Total** | **74** | **103** |

## Findings and gaps

1. **DATAPREV booklets and keys.** The 41 local booklets and both answer keys match FGV's public PDFs by SHA-256. A check of the booklet profiles and types against the extracted key headings found one matching block in each key for all 41 booklets, with questions numbered 1–70 in each block. The preliminary key has 22 pages and the final key has 21. The local Desenvolvimento de Software filenames omit `CNS003`, which FGV uses for all four types. [FGV contest page](https://conhecimento.fgv.br/concursos/dataprev26).
2. **DATAPREV opening notice gap.** The original 16-page notice published by Dataprev includes Desenvolvimento de Software, and its SHA-256 (`F2E8CF9A2FA9E342285CCAF21BFE7D44FEB63D34C5AB97E634D22A1255602615`) has no match in the local package. The reported `Edital_Dataprev_2026_Desenvolvimento_de_Software.pdf` filename remains unverified. The package contains a first-rectification extract, the second rectification and four convocation notices dated 2026-11-18. [Original DOU publication on Dataprev](https://dataprev.gov.br/sites/default/files/arquivos/edital_concurso_dataprev_2026-_diario_oficial_da_uniao_de_03-07-2026.pdf).
3. **PPSA matrix coverage.** All 32 public `Prova Matriz` PDFs have unique SHA-256 matches in the local package, including files saved under role names alone. The initial booklet class also captured an exam convocation and a preliminary accommodations result. The local file named `gabarito` contains a one-page appeals result. [PPSA contest page](https://www.presalpetroleo.gov.br/concurso-publico-ppsa/).
4. **PPSA partial package.** SHA-256 matches confirm the 2025-03-27 consolidated opening notice, the original and 2025-07-24 amended schedules, the 2025-07-24 third rectification and its 2025-07-28 update, the 2025-07-30 official objective-exam result, and the 2025-09-30, 2025-10-03 and 2025-10-14 versions of the final `Ampla Concorrência` result. `nao-identificado-01` is the 2025-07-28 update of the third rectification. Sampled text identifies `nao-identificado-02` as the opening notice dated 2025-01-23 and `perguntas-candidatos` as an FAQ. Use these descriptions in the manifest. [PPSA contest page](https://www.presalpetroleo.gov.br/concurso-publico-ppsa/).
5. **Sampled-text check:** in all 41 DATAPREV booklets one of the three sampled pages has almost no extractable text (blank or image-only page); not investigated further.
6. **Privacy:** 68 files have names suggesting results, candidate lists, exemption or panel outcomes, or convocations; they may contain personal data. One file had a CPF-like pattern on a sampled page (`ppsa-2025-edital-de-retificacao-no-2-dou.pdf`, an official gazette notice; likely an official's identifier, unreviewed). Do not publish or copy these PDFs to this repository. No answer sheets were identified, but not every page was read.
7. **Rights:** third-party documents; permission to redistribute has not been established.

## Official sources checked on 2026-12-07

- **DATAPREV 2026 opening notice.** Dataprev links the original Edital Nº 1/2026 as published on 2026-07-03 in the Diário Oficial da União (edition 123, section 3, starting on page 194). The file retrieved from FGV for the consolidated notice marked as amended on 2026-11-04 matches the local copy by SHA-256. The issue's role-specific filename remains unverified. [Dataprev contest page](https://dataprev.gov.br/conheca-dataprev-faca-parte-da-dataprev/concursos), [original DOU publication on Dataprev](https://dataprev.gov.br/sites/default/files/arquivos/edital_concurso_dataprev_2026-_diario_oficial_da_uniao_de_03-07-2026.pdf), [FGV consolidated notice](https://conhecimento.fgv.br/sites/default/files/concursos/29.10-edital-2-retificacao-dataprev.pdf).
- **DATAPREV 2026 objective exam.** FGV lists 41 distinct booklet URLs. Its four Desenvolvimento de Software booklet URLs identify the profile as `CNS003`. The organizer links the preliminary key dated 2026-10-13 and the final key dated 2026-11-19 for the 2026-10-11 exam. [FGV contest page and booklets](https://conhecimento.fgv.br/concursos/dataprev26), [preliminary key](https://conhecimento.fgv.br/sites/default/files/concursos/dataprev2026-gabaritos-para-publicacao.pdf), [final key](https://conhecimento.fgv.br/sites/default/files/concursos/18.11-gabarito-definitivo_ajustado.pdf).
- **PPSA 2025 opening notice and public matrices.** The DOU published the opening notice dated 2025-01-23 on 2025-01-24. PPSA lists 32 public matrices dated 2025-12-11. Text extraction paired all 60 numbered questions in the 18-page Desenvolvimento de Sistemas matrix with an inline answer marking. Both QConcursos PDF links with the exact role-specific `-prova.pdf` and `-gabarito.pdf` filenames from the issue return identical bytes, matching both the official matrix and the local `ppsa-2025-prova-matriz-desenvolvimento-de-sistemas.pdf` (`C01E6086D8A4DB22C993ADCD1DC99D869813CE5169560D4E6533A9D5A7CBD149`). The previously reported `(1)` copies still lack a verified hash. [Original DOU notice](https://www.in.gov.br/en/web/dou/-/edital-de-abertura-n-1-de-23-de-janeiro-de-2025-608859732), [official matrix](https://www.presalpetroleo.gov.br/wp-content/uploads/2025/12/Prova-Matriz-Analista-de-Tecnologia-da-Informacao-Desenvolvimento-de-Sistemas-11-12-2025.pdf), [QConcursos exam page](https://www.qconcursos.com/questoes-de-concursos/provas/idcap-2025-ppsa-analista-de-tecnologia-da-informacao-desenvolvimento-de-sistemas).
- **PPSA 2025 answer keys and individual exams.** PPSA says candidates can retrieve their individual exams and keys from their own IDCAP accounts. IDCAP lists the preliminary key (2025-06-30) and the official key (2025-07-14, amended 2025-07-29). Both links showed the candidate sign-in page in an unauthenticated check. The PPSA page mentions corresponding keys alongside the matrices, but the check identified no separate public answer-key link on that page. [PPSA contest page](https://www.presalpetroleo.gov.br/concurso-publico-ppsa/), [IDCAP publication index](https://idcap.selecao.net.br/informacoes/175/), [preliminary key entry](https://idcap.selecao.net.br/painel/provas/objetiva/html/488/1/), [official key entry](https://idcap.selecao.net.br/painel/provas/objetiva/html/488/0/).

## Next steps

- Extend the hash comparison to the remaining publications and record the source URL and retrieval date per file. Locate the DATAPREV role-specific notice and the PPSA `(1)` copies named in the issue.
- Obtain the PPSA candidate-version booklets and standalone IDCAP preliminary and amended keys through an authorized source if available. Their correspondence with the public December matrices remains unverified.
- Decide private storage for the PDFs; keep only manifests (name, hash, pages, status) in the public tab 02.

## Follow-up — original DATAPREV opening notice recovered on 2026-12-07

Retrieved the official 16-page [DOU opening notice](https://dataprev.gov.br/sites/default/files/arquivos/edital_concurso_dataprev_2026-_diario_oficial_da_uniao_de_03-07-2026.pdf) using curl with normal TLS verification after the Python HTTPS client failed its handshake. The PDF opens with pypdf and its SHA-256 matches the previously recorded value exactly: f2e8cf9a2fa9e342285ccaf21bfe7d44feb63d34c5ab97e634d22a1255602615.

Stored as dataprev-2026-edital-abertura-dou-2026-07-03.pdf in the owner's existing local DATAPREV package, outside Git. This closes the missing original-notice gap. The updated local package contains 75 DATAPREV PDFs and 103 PPSA PDFs (178 in total; 8,978 pages including the additional 16-page PDF). The earlier tables remain the 177-document baseline. The role-specific filename, PPSA duplicate variants, candidate-only standalone keys and individual exam/answer sheets remain unverified. Rights and privacy review remains mandatory before redistribution.

## Local inventory reconciliation

The current [public metadata manifest](contest-public-metadata-20261207.csv) includes 110 non-sensitive records. All 178 PDFs were rehashed, and 68 records requiring privacy review remain only in the local ignored inventory. Sixty hashes match the earlier official-download manifest. Two locally found JPEGs with answer-sheet filenames decode and share one hash; content and authenticity remain unverified, and both stay outside Git. No individual data or document image is published here.

## Full owner-supplied package reconciliation (2026-12-07)

The entire local PPSA-2025-pacote-parcial directory, not just references-exams, was recursively hashed. The [aggregate evidence](contest-full-package-summary-20261207.json) records 259 loose files, including 249 PDFs (181 unique SHA-256 hashes, 68 duplicate copies), 2 JPEG copies with one hash, 2 spreadsheets, 2 JSON manifests, 2 Python scripts, one text file and one ZIP. All 181 distinct PDFs opened with pypdf and total 8,990 pages. The existing reference subtree contains 178 distinct PDFs; three additional distinct PDFs (12 pages) were found outside it, consisting of candidate/convocation and official-publication material. Their individual metadata stays local pending privacy review. The ZIP contains 177 members; every member hash is already present among the loose files. No source file was modified, copied to Git or deleted. Full file and ZIP-member inventories are in the ignored local final-validation evidence directory.

The existing 18-page PPSA Desenvolvimento de Sistemas public matrix has the verified official SHA-256 c01e6086d8a4db22c993adcd1dc99d869813ce5169560d4e6533a9d5a7cbd149. Do not download it again. The four named PPSA project uploads were also located in the owner's Library: 771,455 bytes and 18 pages each, with identical full extracted text (60 questions and the expected specialization). Raw-file access was unavailable for these uploads, so exact byte equality with the local official matrix, including the two (1) variants, is not established. Standalone preliminary/final IDCAP answer keys and individual candidate versions remain separately gated; the public matrix is not a substitute for these.

The Library file Edital_Dataprev_2026_Desenvolvimento_de_Software.pdf was opened and identified as DATAPREV Edital 001/2026 (63 pages, 877,135 bytes, SHA-256 d112d767d7a2e8ac92aa07250fcb348d9a406759b4c5bf665cb45dd6202a2c77). Its hash does not match any loose PDF in the audited local package. Its exact official version/hash has not yet been matched to an official publication. The separate official 16-page opening notice and consolidated notice were already recovered/verified as documented above. The Library copy remains separate from the 181 local PDF hashes.

Keep individual candidate materials and full manifests private. These counts supersede the 178-PDF count only for the complete package; the reference subtree still contains 178 distinct PDFs. No external storage destination has been authorized.

## Canonical deduplicated PDF collection

The owner requested a single canonical copy of each PDF, with standardized names. The [canonical summary](contest-canonical-pdf-summary-20261207.json) records 181 distinct SHA-256 hashes (75 DATAPREV 2026 and 106 PPSA 2025), 8,990 pages, and 68 redundant copies excluded from the active collection. All 181 ZIP members and local canonical files were compared byte-for-byte by SHA-256 to the original inventory. The original recovery archive remains immutable and is not the active collection.

Naming convention: lowercase ASCII kebab-case, contest and edition prefix, document type, role/profile and booklet type where applicable, verified dates in ISO YYYY-MM-DD form, and a SHA-256-derived version suffix only where needed to distinguish different bytes or opaque source versions. Unknown dates and unconfirmed versions are not fabricated. Files are organized by contest, edition, and category (provas, gabaritos, editais-e-anexos, convocacoes, resultados-e-listas, comunicados-e-publicacoes). DATAPREV software booklets identify CNS003; PPSA public matrices are distinguished from candidate-specific exams and independent answer keys.

The private manifest records all original paths for each canonical hash, page count, size, and access classification. The [non-sensitive canonical metadata](contest-canonical-public-metadata-20261207.csv) is the subset suitable for the project repository. No PDFs or candidate records are committed to Git.

A heading recheck of the previously unidentified PPSA 163-page item (nao-identificado-02) indicates a list of disqualified candidates, not a verified opening notice. Its canonical name reflects that evidence and retains the unconfirmed-version marker; this supersedes the earlier tentative classification. Other indistinguishable publication versions remain marked unconfirmed.

The canonical asset name in the private recovery release is exams-canonical-pdfs-20261207.zip. Consult the release and compare its SHA-256 to the summary before use. The historical raw archive is for recovery only, not import or ordinary study.
