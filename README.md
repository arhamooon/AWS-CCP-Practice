# AWS Cloud Practitioner (CLF-C02) Practice

By **moonnite**.

A free practice quiz for the **AWS Certified Cloud Practitioner
(CLF-C02)** exam. Questions are in English, as in the real exam, with
explanations in Indonesian. No registration and no installation are
required — it runs directly in your browser, on a phone or a computer.

## [Start Practicing](https://mooonnite.github.io/AWS-CCP-Practice/)

## Features

- **Seven fixed packets (Packet A–G)** of 65 questions each (455 questions
  in total; every question appears in exactly one packet).
- Each packet can be taken as a **timed exam** (90 minutes, scored
  100–1,000, passing score 700) or as **untimed practice** with instant
  feedback and explanations. Practice progress is saved automatically and
  any packet can be restarted anytime.
- **Custom Practice** by domain, plus automatic review of missed
  questions.
- Practice progress is saved in your browser, so you can exit and
  continue where you left off.
- **Cheat Sheet** tab: two posters — a visual map of the AWS services covered by
  CLF-C02 with comparisons of similar services, plus an Exam Essentials panel
  (shared responsibility, Well-Architected pillars, support plans, pricing
  models, migration 6R + CAF, exam traps), downloadable as images or PDFs.
- Statistics with accuracy by domain, light and dark themes, and
  offline support once installed or downloaded.

## Getting Started

1. Open the [quiz](https://mooonnite.github.io/AWS-CCP-Practice/).
2. Select **Exam** on **Packet A** for a timed simulation, or
   **Practice** to study the same questions in domain order with instant
   explanations and no timer.
3. Review the explanations, then work through the remaining packets and
   retake any packet to improve your score. Your best score for each
   packet is shown on its card.

Prefer to review first? Open the **Cheat Sheet** tab.

### Install on your device (optional)

Installing adds an icon to your home screen and lets the quiz work
offline after the first visit.

| Device | Steps |
| --- | --- |
| Android (Chrome) | Open the quiz, tap the **⋮** menu, then select **Add to Home screen** or **Install app**. |
| iPhone / iPad (Safari) | Open the quiz, tap **Share**, then select **Add to Home Screen**. |
| Desktop (Chrome / Edge) | Open the quiz and click the **install** icon at the right end of the address bar. |

### Download for offline use

1. [Download the ZIP file](https://github.com/mooonnite/AWS-CCP-Practice/archive/refs/heads/main.zip).
2. Extract it — on Windows, right-click the file and select
   **Extract All**; on macOS, double-click the ZIP file.
3. Open the extracted folder and double-click **`index.html`**.

## How It Works

The question bank contains **455 multiple-choice questions** aligned
with the
[official AWS CLF-C02 exam guide](https://docs.aws.amazon.com/aws-certification/latest/cloud-practitioner-02/cloud-practitioner-02.html).
Every question is tagged with one of the 19 official task statements
(1.1–4.3), each task is covered by 15–35 questions, and every packet
touches all 19 tasks while following the official blueprint
proportions.

| Domain | Weight | Questions in bank | Per exam |
| --- | ---: | ---: | ---: |
| 1. Cloud Concepts | 24% | 112 | 16 |
| 2. Security and Compliance | 30% | 133 | 19 |
| 3. Cloud Technology and Services | 34% | 154 | 22 |
| 4. Billing, Pricing, and Support | 12% | 56 | 8 |
| **Total** | **100%** | **455** | **65** |

- **Exam mode** shuffles questions and answer options, applies the
  90-minute timer, and shows no answer hints until you submit.
- **Practice mode** presents questions in domain and task order, gives
  feedback as soon as you answer (for multiple-answer questions, once
  the required number of answers is selected), and saves your progress
  automatically once you start answering. The question-number map is
  hidden by default; select **Show Question Map** to reveal it.
- Exam status, best score, and last attempt are tracked per packet;
  practice results are tracked separately and do not affect exam
  scores.
- All progress and statistics are stored only in your browser
  (`localStorage`) on your device. Nothing is sent to a server.

For AWS's own preparation materials, see the
[AWS Skill Builder CLF-C02 exam-prep hub](https://skillbuilder.aws/category/exam-prep/cloud-practitioner-foundational-CLF-C02),
which includes the free Official Practice Question Set.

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
No. These are original practice questions written for study, aligned
with the official CLF-C02 exam guide's domains and task statements.

## Project Structure

The application is a single HTML file with no backend and no build
step. It runs by opening `index.html` directly, through a local server
(`python3 -m http.server`, then `http://localhost:8000`), and live on
GitHub Pages. Deployment is automated with GitHub Actions on every push
to `main`.

| File | Purpose |
| --- | --- |
| `index.html` | The quiz application, including the embedded question bank |
| `Questions.json` | The same question bank in plain JSON, for editing or re-importing |
| `cheat-sheet.webp`, `cheat-sheet.pdf` | Services Cheat Sheet image and printable PDF |
| `cheat-sheet-essentials.webp`, `cheat-sheet-essentials.pdf` | Exam Essentials cheat sheet image and printable PDF |
| `manifest.webmanifest`, `sw.js`, `icon*.png`, `icon.svg`, `apple-touch-icon.png` | PWA support: home-screen installation and offline use |
| `.github/workflows/pages.yml` | Automated deployment to GitHub Pages |
| `README.md` | This document |

`index.html` embeds the bank (`const BANK = [...]`) so the quiz works
from `file://` without a server. Editing `Questions.json` alone does
not change the application; import the file through the app, or copy its
contents into `const BANK`. Each bank question carries `domain` (1–4),
`objective` (official task statement, 1.1–4.3), `type`
(`single-choice` or `multi-select`), `options`, `answer`,
`explanation`, and `exam` (1–7, the packet it belongs to: 1 = Packet A, …, 7 = Packet G).
Imported questions have no `exam` field and are used in Custom Practice
only.

## Contributing

Corrections and new original questions are welcome. To suggest a
question, prepare it in the JSON format used by `Questions.json` and
open an issue or pull request. Please only contribute questions you
wrote yourself or have permission to use — questions from third-party
practice sites are the copyrighted content of their owners and must not
be copied into this repository. Linking to study resources is welcome;
copying their question banks is not.

## Support

This quiz is free and stays free. If it helped your exam preparation,
you can [buy me a coffee](https://trakteer.id/moonnite) ☕


## License

Copyright © 2026 moonnite. All rights reserved. The quiz is free to
use for personal study, but the questions, explanations, cheat sheets,
and code may not be copied, redistributed, or used commercially without
prior written permission. See [LICENSE](LICENSE) for details.

## Disclaimer

This is an independent study project. All questions are original study
questions aligned with the official CLF-C02 exam guide; they are not
AWS or third-party exam content. This project is not endorsed by
Amazon Web Services. AWS, Amazon Web Services, and related service
names are trademarks of Amazon.com, Inc. or its affiliates.
