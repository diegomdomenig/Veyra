# Data card: news

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/benzinga/news.py`, `src/veyra/benzinga/common.py`, `src/veyra/news/massive_news.py`, `src/veyra/links/news.py`, `src/veyra/news/jev.py`) and the clean tables on 2026-12-16.*

> **Licence.** Benzinga data is licensed for individual use. Ideas may use the fields below, and the text locally, but nothing may quote or reproduce headlines or article text in any output.

## General rules

- **Decision time ([decision 1](../decisions.md)).** A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*. An article counts for *t* if it was public by 15:30 of *t* (`known` on or before *t*). Day *t*'s own prices come only from the 15:30 snapshot (see the [intraday card](intraday.md)): the open of *t* and the overnight return into it (`r_on[t]`) are usable, and so is the return from the close of *t*−1 to 15:30. Earlier sessions use full daily bars.
- **When an article becomes usable** (`known`): the first session a strategy deciding at 15:30 New York time can read it.
  - **Benzinga:** published before 15:30 ET on a session day → that session; otherwise the next session. Weekend and holiday articles roll to the next session. `known` is already a session date.
  - **Massive news:** the same rule, applied to `available_utc` (see section 3), not to the publication time. Its `known` is a **calendar** date and can fall on a weekend; roll it forward to the next session.
- **Use `known`, never the publication date.** An article published at 15:45 belongs to the next session.
- **Securities.** Tickers are mapped to our `security_id` point in time: the security that traded under that ticker on the New York publication date. A ticker reused by a new company never points back at the old one.
- **Research window.** 2012-2023. Data before 2012 may be used for lookbacks and base rates. Nothing from 2024 on may be used.
- **Universe.** Both sources cover all US tickers, so they already span the top 2,000; filter to universe members yourself.

## 1. Benzinga news: the article index

About 3.0 million articles from April 2009, written by Benzinga's own newsroom: stories, short briefs, analyst-action items, movers lists, market wraps.

**Table** `clean/benzinga/news.parquet`: one row per article (its latest version).

**Fields:**
- `id`: Benzinga's id, issued in order.
- `published`, `last_updated` (UTC), `known` (session).
- `title`, `teaser`: the headline and a short summary. Text; never quote it.
- `author`: the byline.
- `url`.
- `channels`: a list of Benzinga's section labels (see below).
- `tags`: a list of free-form tags. Empty for 57-87% of articles a year in 2012-2023 (72% overall). Their content is not described here; inspect before use.
- `tickers`, `n_tickers`: the symbols the article is about, as they were at publication. **The order does not mark the main subject.** In 2012-2023, 95% of multi-ticker articles list their tickers in alphabetical order (97% of two-ticker articles), so the first ticker is usually just the first alphabetically. Subject and bystanders can't be told apart from the list.
- `body_len`: characters of HTML body; 0 for headline-only items.
- `id_lag_days`: days from `published` until Benzinga's id sequence caught up with this article's id. Large values mean the article was inserted later with an earlier date. Over 7 days for under 0.3% of articles, nearly all in 2009-2011; essentially zero from 2012.

**Bodies** `clean/benzinga/news_body/<year>.parquet`: `id`, `body` (HTML as delivered). Strip tags with `veyra.benzinga.news.html_to_text`.

**Articles per year (approximate), and the share without a body:**

| Year | Articles | No body | One ticker | 3+ tickers |
|---|---|---|---|---|
| 2012 | 142k | 47% | 80% | 9% |
| 2013 | 126k | 28% | 79% | 9% |
| 2014 | 136k | 33% | 73% | 15% |
| 2015 | 135k | 43% | 72% | 10% |
| 2016 | 138k | 47% | 74% | 9% |
| 2017 | 108k | 57% | 78% | 10% |
| 2018 | 119k | 43% | 81% | 8% |
| 2019 | 127k | 28% | 76% | 8% |
| 2020 | 165k | 23% | 82% | 8% |
| 2021 | 220k | 20% | 81% | 10% |
| 2022 | 244k | 12% | 80% | 11% |
| 2023 | 259k | 13% | 80% | 9% |

Volume roughly doubles from 2019 to 2023. Counts are not comparable across years; normalise within a date or within a stock's own history.

**Time of day (New York, 2012-2023):**
- before 09:30 on a weekday: 39-47% a year;
- 09:30-15:30: 30-42%;
- 15:30-16:00: about 1.5-2% (these go to the next session);
- after 16:00: 15-22%;
- weekends: about 1%.

### Channels

`channels` is Benzinga's section taxonomy: **123 distinct labels in 2012-2023**, all stored in lower case exactly as below. An article can carry several. The full list, with 2012-2023 article counts. Brackets give the first and last year with an article where these are not 2012 and 2023; a label can still be near-empty in years between (see the next table). `m\u0026a` (10 articles, 2019) is an escaped spelling of `m&a`; merge it.

| Channel | Articles | Channel | Articles | Channel | Articles |
|---|---|---|---|---|---|
| `news` | 1.40M | `forex` | 21k | `emerging market etfs` | 2.6k |
| `analyst ratings` | 503k | `events` | 21k | `stock split` | 2.6k |
| `earnings` | 324k | `cannabis` (2014-2023) | 20k | `entertainment` (2022-2023) | 2.5k |
| `price target` | 291k | `health care` (2014-2023) | 20k | `social media` (2020-2023) | 2.4k |
| `markets` | 248k | `eurozone` (2013-2023) | 18k | `new etfs` | 2.2k |
| `trading ideas` | 172k | `ipos` | 16k | `startups` | 2.1k |
| `movers` | 156k | `etfs` | 16k | `success stories` | 1.9k |
| `general` | 153k | `technicals` | 16k | `personal finance` | 1.9k |
| `guidance` | 127k | `hedge funds` | 15k | `earnings beats` (2022-2023) | 1.9k |
| `analyst color` | 109k | `federal reserve` (2013-2023) | 14k | `crowdsourcing` | 1.7k |
| `downgrades` | 75k | `insider trades` | 13k | `entrepreneurship` | 1.7k |
| `m&a` | 75k | `hot` | 13k | `asia` (2022-2023) | 1.6k |
| `global` | 68k | `asset sales` | 13k | `sec` (2013-2023) | 1.4k |
| `upgrades` | 64k | `buybacks` | 13k | `currency etfs` | 1.4k |
| `tech` | 61k | `movers & shakers` | 13k | `psychology` | 1.3k |
| `initiation` | 61k | `after-hours center` | 13k | `wall street journal` (2012-2018) | 1.3k |
| `rumors` | 59k | `financing` | 13k | `psychedelics` (2021-2023) | 1.2k |
| `management` | 57k | `short sellers` | 12k | `market-moving exclusives` (2015-2023) | 1.2k |
| `media` | 53k | `government` (2018-2023) | 11k | `reit` (2014-2023) | 1.1k |
| `options` | 49k | `exclusives` (2014-2023) | 11k | `earnings misses` (2022-2023) | 1.1k |
| `contracts` | 49k | `cnbc` (2012-2018) | 11k | `mid cap` (2022-2023) | 1.1k |
| `fda` | 49k | `retail sales` | 11k | `gaming` (2022-2023) | 1.1k |
| `intraday update` | 48k | `interview` (2013-2023) | 8.1k | `fast money` (2012-2018) | 999 |
| `commodities` | 45k | `bonds` | 8.0k | `opinion` (2014-2023) | 940 |
| `futures` | 44k | `macro economic events` (2022-2023) | 7.2k | `small business` | 774 |
| `economics` | 43k | `regulations` (2018-2023) | 6.9k | `small cap analysis` | 692 |
| `reiteration` | 42k | `equities` (2023) | 6.8k | `treasuries` (2013-2023) | 522 |
| `biotech` | 39k | `sector etfs` | 6.6k | `space` (2021-2023) | 505 |
| `pre-market outlook` | 39k | `previews` | 6.6k | `reviews` | 469 |
| `politics` | 36k | `education` (2013-2023) | 6.1k | `sports betting` (2022-2023) | 459 |
| `dividends` | 35k | `fintech` (2014-2023) | 4.7k | `barron's` (2012-2018) | 459 |
| `offerings` | 32k | `broad u.s. equity etfs` | 4.5k | `termination` | 458 |
| `top stories` (2014-2023) | 32k | `specialty etfs` | 4.3k | `be your own boss` (2012-2018) | 341 |
| `long ideas` | 31k | `large cap` (2022-2023) | 4.1k | `financial advisors` | 279 |
| `legal` | 30k | `topics` | 3.6k | `esg` (2022-2023) | 212 |
| `penny stocks` (2019-2023) | 30k | `travel` | 3.5k | `binary options` (2014-2023) | 170 |
| `cryptocurrency` (2015-2023) | 29k | `jim cramer` (2012-2018) | 3.3k | `latin america` (2022-2023) | 130 |
| `small cap` | 27k | `sports` (2016-2023) | 3.1k | `insurance` (2018-2023) | 73 |
| `press releases` | 26k | `real estate` (2014-2023) | 3.1k | `mutual funds` (2018-2023) | 27 |
| `econ #s` | 23k | `emerging markets` (2013-2023) | 2.7k | `signals` (2016-2023) | 17 |
| `short ideas` | 22k | `restaurants` | 2.7k | `m\u0026a` (2019) | 10 |

**Channel use changes over time.** Examples, articles a year:

| Channel | 2012 | 2015 | 2018 | 2021 | 2023 |
|---|---|---|---|---|---|
| rumors | 4.3k | 6.5k | 6.0k | 4.0k | 1.1k |
| price target | 34.9k | 4.4k | 10.0k | 35.3k | 63.9k |
| analyst color | 17.7k | 14.6k | 5.7k | 4.3k | 4.2k |
| short sellers | 0.3k | 0.3k | 0.7k | 0.6k | 3.4k |
| small cap | 0.4k | 0.0k | 0.0k | 8.2k | 7.5k |
| penny stocks | none | none | none | 6.9k | 8.6k |
| press releases | 0.3k | 11.2k | 1.7k | 0.1k | 0.0k |
| hedge funds | 1.2k | 1.8k | 1.8k | 0.8k | 0.3k |

A channel's level, and some channels' existence, is an editorial choice that shifts. Measure channel flags relative to their own recent base rate, or within a date.

Analyst-channel articles are the source of the **Analyst actions** cluster, which has its own card. This cluster may use them as news (counts, attention, timing), but ideas built on parsed ratings and targets belong there.

## 2. Benzinga news: article-ticker links

**Table** `clean/benzinga/news_tickers.parquet`: one row per article × ticker, about 5.1M rows.

**Fields:** `id`, `ticker` (normalised: `BRK-B` → `BRK.B`), `security_id` (null if unmapped), `published`, `known`, `n_tickers` (tickers on the article).

- 92-98% of links map to a security each year. Exchange-prefixed symbols (`TSX:…`, crypto pairs) are never mapped; they are 1-5% of links from 2020. The rest of the unmapped links are symbols with no matching security on that date.
- A date up to 3 days outside a ticker's trading segment still maps (weekend news before a listing, a story the day after a delisting).

**Universe coverage** (share of member-months with at least one linked article):

| Years | Ranks 1-1,000 | Ranks 1,001-2,000 | Median articles a month (large / small half) |
|---|---|---|---|
| 2012-2019 | 85-90% | 64-71% | 3-5 / 1-2 |
| 2020-2023 | 92-94% | 78-80% | 6-7 / 3 |

So the small half often has no article in a month, and "no news" is the common state for it.

## 3. Massive news

A separate news API (Massive `/v2/reference/news`), aggregating several publishers.

**Tables:**
- `clean/news/massive_articles.parquet`: one row per article, about 850k. Fields: `id`, `published_utc`, `available_utc`, `known`, `known_published`, `publisher`, `author`, `title`, `description` (a short summary), `article_url`, `amp_url`, `image_url`, `keywords` (list, about 2 per article in 2021-2023), `tickers`, `n_tickers`, `insights`, `n_insights`.
- `clean/news/massive_article_tickers.parquet`: one row per article × tagged ticker, about 2.1M. Fields: `id`, `ticker`, `security_id`, `map_rule`, `published_utc`, `available_utc`, `known`, `n_tickers`, `sentiment`, `sentiment_reasoning`.

**Coverage is the binding constraint.**
- The archive is essentially **empty before 2021-04** (a few hundred articles in 2016-2020). Inside the research window it covers **only 2021-04 to 2023-12**, under three years. Mark every thesis on this source *short history*.
- About 133k articles in 2021 (from April), 212k in 2022, 222k in 2023.
- **Publishers in 2021-2023:** Zacks Investment Research (the largest, about 20-25k a quarter), GlobeNewswire (press releases, from 2021-Q3), The Motley Fool, Benzinga, MarketWatch, Seeking Alpha, Investing.com, and a few small ones (PennyStocks; Quartz and Invezz, which stop in 2022). Benzinga is one of the publishers, so its stories here overlap section 1.
- Universe coverage, share of member-months with an article: 2022-2023, about 98% of ranks 1-1,000 and 84-85% of ranks 1,001-2,000 (lower in 2021, a partial year).

**Timing.** `published_utc` is the only timestamp; there is no edit time. Massive loads news in **hourly batches**, so an article becomes visible at the end of its publication hour plus about 10 minutes. `available_utc` = publication hour + 1 hour + 10 minutes, and `known` applies the 15:30 rule to it. In effect, articles published after about 15:00 ET go to the next day. `known_published` applies the rule to the raw publication time, for comparison only; don't use it.

**`map_rule`:** `exact` (the ticker traded on the publication date), `pre` (the security listed within 7 days after), `stale` (the last holder of a symbol that stopped trading within 180 days). `pre` and `stale` are under 0.2% of rows in 2021-2023.

**Do not use `insights`, `sentiment` or `sentiment_reasoning`.** They are per-ticker LLM sentiment that **start on 2024-07-02** and were never back-filled. They are null for every article in the research window.

## 4. Not available this round: LLM news scores (Jev)

The old library had language-model reads of Benzinga articles (sentiment, surprise, materiality, category, novelty, next-day direction) in `data/research/news_jev/`. They cover only the **old top-1,000 universe and 2012-2021**, and scoring the new names is deferred. **They are not available for this round.** Ideas that need an LLM to read articles may be listed only under "Open questions and data we lack".

## 5. Derived links (owned by another cluster)

`clean/links/edges_news_bz.parquet` and `edges_news_massive.parquet` hold ready-made news co-mention edges: two securities linked by articles tagging both (articles with 2-5 tickers, weight 1/(n−1) per pair, rolling 12 months, rebuilt each month end, known from the next session; fields include `n_articles` and `pmi`). They belong to the **Company links** cluster. Co-mention ideas built directly from `news_tickers` are fine here; say how the graph is formed point in time.

## 6. Caveats

- **Latest version only.** Each Benzinga row is the article's latest version: title, channels and tickers may include edits made after publication. `last_updated` is more than an hour after `published` for about 1-2% of articles a year in 2012-2016 and 2021-2023, and under 0.2% in 2017-2020. For Massive there is no edit time at all.
- **Headline-only items.** Before 2019, 28-57% of Benzinga articles a year have no body, so body-based features are uneven early. 2017 is the thinnest (median body length 0).
- **Bylines change meaning.** `author` takes 3-10 distinct values a year in 2012-2017 (house bylines) and 75-370 from 2018. Don't build author-level track records before 2018.
- **Lists and round-ups.** Articles with many tickers (movers lists, sector wraps) say little about any one stock. Weight by 1/`n_tickers` or keep single-ticker articles where it matters.
- **Duplicates.** The same event often appears in several Benzinga items (a brief, an update, a wrap) and across Massive publishers. Count events, not rows, where it matters.
- **Text features.** Any dictionary or model run on the text must itself be point in time: a word list or classifier fitted on later data leaks.
  - **The only Loughran-McDonald file on disk is the 1993-2025 master dictionary** (`data/raw/sec/text/lm/LM_MasterDictionary_1993-2025.csv.gz`, used by `veyra.sec.text`). It is built on filings through 2025, so its lists may include words chosen with later data. An idea that needs the 2011 lists must say so; they would have to be fetched.
- **Massive sentiment.** See section 3: null throughout 2012-2023.

## 7. Also available to this cluster

From the price card:
- daily returns, the overnight/intraday split, dollar volume;
- day *t*'s 15:30 snapshot: the open of *t*, the overnight return `r_on[t]`, the return from the close of *t*−1 to 15:30 and partial-session volume ([intraday card](intraday.md)). A news-day move on *t* can be measured up to 15:30; the close of *t* can't be used for *t*'s score;
- 2-digit SIC industry;
- point-in-time market cap, for scaling.

These may be used to condition news signals (e.g. the return on a news day versus a no-news day). An idea whose signal comes mainly from prices belongs in the price cluster.

## 8. Open questions

- **Article time against the 15:30 price.** An article known on *t* may have been published after part of the move to 15:30. Minute bars allow the move to be split at the publication time, but only for Benzinga (Massive has only the hourly batch time).
- **What `tags` hold** when present (28% of 2012-2023 articles) is not documented.
- **First versions.** Only the latest version of each article is kept; there is no edit log beyond `last_updated`.
