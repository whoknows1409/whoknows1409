<p><picture>
  <source media="(max-width: 600px), (min-width: 768px) and (max-width: 1011px)" srcset="assets/blank.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-wide-dark.svg">
  <img alt="Omkar Bhoir. I build complete products, and the checks that keep them honest. Software engineering, AI/ML and systems, based in Mumbai, India. A map shows the six projects below across interface, backend, data, AI/ML, systems and testing." src="assets/hero-wide-light.svg" width="100%">
</picture><picture>
  <source media="(min-width: 601px) and (max-width: 767px), (min-width: 1012px)" srcset="assets/blank.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-narrow-dark.svg">
  <img alt="" src="assets/hero-narrow-light.svg" width="100%">
</picture></p>

I take ideas all the way to products people can use, then check them instead of hoping they work. My work runs from a deployed finance platform to customer analytics and distributed systems.

<br>

## Selected work

### `01` FinSync

**Spending, markets and practice trading in one app.**

<p><a href="https://finsync-w6ce.onrender.com"><picture>
  <source media="(max-width: 600px), (min-width: 768px) and (max-width: 1011px)" srcset="assets/blank.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/finsync-dark.webp">
  <img alt="FinSync screens: paper-trading holdings with live NSE prices and profit and loss, a one-month TCS price chart, and the dashboard's financial summary." src="assets/finsync-light.webp" width="100%">
</picture><picture>
  <source media="(min-width: 601px) and (max-width: 767px), (min-width: 1012px)" srcset="assets/blank.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/finsync-m-dark.webp">
  <img alt="" src="assets/finsync-m-light.webp" width="100%">
</picture></a></p>

A deployed finance platform with budgets, goals, live NSE data, a ₹10,000 paper-trading account and a Gemini assistant.

- **Real order engine:** limit orders, a per-account lock against double-spending, FIFO profit and loss
- **Grounded assistant:** answers from your own transactions, budgets and goals
- **Tested:** unit tests on trading logic, integration tests against a throwaway database

`Next.js` `Express` `MongoDB` `Gemini API` `Jest`

**[Open the live app ↗](https://finsync-w6ce.onrender.com)** · [Source](https://github.com/whoknows1409/FinSync) · [Test&nbsp;suite&nbsp;↓](#user-content-03-finsync-qa-suite)<br><sub>Free hosting: the first visit can take a minute.</sub>

<details>
<summary>Architecture</summary>
<br>
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/finsync-arch-dark.svg">
  <img alt="FinSync architecture: a Next.js 14 web app calls an Express 5 API over REST with JWT. The API, which also runs scheduled jobs, uses MongoDB Atlas, Gemini for the assistant, and Yahoo Finance and NSE for market data." src="assets/finsync-arch-light.svg" width="480">
</picture>
</details>

<br>

### `02` Kya Hua?

**Live cricket, explained for the friend on the couch.**

<p><a href="https://kya-hua-alpha.vercel.app"><picture>
  <source media="(max-width: 600px), (min-width: 768px) and (max-width: 1011px)" srcset="assets/blank.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/kyahua-dark.webp">
  <img alt="Kya Hua? screens: choosing a language, the live scoreboard with India's chance of winning, a big moment explained in Hindi, and the full-time result." src="assets/kyahua-light.webp" width="100%">
</picture><picture>
  <source media="(min-width: 601px) and (max-width: 767px), (min-width: 1012px)" srcset="assets/blank.svg">
  <source media="(prefers-color-scheme: dark)" srcset="assets/kyahua-m-dark.webp">
  <img alt="" src="assets/kyahua-m-light.webp" width="100%">
</picture></a></p>

Tells the occasional fan what just happened and why it matters, in English, Hindi, Marathi or Hinglish.

- **Code decides the facts:** a win-chance model (AUC 0.924 on unseen chases); Gemini only writes the words
- **No spoilers, by construction:** the model never sees past the current ball
- **Checked before it ships:** every number in a card must match its facts

`Gemini API` `scikit-learn` `Next.js` `Python` `Playwright`

**[Try the 2024 T20 World Cup final ↗](https://kya-hua-alpha.vercel.app)** · [Source](https://github.com/whoknows1409/kya-hua)

<br>

### `03` FinSync QA Suite

**How I'd test an AI finance assistant before trusting it.**

LLM evals for jailbreaks, data leaks and prompt injection, with a CI gate that fails if safety drops below 100%. Nine kinds of bug are injected on purpose to prove the suite catches them.

`pytest` `DeepEval` `Playwright` · [Source](https://github.com/whoknows1409/finsync-qa-suite)

### `04` Customer Segmentation

**Which customers drive the business, and which are slipping away.**

RFM scoring and cohort retention in SQL on a year of real online-retail orders, with K-Means clusters checked against the rule-based segments. 16% of customers bring in 64% of revenue.

`SQL` `DuckDB` `pandas` `scikit-learn` · [Source](https://github.com/whoknows1409/customer-segmentation-rfm)

### `05` SPAZE

**Files that decrypt only while you are at your desk.**

An ESP32 badge unlocks AES-256-GCM keys into a RAM-only vault. Walk away and it re-encrypts.

`Python` `FastAPI` `ESP32` · [Source](https://github.com/whoknows1409/SPAZE_MajorProject)

### `06` Auctra

**Real-time auctions on distributed-systems foundations.**

WebSocket bidding across Java RMI nodes, with Lamport clocks, leader election and two-phase commit.

`Java` `Spring Boot` `WebSockets` · [Source](https://github.com/whoknows1409/Auctra)

<br>

## Toolbox

<sub>Numbers point to the projects above, and to the map at the top.</sub>

**Interface** · Next.js, React, Tailwind CSS &nbsp;`01` `02` `05` `06`

**Backend** · Express, FastAPI, Spring Boot, WebSockets &nbsp;`01` `02` `03` `05` `06`

**Data** · MongoDB, PostgreSQL, Redis, SQLite, DuckDB, pandas &nbsp;`01` `02` `03` `04` `05` `06`

**AI / ML** · Gemini API, LLM evaluation, scikit-learn &nbsp;`01` `02` `03` `04`

**Systems** · Linux, ESP32 and BLE, Java RMI, Docker &nbsp;`05` `06`

**Testing** · Jest, pytest, Playwright, DeepEval, CI &nbsp;`01` `02` `03` `05`

<sub>Languages: TypeScript, Python, Java, C, C++, SQL</sub>

<br>

**Say hello** · [bhoiromkar1409@gmail.com](mailto:bhoiromkar1409@gmail.com) · [LinkedIn](https://www.linkedin.com/in/omkar-bhoir-68887b297/)
