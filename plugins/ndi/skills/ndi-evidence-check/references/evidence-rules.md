# Evidence submission rules

Sources: SDAIA, *National Data Index*, version 2.0, November 2026, English edition, pp. 14, 19 and 95. SDAIA, *دليل مستخدم منصة المؤشر الوطني للبيانات «نضيء»* (NDI platform user guide), version 1.0, February 2024, Arabic, pp. 4–11 (published under the file name `DataPlatformUserGuideEn.pdf` although it is in Arabic). Paraphrased by Goava; not SDAIA's text.

**Status of the platform guide.** The guide is version 1.0 of February 2024, written for NDI v1.1 and the platform then called the NDI platform («منصة «نضيء»», after the index's Arabic name «نضيء»). NDI v2.0 renames the platform the National Data Governance Platform and does not itself set any file naming, format, size or deadline rule. No newer guide was found on 4 December 2026. Apply the guide's rules below as the latest published ones and tell the user to confirm them against the current platform instructions.

## Rules from NDI v2.0

| # | Rule | Source |
|---|---|---|
| N1 | Approval of a document that needs it comes from the **authority holder** («صاحب الصلاحية») or from someone they have delegated under the entity's approved **authority matrix**. | §8.2.1, p. 95 |
| N2 | The entity includes its approved **authority matrix** with the supporting evidence. | §8.2.1, p. 95 |
| N3 | Evidence must meet the acceptance criteria of Appendix II for the question and level. | pp. 19, 95 |
| N4 | Maturity is audited from the evidence and verified by **on-site assessments** by specialised audit teams, so the evidence must reflect what actually happens. | p. 14 |
| N5 | Some criteria name the approver explicitly, for example "approved by the authorized official" (DC.MQ.2 L2, DCM.MQ.3 L5, PDP.MQ.1 L2) or the entity's authority holder. Check the question's reference file. | pp. 267–268, 169, 275 |

## Rules from the platform user guide (v1.0, February 2024)

General criteria for supporting evidence (guide p. 5, §3.1):

| # | Rule |
|---|---|
| G1 | **Complete:** every required piece of evidence is there. |
| G2 | **Not damaged:** files open and are not corrupt or faulty. |
| G3 | **Accurate:** each piece of evidence matches the acceptance criteria given for it. |
| G4 | **Clear:** the content is legible and understandable. |
| G5 | **Current:** the latest version, including the current year. (These skills read "including the current year" as a point to confirm against the platform's current instructions, not as an automatic failure for an earlier date.) |
| G6 | **Approved by the entity.** (Read with N1–N2.) A general criterion of the guide that applies to every piece of evidence, not only to items whose own criteria mention approval. These skills read it cautiously: an unapproved or draft document is not ready (Partial in a gap assessment, never Seen or Stated). When G6 decides a result, say it is the 2024 guide's general approval criterion, to be confirmed against the platform's current instructions; call it an item criterion only where the item's own criteria also require approval. |
| G7 | **Named** according to the naming rules below, which follow the NDI document. |
| G8 | **Allowed formats only:** `.pdf`, `.docx`, `.xlsx`, `.xls`, `.pptx`, `.jpg`, `.jpeg`, `.png`. |
| G9 | **Maximum file size: 5 MB.** |

Other rules (guide pp. 4–5, 8):
- **G10** Attach the evidence for the level claimed **and for every level below it** (p. 5).
- **G11** Evidence for compliance with specifications shown at higher levels may be attached optionally, marked with the specification code (p. 5).
- **G12** Nothing is accepted **after the filling window closes** (p. 4).
- **G13** The entity is responsible for the accuracy of its answers and evidence (p. 4).
- **G14** Upload each file in the place provided for it (p. 8).

## File naming (guide p. 5, §3.2)

| Evidence kind | Pattern | Guide's examples (paraphrased titles) |
|---|---|---|
| Compliance evidence, one file per specification | domain code, `C`, then the specification number with dots turned into underscores, then the evidence name | `DG_C_1_1` approved data management strategy (DG.1.1); `DG_C_1_2` data management guiding principles (DG.1.2) |
| Compliance evidence, several files for one specification | as above, plus a sequence number | `DG_C_1_4_1` strategy approval decision; `DG_C_1_4_2` stakeholder engagement plan status report (both DG.1.4) |
| Maturity evidence (no specification) | domain code, `M`, then a number, then the evidence name | `DG_M_1` current data-related practices; `DG_M_2` implementation status report |

Which pattern applies: in the `questions-*.md` files, an evidence item tagged with a specification (for example `[DC.2.1]`) is compliance evidence and takes the `C` pattern for that specification; an item with no specification tag is maturity evidence and takes the `M` pattern. Say which you applied and why.

Working conventions used by these skills (suggested conventions, not SDAIA's rules). When you use one, call it "a suggested convention, not SDAIA's rule"; do not say who suggested it:
- Put the code first, then a space, then a short evidence name in the user's language, e.g. `DG_C_1_1 Data Management Strategy.pdf`. The guide does not say which separator to use between the code and the name.
- For maturity evidence the guide does not say how the number is assigned. Number maturity evidence in order within each domain and keep a register mapping each `M` number to its question and level, e.g. `DG_M_1` → DG.MQ.1 L1.
- Avoid characters other than letters, digits, spaces, `_` and `-` in file names. This is a precaution, not a published rule.

## Platform roles and workflow (guide pp. 6–11)

- Users sign in through the national single sign-on service (Nafath; the 2024 guide calls it «النفاذ الوطني الموحد»).
- Three entity roles, named as in the 2024 platform guide (not the NDI): **data entry** («مدخل بيانات الجهة») fills the form and uploads evidence; **entity auditor** («مدقق الجهة») checks each piece of evidence and returns questions with comments or passes them on; **entity approver** («معتمد الجهة») gives final approval, which submits the form and evidence to SDAIA.
- The Data Management Office runs the process within the window SDAIA sets.
- These platform role names come from the 2024 guide; the v2.0 platform may name them differently.

## Points to tell the user

- The 5 MB limit and the format list come from the 2024 guide, not from NDI v2.0.
- Whether the authority matrix must be attached once per submission or with each document is not stated; attaching it with the first approved document of each domain and referencing it elsewhere is a cautious practice, not a rule.
- The guide's naming example only covers the DG domain; apply the same pattern to the other domain codes.
