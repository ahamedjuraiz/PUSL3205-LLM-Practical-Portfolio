# Streamlit application test evidence

Source: student-pasted application text, 2026-11-30. This is a textual record, not screenshots or an independent live test. All sample data are fictional.

## Test 1: dense

**Question:** What is the daily fee for an overdue book, and what is the normal loan period?

**Actual answer:**

The daily fee for an overdue book is LKR 20 per book per day, as stated in [S1] finance_and_facilities.pdf page 2.

The normal loan period is 14 days, as stated in [S2] student_services.pdf page 1.

Retrieval: 6.16 s | Total: 35.05 s

Ranked evidence:

- S1: finance_and_facilities.pdf, page 2
- S2: student_services.pdf, page 1
- S3: finance_and_facilities.pdf, page 1
- S4: finance_and_facilities.pdf, page 4
- S5: academic_handbook.pdf, page 3

Page recall: 1; assistant-reviewed correctness: 1.

## Test 2: hybrid

**Question:** What is the daily fee for an overdue book, and what is the normal loan period?

**Actual answer:**

The daily fee for an overdue book is LKR 20 per book per day, as stated in [S1] finance_and_facilities.pdf page 2.

The normal loan period is not explicitly stated in the passages. The passages mention the loan period for equipment, which is up to seven days, but this is for laptops, not books.

Retrieval: 2.20 s | Total: 25.80 s

Ranked evidence:

- S1: finance_and_facilities.pdf, page 2
- S2: academic_handbook.pdf, page 4
- S3: academic_handbook.pdf, page 3
- S4: finance_and_facilities.pdf, page 4
- S5: academic_handbook.pdf, page 1

Page recall: 0.5; assistant-reviewed correctness: 0.5.

## Test 3: rerank

**Question:** What is the daily fee for an overdue book, and what is the normal loan period?

**Actual answer:**

The daily fee for an overdue book is LKR 20 per book per day, as stated in [S1] finance_and_facilities.pdf page 2.

The normal loan period for books is 14 days, as stated in [S3] student_services.pdf page 1.

Retrieval: 2.40 s | Total: 25.93 s

Ranked evidence:

- S1: finance_and_facilities.pdf, page 2
- S2: finance_and_facilities.pdf, page 4
- S3: student_services.pdf, page 1
- S4: academic_handbook.pdf, page 4
- S5: academic_handbook.pdf, page 3

Page recall: 1; assistant-reviewed correctness: 1.

## Test 4: rerank

**Question:** How many credits are allocated to DS499, and what module must I pass before DS301?

**Actual answer:**

The BSc Data Science capstone DS499 is worth 30 credits.

DS301 Applied Predictive Modelling requires a pass in DS201 Statistical Learning.

Retrieval: 2.71 s | Total: 32.87 s

Ranked evidence:

- S1: programme_catalogue.pdf, page 1
- S2: academic_handbook.pdf, page 2
- S3: programme_catalogue.pdf, page 3
- S4: programme_catalogue.pdf, page 2
- S5: academic_handbook.pdf, page 1

Page recall: 1; assistant-reviewed correctness: 1.

## Interpretation and limitations

Four student-supplied Streamlit text transcripts confirm all three retrieval methods and a two-document answer. For the library question, dense and rerank recover both required pages and answer correctly; hybrid recovers only the fee page, correctly reports LKR 20 per book per day and declines the missing 14-day loan period. Single-request UI timings (retrieval/total seconds): dense 6.16/35.05; hybrid 2.20/25.80; rerank 2.40/25.93. The DS499/DS301 rerank question correctly gives 30 credits and DS201 Statistical Learning with both supporting pages retrieved (2.71/32.87 s), but does not explicitly cite source labels. The subsequent screenshot confirms upload indexing mode (two PDFs, 12 chunks). These UI timings are not added to the controlled benchmark. Screenshot binary pending manual repository upload.

## Subsequent verification

Student-supplied screenshot confirms Upload PDFs selected, C — Hybrid + cross-encoder, top-k 5, academic_handbook.pdf and programme_catalogue.pdf, and 12 indexed chunks. It displays the correct 30-credit DS499 and DS201 Statistical Learning prerequisite answer, with 2.71 s retrieval and 32.87 s total, matching the fourth UI transcript. Source excerpts are collapsed in the screenshot; the supplied text transcript records the supporting pages. The actual screenshot was inspected but its binary is not yet in GitHub; manual upload is required. No group live demonstration is claimed.
