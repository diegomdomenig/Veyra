# Press-release wires: cost and point-in-time history (desk research, 2026-12-13)

**Question:** can we get timestamped press-release wire history for 2012-2019 as an individual researcher, and what does it cost? The motivation is that Benzinga articles come after most of the move (see `jev_news.md`).

The research was web-only: no sign-ups and no vendor contact. Several wire sites block automated fetching, so the items marked unverified rest on search snippets.

## Summary

| source | wire releases | history from | timestamp | price | individual licence |
|---|---|---|---|---|---|
| PR Newswire website | own releases, full text | pages from 2012 or earlier; monthly sitemaps from Apr 2014 | minute, ET, printed on the page | free | **no for automated use**: terms forbid robots, scraping and database storage |
| Business Wire website | own releases | archived pages from 2012 | minute (`datetime` in the markup, UTC) | free | terms unreadable (403); blocks bots |
| GlobeNewswire website | own releases | archived pages from 2012 | minute (timezone not stated) | free | owner's customer terms forbid bots |
| Internet Archive copies of the three | copies, patchy | 2012 | the release minute printed on the page | free | grey area: the copy keeps the wires' terms |
| SEC EDGAR 8-K exhibit 99.1 | earnings releases and some others (not all releases are filed) | 1990s | acceptance to the second; minutes to hours **after** the wire | free | yes |
| Benzinga Press Releases API | Accesswire, Business Wire, GlobeNewswire, PR Newswire, Newsfile | not stated | `created` to the second; wire time vs ingest time unverified | quote only | depends on the Benzinga licence |
| Massive ticker news | GlobeNewswire among publishers | 2016, sparse until Apr 2021 | publisher time | existing plan | yes |
| Intrinio US Press Releases | "all major newswires" | about 2016 | unspecified | enterprise quote | unverified |
| FlashAlert (AWS Data Exchange) | PR Newswire, Business Wire, GlobeNewswire, Accesswire | Dec 2019 | published plus processed, ET | $4,950 a year | not seen |
| RavenPack, LSEG MRN, Dow Jones DNA, Bloomberg EDF | yes; coverage varies | 2000-2003 (LSEG's wire catalogue: 2017) | millisecond | quote only | institutional or academic (RavenPack via WRDS) |
| Tiingo, Finnhub, FMP, EODHD, NewsAPI and others | mostly editorial | mostly 2021 or later | various | various | not useful for 2012-2019 |

## Reading

1. **No affordable, licensed, point-in-time wire archive covers 2012-2019 for an individual.**
   - The true point-in-time archives (RavenPack, LSEG, Dow Jones, Bloomberg) are institutional and quote-only. RavenPack is reachable through WRDS with an academic affiliation.
   - The vendors that do sell to individuals start in 2016 (Intrinio) or 2019 (FlashAlert).
2. **The wires' own pages carry the release minute for free, but their terms forbid automated collection.**
   - PR Newswire's terms are explicit. Business Wire's and GlobeNewswire's terms could not be read and both block bots.
   - Using them at scale would need written permission from each wire.
3. **The Benzinga press-release API is the cheapest licensed route worth asking about.** It is the same news endpoint with `author` set to the wire. Two questions for Benzinga: how far back the wire items go, and whether `created` is the wire's distribution time.
4. **Free and licensed today: EDGAR.**
   - The 8-K test (`jev_news.md`) uses the acceptance time, which is later than the wire for earnings.
   - We could measure the gap on a small, manually checked sample of release pages: under the terms' one-copy personal-use allowance, not automated.

## Practical options

| option | cost | coverage | what it needs |
|---|---|---|---|
| A. EDGAR only (in progress) | free | 2012 onward | nothing new; misses releases that are not filed, and the acceptance time is late for earnings |
| B. Benzinga press-release history | quote | unknown | ask Benzinga about the start year and timestamp semantics under the current licence |
| C. Institutional archive | RavenPack via WRDS, or quotes | 2000 onward | an academic or employer affiliation |
| D. Recent-only vendor | FlashAlert $4,950 a year (from Dec 2019), Intrinio enterprise (about 2016) | 2016-2019 or later | forward testing only; the 2022+ holdout stays sealed |

Full agent notes with source URLs are in this session's transcript. Key URLs:
- PR Newswire terms: https://www.prnewswire.com/terms-of-use/
- Benzinga press-release API: https://docs.benzinga.com/api-reference/news-api/press-releases/get-press-releases
- FlashAlert: https://aws.amazon.com/marketplace/pp/prodview-ulhxfhiyyde32
- RavenPack on WRDS: https://wrds-www.wharton.upenn.edu/pages/about/data-vendors/ravenpack/
- Massive news coverage: https://massive.com/knowledge-base/article/how-far-back-does-massives-news-and-sentiment-data-go
- Intrinio: https://intrinio.com/products/us-press-releases
- LSEG press-release wires: https://www.lseg.com/en/data-catalogue/news/announcements-and-disclosures/press-release-wires
