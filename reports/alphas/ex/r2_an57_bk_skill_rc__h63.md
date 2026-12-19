# r2_an57_bk_skill_rc__h63

As main with the skill measured over k'+1 .. k'+63.

Family AN, catalogue idea AN57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.45 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 14% / 52% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0018 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.23% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.48 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.47 | 0.40 |
| residual Sharpe after momentum and reversal | 0.50 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.58 |
| rank IC x 100 | 0.05 | 0.09 |
| IC t-stat | 1.04 | 1.96 |
| P&L t-stat, gross, unsmoothed | 1.56 | 1.36 |
| Sharpe, gross, best-net half-life | 0.43 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.50** | 0.11 | -0.08 | 0.05 |
| unsmoothed (h0) | 0.47 | 0.50 | 0.11 | -0.08 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.04 | 0.08 | 0.04 | -0.01 | -0.08 | 0.36 | -0.06 | 0.12 | -0.00 | -0.18 | -0.16 | -0.14 | -0.11 | 0.12 | 0.18 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.26 | 0.47 | -0.71% | 1.73% | 13.7% |
| 2 | -0.18 | 0.39 | -0.47% | 1.22% | 9.7% |
| 5 | -0.13 | 0.37 | -0.32% | 0.98% | 7.8% |
| 10 | -0.09 | 0.38 | -0.20% | 0.79% | 6.2% |
| 20 | -0.06 | 0.37 | -0.12% | 0.61% | 4.8% |
| 40 | -0.00 | 0.41 | -0.00% | 0.47% | 3.7% |
| 60 | 0.04 | 0.43 | 0.06% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.06 | 0.03 | 0.03 | 0.06 | 0.05 | 0.06 | 0.08 | 0.08 | 0.09 | 0.08 | 0.09 | 0.09 | 0.07 | 0.07 | 0.07 | 0.06 | 0.06 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 0.84 | 0.02 | 0.84 | 0.02 | 0.27 | -0.13 |
| 2013 | 0.10 | 2.31 | 1.38 | 2.31 | 1.38 | 0.88 | 0.40 |
| 2014 | -0.02 | 1.02 | 0.21 | 1.02 | 0.21 | 1.95 | 1.48 |
| 2015 | 0.14 | 1.84 | 0.97 | 1.84 | 0.97 | 1.74 | 1.30 |
| 2016 | 0.02 | -0.32 | -1.21 | -0.32 | -1.21 | -1.63 | -2.02 |
| 2017 | 0.03 | 0.90 | 0.06 | 0.90 | 0.06 | 1.69 | 1.27 |
| 2018 | -0.13 | -0.28 | -1.05 | -0.28 | -1.05 | 0.10 | -0.37 |
| 2019 | 0.05 | -0.28 | -0.95 | -0.28 | -0.95 | 0.40 | -0.04 |
| 2020 | -0.06 | -0.90 | -1.42 | -0.90 | -1.42 | -1.94 | -2.28 |
| 2021 | 0.31 | 0.91 | 0.31 | 0.91 | 0.31 | 1.88 | 1.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: -13% of the gross P&L (14% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.19% against 1.27%).
- Against the market: long side 1.02% a year (Sharpe 0.48), short side 0.24% (Sharpe 0.10; positive = its names lagged the market); long share 81%. Raw: long 8.90%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.39% | 0.30 | 0.16 |
| mid | 43% | 0.54% | 0.33 | 0.30 |
| high | 27% | 0.34% | 0.17 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.181% | 14.3% | 163 |
| APA@2004-01-02 | APA | -0.123% | -9.7% | 960 |
| BCEI@2011-12-15 | BCEI | 0.117% | 9.2% | 360 |
| AMD@2004-01-02 | AMD | 0.108% | 8.5% | 713 |
| ADNT@2016-10-31 | ADNT | 0.101% | 8.0% | 361 |
| SEDG@2015-03-26 | SEDG | -0.100% | -7.9% | 661 |
| SPR@2006-11-21 | SPR | 0.098% | 7.7% | 806 |
| ACIA@2016-05-13 |  | 0.095% | 7.5% | 350 |
| EAT@2004-01-02 | EAT | 0.094% | 7.4% | 899 |
| ARIA@2004-01-02 | ARIA | 0.089% | 7.0% | 207 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01220 | -92.8% | 1.1317% | 8.9% | yes |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00481 | 130.4% | -0.6279% | -5.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.01120 | 51.2% | -0.5738% | -4.5% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01052 | 54.5% | -0.5731% | -4.5% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00972 | -55.8% | -0.5419% | -4.3% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00764 | 70.0% | 0.5352% | 4.2% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.01052 | 45.5% | 0.4790% | 3.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00878 | -51.9% | 0.4551% | 3.6% |  |
| 2019-07-09 | ACIA@2016-05-13 | ACIA | 0.01265 | 35.1% | 0.4436% | 3.5% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00772 | -55.0% | 0.4246% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.01 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **93,403**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
