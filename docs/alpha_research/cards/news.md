# Data card: news

*Facts about the data, for the ideation agent. Built from the code (`src/veyra/benzinga/news.py`, `src/veyra/benzinga/common.py`, `src/veyra/news/massive_news.py`, `src/veyra/links/news.py`, `src/veyra/news/jev.py`) and the clean tables on 2026-12-16.*

> **Licence.** Benzinga data is licensed for individual use. Ideas may use the fields below, and the text locally, but nothing may quote or reproduce headlines or article text in any output.

## General rules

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
- `tags`: a list of free-form tags. Empty for 57-87% of articles a year in 2012-2023.
- `tickers`, `n_tickers`: the symbols the article is about, as they were at publication.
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

`channels` is Benzinga's section taxonomy: 123 distinct labels in 2012-2023. An article can carry several. The largest, with approximate 2012-2023 article counts:

| Channel | Articles | Channel | Articles |
|---|---|---|---|
| news | 1.40M | m&a | 75k |
| analyst ratings | 503k | upgrades | 64k |
| earnings | 324k | initiation | 61k |
| price target | 291k | rumors | 59k |
| markets | 248k | management | 57k |
| trading ideas | 172k | options | 49k |
| movers | 156k | contracts | 49k |
| general | 153k | fda | 49k |
| guidance | 127k | reiteration | 42k |
| analyst color | 109k | dividends | 35k |
| downgrades | 75k | offerings | 32k |

Others include legal, buybacks, insider trades, short sellers, short ideas, long ideas, hedge funds, ipos, asset sales, financing, stock split, small cap, penny stocks, biotech, pre-market outlook, after-hours center, top stories, exclusives, previews, events.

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

## 7. Also available to this cluster

From the price card:
- daily returns, the overnight/intraday split, dollar volume;
- 2-digit SIC industry;
- point-in-time market cap, for scaling.

These may be used to condition news signals (e.g. the return on a news day versus a no-news day). An idea whose signal comes mainly from prices belongs in the price cluster.
