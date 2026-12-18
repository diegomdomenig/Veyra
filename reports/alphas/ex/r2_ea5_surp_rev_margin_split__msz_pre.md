# r2_ea5_surp_rev_margin_split__msz_pre

EA5 margin part in percent, own-scaled (msz alone, all releases with its own scale), held from 42 sessions after the release until the next release's first session (at most 125).

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.50 / -0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 14% / 13% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.73 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / -0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.67 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.28 | -0.04 |
| residual Sharpe after momentum and reversal | 0.52 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.65 |
| rank IC x 100 | 0.08 | 0.11 |
| IC t-stat | 1.73 | 2.05 |
| P&L t-stat, gross, unsmoothed | -0.85 | -0.13 |
| Sharpe, gross, best-net half-life | 0.55 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.22 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.52** | 0.13 | -0.03 | 0.21 |
| unsmoothed (h0) | -0.28 | -0.25 | 0.06 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.04 | 0.05 | 0.02 | -0.03 | 0.41 | 0.09 | 0.19 | 0.10 | -0.25 | -0.21 | -0.16 | -0.15 | 0.12 | 0.22 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.06 | -0.28 | -4.20% | 2.88% | 22.9% |
| 2 | -0.63 | -0.06 | -2.18% | 1.76% | 14.0% |
| 5 | -0.43 | 0.14 | -0.99% | 1.10% | 8.7% |
| 10 | -0.31 | 0.28 | -0.47% | 0.69% | 5.5% |
| 20 | -0.11 | 0.43 | -0.14% | 0.48% | 3.8% |
| 40 | 0.06 | 0.52 | 0.08% | 0.37% | 2.9% |
| 60 | 0.13 | 0.55 | 0.17% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.10 | 0.09 | 0.08 | 0.09 | 0.09 | 0.07 | 0.04 | 0.06 | 0.08 | 0.09 | 0.07 | 0.06 | 0.08 | 0.10 | 0.09 | 0.11 | 0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.08 | -0.95 | -1.20 | -1.25 | -1.72 | -0.95 | -1.20 |
| 2014 | 0.04 | 0.28 | -0.30 | 0.45 | -0.66 | 0.28 | -0.30 |
| 2015 | 0.22 | 0.53 | 0.07 | 0.09 | -0.76 | 0.53 | 0.07 |
| 2016 | 0.06 | -0.59 | -1.07 | 0.37 | -0.53 | -0.59 | -1.07 |
| 2017 | 0.08 | 1.08 | 0.56 | -0.12 | -0.92 | 1.08 | 0.56 |
| 2018 | 0.03 | 1.05 | 0.57 | -0.92 | -1.91 | 1.05 | 0.57 |
| 2019 | -0.17 | 0.24 | -0.22 | -0.07 | -0.91 | 0.24 | -0.22 |
| 2020 | 0.23 | 1.56 | 1.13 | -1.14 | -1.79 | 1.56 | 1.13 |
| 2021 | 0.24 | 2.59 | 2.06 | 0.08 | -0.86 | 2.59 | 2.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -29% of the gross P&L (14% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.63% against 0.71%).
- Against the market: long side 0.92% a year (Sharpe 0.64), short side -0.22% (Sharpe -0.15; positive = its names lagged the market); long share 131%. Raw: long 6.87%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.22% | 0.29 | 0.25 |
| mid | 70% | 0.50% | 0.49 | 0.28 |
| high | -2% | -0.01% | -0.02 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADBE@2004-01-02 | ADBE | 0.096% | 13.6% | 2103 |
| CONN@2004-01-02 | CONN | -0.096% | -13.5% | 1660 |
| ALOG@2004-01-02 |  | 0.094% | 13.2% | 1221 |
| VRNT@2004-01-02 | VRNT | -0.066% | -9.3% | 2103 |
| PKE@2004-01-02 | PKE | -0.056% | -7.9% | 25 |
| SNX@2004-01-02 | SNX | -0.052% | -7.3% | 2094 |
| CPE@2004-01-02 | CPE | 0.047% | 6.7% | 1300 |
| STMP@2004-01-02 |  | 0.044% | 6.2% | 2036 |
| EBIX@2004-01-02 | EBIX | 0.040% | 5.7% | 2071 |
| IIVI@2004-01-02 | IIVI | 0.040% | 5.6% | 2078 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-06 | CONN@2004-01-02 | CONN | 0.05596 | -11.9% | -0.6647% | -9.4% |  |
| 2013-09-05 | CONN@2004-01-02 | CONN | 0.05403 | -11.6% | -0.6289% | -8.9% |  |
| 2013-09-04 | VRNT@2004-01-02 | VRNT | -0.08036 | 7.5% | -0.6009% | -8.5% |  |
| 2013-09-18 | ADBE@2004-01-02 | ADBE | 0.05920 | 9.2% | 0.5460% | 7.7% |  |
| 2013-08-27 | ESL@2004-01-02 | ESL | -0.16736 | -2.7% | 0.4506% | 6.4% |  |
| 2013-08-30 | ESL@2004-01-02 | ESL | -0.08179 | -4.9% | 0.3978% | 5.6% |  |
| 2013-09-04 | PKE@2004-01-02 | PKE | -0.08074 | 4.7% | -0.3755% | -5.3% |  |
| 2013-09-11 | SNX@2004-01-02 | SNX | -0.01865 | 20.1% | -0.3740% | -5.3% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.00859 | 43.1% | 0.3700% | 5.2% |  |
| 2013-09-10 | ALOG@2004-01-02 | ALOG | 0.07548 | 4.5% | 0.3427% | 4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.28

- Top 1% of name-days: 154% of the gross P&L (28% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.33 (return a year -1.26% against -1.11%).
- Against the market: long side -0.64% a year (Sharpe -0.18), short side -0.57% (Sharpe -0.16; positive = its names lagged the market); long share 53%. Raw: long 5.32%, short -6.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | -0.15% | -0.06 | 0.25 |
| mid | -121% | 1.34% | 0.53 | 0.26 |
| high | 208% | -2.31% | -0.96 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HIBB@2004-01-02 | HIBB | -0.308% | 27.7% | 612 |
| NNBR@2004-02-06 | NNBR | 0.251% | -22.6% | 408 |
| PLCE@2004-01-02 | PLCE | 0.244% | -22.0% | 456 |
| SAIC@2013-09-30 | SAIC | 0.205% | -18.5% | 550 |
| GME@2004-01-02 | GME | -0.203% | 18.3% | 502 |
| WSM@2004-01-02 | WSM | 0.202% | -18.2% | 652 |
| VRNT@2004-01-02 | VRNT | -0.196% | 17.7% | 666 |
| DXPE@2004-01-02 | DXPE | -0.184% | 16.6% | 563 |
| SONC@2004-01-02 |  | 0.182% | -16.4% | 425 |
| DRI@2004-01-02 | DRI | -0.182% | 16.4% | 505 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-09-11 | SNX@2004-01-02 | SNX | -0.08714 | 20.1% | -1.7476% | 15.8% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.02275 | 76.6% | -1.7423% | 15.7% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.03492 | -43.5% | -1.5179% | 13.7% |  |
| 2020-03-18 | HIBB@2004-01-02 | HIBB | 0.04577 | -29.7% | -1.3582% | 12.3% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.02082 | 60.2% | 1.2536% | -11.3% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.02905 | 43.1% | 1.2511% | -11.3% |  |
| 2019-12-06 | BLI@2004-01-02 | BIG | 0.03372 | 31.6% | 1.0648% | -9.6% |  |
| 2020-09-01 | DOCU@2018-04-27 | DOCU | -0.05051 | 20.5% | -1.0374% | 9.4% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | -0.02549 | -39.9% | 1.0170% | -9.2% |  |
| 2020-03-16 | PLAY@2014-10-10 | PLAY | -0.02222 | -45.7% | 1.0162% | -9.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.09 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **40,364**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
