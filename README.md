# AWS Cloud Practitioner (CLF-C02) Practice

A free practice quiz for the **AWS Certified Cloud Practitioner (CLF-C02)**
exam. Questions are in English, as in the real exam, with explanations in
Indonesian. No registration and no installation are required — it runs
directly in your browser, on a phone or a computer.

## [Start Practice](https://arhamooon.github.io/AWS-CCP-Practice/)

## Quick Start

1. Open the link above.
2. Select **Start Exam** on **Practice Exam 1** for a timed simulation,
   or **Start Practice** to study the same questions with instant
   explanations and no timer.
3. Answer the 65 questions (within 90 minutes in Exam mode), then review
   the explanations.

There are seven practice exams. Work through them in order — each one
covers different questions — and retake any exam to improve your score.
Your best score for each exam is shown on its card.

That is all. Nothing needs to be downloaded or registered to begin.

## Install on Your Device

Installing adds an icon to your home screen and allows the quiz to work
offline after the first visit. It is optional — the quiz also works
directly in the browser.

| Device | Steps |
| --- | --- |
| Android (Chrome) | Open the [quiz link](https://arhamooon.github.io/AWS-CCP-Practice/), tap the **⋮** menu, then select **Add to Home screen** or **Install app**. |
| iPhone / iPad (Safari) | Open the [quiz link](https://arhamooon.github.io/AWS-CCP-Practice/), tap **Share**, then select **Add to Home Screen**. |
| Desktop (Chrome / Edge) | Open the [quiz link](https://arhamooon.github.io/AWS-CCP-Practice/) and click the **install** icon at the right end of the address bar. |

The quiz also includes an **Install App** button that guides you through
these steps.

## Download for Offline Use

To keep a local copy of the quiz:

1. [Download the ZIP file](https://github.com/arhamooon/AWS-CCP-Practice/archive/refs/heads/main.zip).
2. Extract it — on Windows, right-click the file and select
   **Extract All**; on macOS, double-click the ZIP file.
3. Open the extracted folder and double-click **`index.html`**.
   The quiz opens in your browser and works without an internet connection.

## What's Included

The question bank contains **455 multiple-choice questions** covering the
four CLF-C02 exam domains, organized into **seven fixed practice exams**
of 65 questions each. Every question appears in exactly one exam, and
each exam follows the official blueprint proportions.

| Domain | Questions |
| --- | ---: |
| 1. Cloud Concepts | 112 |
| 2. Security and Compliance | 133 |
| 3. Cloud Technology and Services | 154 |
| 4. Billing, Pricing, and Support | 56 |
| **Total** | **455** |

Each **Practice Exam (1–7)** can be taken in two ways:

- **Start Exam** — a simulation of the real exam: **65 questions in
  90 minutes**, scored from 100 to 1,000, with a passing score of
  **700** and no answer hints.
- **Start Practice** — the same 65 questions with instant feedback and
  an explanation after each answer, and no timer. Recommended for
  learning a package before attempting it as an exam.

Your exam status, best score, and last attempt for each package are saved
on your device and shown on its card; practice results are tracked
separately and do not affect the exam status or best score.

The practice exams are an additional way to practice — everything else
remains as before. A **Custom Practice** section below the exams offers
the original two study modes:

- **Practice Mode** — untimed, with immediate feedback and an explanation
  after each question. Recommended for learning.
- **Exam Mode** — a simulation of the real exam: **65 questions in
  90 minutes**, scored from 100 to 1,000, with a passing score of **700**.
  Questions are drawn in the same proportions as the official exam
  blueprint (16 + 19 + 22 + 8 across the four domains).

## Features

- Seven fixed practice exams (65 questions each) covering all 455 questions,
  each available as a timed exam or as untimed practice with explanations.
- Best score and progress for each exam are saved on your device.
- Questions and answer options are shuffled in every session.
- An explanation in Indonesian accompanies every question.
- Incorrectly answered questions are collected automatically for review.
- Statistics show accuracy by domain, highlighting areas that need work.
- Light and dark themes.
- Works offline once installed or downloaded.
- A share button copies the quiz link for sending to others.

## Frequently Asked Questions

**Is it free?**
Yes. The quiz is completely free.

**Do I need an account?**
No. Open the link and start practicing.

**Can I use it on my phone?**
Yes. Open the link in your phone's browser, or install it to your home
screen using the steps above.

**Does it work without an internet connection?**
Yes, after it has been installed to your home screen or downloaded as a
ZIP file.

**Where is my progress stored?**
In your own browser, on your device. It is not sent anywhere, and no one
else can see it.

**Are these the real exam questions?**
No. These are original practice questions written for study, aligned with
the official CLF-C02 exam topics. They are not leaked exam content.

---

## For Developers and Contributors

The sections below are technical references. They are not required to use
the quiz.

<details>
<summary><b>Running locally and deployment</b></summary>

The application is a single HTML file (`index.html`) with PWA support
(`manifest.webmanifest`, `sw.js`, and icons). There is no backend and no
build step. It runs by opening `index.html` directly (`file://`), through
a local server (`python3 -m http.server`, then
`http://localhost:8000`), and live on GitHub Pages at
https://arhamooon.github.io/AWS-CCP-Practice/

Deployment is automated with GitHub Actions
(`.github/workflows/pages.yml`) on every push to `main`. The Pages source
is set to GitHub Actions.

</details>

<details>
<summary><b>Technical features and data storage</b></summary>

- Practice Mode: instant feedback, answers locked once checked, and
  per-question state preserved across navigation and flagging.
- Exam Mode: CLF-C02 blueprint weighting (16/19/22/8), a 90-minute timer
  for 65 questions (scaled proportionally for single-domain exams),
  submission confirmation when questions are flagged or unanswered, and a
  100–1,000 score scale (pass at 700).
- Answer options are shuffled with key remapping; multi-select questions
  are limited to the required number of answers.
- The question map is keyboard accessible; per-domain accuracy is shown in
  results and statistics.
- PWA: installable, with a cache-first service worker for same-origin
  assets and offline support after the first visit (http/https only; the
  `file://` experience is unaffected).
- Data is stored in `localStorage`: session history, domain statistics,
  per-exam progress (attempts, best and last score), the wrong-answer
  collection, imported questions, and theme. History from
  earlier versions remains readable and can be cleared from the Statistics
  tab.

</details>

<details>
<summary><b>Question bank and Questions.json</b></summary>

- `index.html` embeds the question bank (`const BANK = [...]`) so the quiz
  works from `file://` without a server.
- `Questions.json` is the same bank in plain JSON, provided for editing,
  sharing, or re-importing. Editing `Questions.json` alone does **not**
  change the application; import the file through the app, or copy its
  contents into `const BANK` in `index.html`.
- The bank contains 455 questions: Domain 1 = 112, Domain 2 = 133,
  Domain 3 = 154, Domain 4 = 56. Each question carries an `exam` field
  (1–7) assigning it to exactly one practice exam; each exam contains
  16/19/22/8 questions across the four domains. Imported questions have
  no `exam` field and are used in Custom Practice only.
- Question IDs: `D{domain}-{number}` for the original repository bank,
  `D{domain}-X{number}` and `D{domain}-N{number}` for additional original
  questions, and `IMP-...` for questions imported in the browser.

</details>

<details>
<summary><b>Adding questions</b></summary>

The simplest method is to prepare a JSON file containing an array of
questions and select **Import Questions JSON** in the app. Duplicate or
invalid entries are skipped with an explanation; the rest are stored in
the browser and included in sessions immediately.

To add questions permanently to the repository, add each question object
to `const BANK` in `index.html` and to `Questions.json`, using this
format:

```javascript
{
  id: "D1-20",
  domain: 1,                    // 1-4
  objective: "1.1",
  type: "single-choice",        // or "multi-select"
  question: "Question text...",
  options: [
    { key: "A", text: "Option A" },
    { key: "B", text: "Option B" },
    { key: "C", text: "Option C" },
    { key: "D", text: "Option D" }
  ],
  answer: ["C"],                // array; more than one entry for multi-select
  explanation: "Explanation...",
  exam: 1                       // practice exam assignment, 1-7 (bank questions only)
}
```

</details>

<details>
<summary><b>File structure</b></summary>

| File | Purpose |
| --- | --- |
| `index.html` | The quiz application (single file, including the question bank) |
| `Questions.json` | A copy of the question bank in JSON |
| `manifest.webmanifest`, `sw.js`, `icon*.png`, `icon.svg`, `apple-touch-icon.png` | PWA support: home-screen installation and offline use |
| `.github/workflows/pages.yml` | Automated deployment to GitHub Pages |
| `README.md` | This document |

</details>

<details>
<summary><b>Copyright</b></summary>

Only add or import questions that you wrote yourself or have permission to
use. Questions from third-party practice sites are the copyrighted content
of their owners and must not be copied into this public repository without
permission. Linking to study resources is welcome; copying their question
banks is not.

</details>

<details>
<summary><b>Changelog</b></summary>

- **2026-12-14 — Practice mode per package:** each Practice Exam (1–7)
  can now also be taken with **Start Practice** — the same 65 questions,
  untimed, with instant feedback and explanations. Practice results are
  tracked separately from exam scores.
- **2026-12-13 — Seven practice exams:** the bank grew from 162 to 455
  original questions, organized into seven fixed 65-question practice
  exams with per-exam progress tracking. The all-English interface is
  included in this release.
- **2026-12-13 — Beginner-friendly release:** installable PWA with offline
  support, install/download/share controls in the app, and a README written
  for non-technical readers.
- **2026-12-13 — Integration and fixes:** question bank deduplicated
  (145 entries → 103 unique, plus 59 original questions = 162),
  blueprint-weighted exam mode, shuffled answer options, wrong-answer
  collection, per-domain accuracy, JSON import/export, and GitHub Pages
  deployment via Actions.

</details>
