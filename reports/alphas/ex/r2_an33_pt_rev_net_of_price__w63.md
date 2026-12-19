# r2_an33_pt_rev_net_of_price__w63

As main over the last 63 sessions.

Family AN, catalogue idea AN33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.98 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.97 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 33% / 55% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.94 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.03 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.70 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.31 |
| annual return, net of 5 bps | 2.99% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.24% / 1.78% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.94 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.87 | 0.87 |
| residual Sharpe after momentum and reversal | 0.98 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.97 |
| rank IC x 100 | 0.05 | 0.08 |
| IC t-stat | 0.94 | 1.30 |
| P&L t-stat, gross, unsmoothed | 3.03 | 2.60 |
| Sharpe, gross, best-net half-life | 0.95 | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 | 0.77 |
| best-net half-life | 5 | 10 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.95 | **0.98** | -0.14 | 0.05 | 0.02 |
| unsmoothed (h0) | 0.87 | 0.86 | -0.14 | 0.10 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.13 | 0.03 | -0.02 | 0.01 | 0.01 | -0.13 | -0.05 | -0.05 | -0.11 | 0.02 | 0.10 | 0.05 | 0.04 | -0.06 | 0.04 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.53 | 0.87 | 2.44% | 1.30% | 10.3% |
| 2 | 0.62 | 0.89 | 2.80% | 0.94% | 7.5% |
| 5 | 0.70 | 0.95 | 2.99% | 0.79% | 6.3% |
| 10 | 0.70 | 0.94 | 2.72% | 0.68% | 5.4% |
| 20 | 0.60 | 0.84 | 2.00% | 0.57% | 4.5% |
| 40 | 0.46 | 0.70 | 1.38% | 0.47% | 3.7% |
| 60 | 0.35 | 0.58 | 0.99% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.04 | 0.05 | 0.04 | 0.05 | 0.05 | 0.04 | 0.02 | 0.03 | 0.02 | 0.01 | 0.02 | 0.02 | 0.03 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.35 | 1.01 | 1.30 | 0.83 | 1.35 | 1.01 |
| 2013 | 0.06 | -1.25 | -1.80 | -0.98 | -1.78 | -1.25 | -1.80 |
| 2014 | 0.01 | 0.62 | 0.31 | 1.31 | 0.88 | 0.62 | 0.31 |
| 2015 | 0.12 | 1.06 | 0.74 | 1.27 | 0.84 | 1.06 | 0.74 |
| 2016 | -0.04 | -0.31 | -0.58 | -0.42 | -0.77 | -0.31 | -0.58 |
| 2017 | 0.02 | 2.14 | 2.01 | 1.36 | 1.15 | 2.14 | 2.01 |
| 2018 | 0.07 | 2.56 | 2.31 | 1.92 | 1.53 | 2.56 | 2.31 |
| 2019 | 0.22 | 0.10 | -0.27 | 0.13 | -0.39 | 0.10 | -0.27 |
| 2020 | -0.09 | 0.21 | -0.18 | 1.39 | 0.88 | 0.21 | -0.18 |
| 2021 | 0.04 | 0.81 | 0.44 | 1.26 | 0.77 | 0.81 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.95

- Top 1% of name-days: 98% of the gross P&L (33% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 3.56% against 4.03%).
- Against the market: long side 2.24% a year (Sharpe 0.54), short side 1.78% (Sharpe 0.52; positive = its names lagged the market); long share 56%. Raw: long 10.12%, short -6.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.65% | 0.64 | 0.18 |
| mid | 15% | 0.61% | 0.24 | 0.32 |
| high | 44% | 1.78% | 0.58 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.796% | 19.7% | 2517 |
| ZYNE@2015-08-05 | ZYNE | 0.540% | 13.4% | 444 |
| FOSL@2004-01-02 | FOSL | 0.397% | 9.9% | 1848 |
| NKTR@2004-01-02 | NKTR | 0.384% | 9.5% | 2226 |
| SOLR@2008-07-24 |  | 0.278% | 6.9% | 422 |
| TGTX@2013-05-30 | TGTX | 0.271% | 6.7% | 1013 |
| SM@2004-01-02 | SM | -0.252% | -6.3% | 2307 |
| AVII@2004-01-02 | SRPT | -0.232% | -5.7% | 2318 |
| GM@2010-11-18 | GM | 0.179% | 4.4% | 2517 |
| OMER@2009-10-08 | OMER | -0.162% | -4.0% | 1161 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.12390 | 51.7% | 6.4064% | 15.9% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.06119 | 52.5% | 3.2125% | 8.0% |  |
| 2017-08-09 | OMER@2009-10-08 | OMER | -0.14370 | 14.6% | -2.1039% | -5.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.02051 | 87.7% | 1.7994% | 4.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01573 | -92.8% | 1.4592% | 3.6% | yes |
| 2017-10-27 | LJPC@2004-01-02 | LJPC | -0.18967 | 7.4% | -1.4079% | -3.5% |  |
| 2017-08-15 | OMER@2009-10-08 | OMER | -0.15693 | -8.5% | 1.3327% | 3.3% |  |
| 2017-09-22 | LJPC@2004-01-02 | LJPC | -0.18782 | 5.8% | -1.0951% | -2.7% |  |
| 2017-09-20 | LJPC@2004-01-02 | LJPC | -0.22178 | 4.8% | -1.0618% | -2.6% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.01574 | 67.1% | 1.0566% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 78% of the gross P&L (23% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 3.58% against 3.99%).
- Against the market: long side 2.50% a year (Sharpe 0.52), short side 1.48% (Sharpe 0.40; positive = its names lagged the market); long share 63%. Raw: long 10.09%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.87% | 0.30 | 0.17 |
| mid | 8% | 0.30% | 0.10 | 0.32 |
| high | 71% | 2.82% | 0.76 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | 0.962% | 24.1% | 1509 |
| ZYNE@2015-08-05 | ZYNE | 0.546% | 13.7% | 177 |
| OMER@2009-10-08 | OMER | -0.464% | -11.6% | 319 |
| NKTR@2004-01-02 | NKTR | 0.442% | 11.1% | 882 |
| LJPC@2004-01-02 | LJPC | -0.374% | -9.4% | 48 |
| FOSL@2004-01-02 | FOSL | 0.289% | 7.2% | 472 |
| SOLR@2008-07-24 |  | 0.256% | 6.4% | 192 |
| AVII@2004-01-02 | SRPT | -0.221% | -5.6% | 1422 |
| TGTX@2013-05-30 | TGTX | 0.209% | 5.2% | 524 |
| MTH@2004-01-02 | MTH | -0.180% | -4.5% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.16858 | 51.7% | 8.7167% | 21.9% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | 0.22776 | 21.2% | 4.8312% | 12.1% |  |
| 2017-08-09 | OMER@2009-10-08 | OMER | -0.29639 | 14.6% | -4.3394% | -10.9% |  |
| 2017-08-10 | OMER@2009-10-08 | OMER | -0.29823 | -5.4% | 1.6049% | 4.0% |  |
| 2017-10-27 | LJPC@2004-01-02 | LJPC | -0.21507 | 7.4% | -1.5963% | -4.0% |  |
| 2017-11-02 | BKHM@2004-09-20 | OCLR | 0.05142 | -25.7% | -1.3208% | -3.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01419 | -92.8% | 1.3165% | 3.3% | yes |
| 2017-07-28 | DRQ@2004-01-02 | DRQ | 0.10744 | -11.7% | -1.2541% | -3.1% |  |
| 2017-11-10 | FOSL@2004-01-02 | FOSL | 0.07588 | 16.2% | 1.2290% | 3.1% |  |
| 2017-10-03 | ZYNE@2015-08-05 | ZYNE | 0.09686 | 12.5% | 1.2149% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.01 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **91,709**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
