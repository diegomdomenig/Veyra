# r2_an34_pt_against_price__ctrl_with_mkt

Contrast: as ctrl_with (targets moved with the price), market + style.

Family AN, catalogue idea AN34; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 26% / 37% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.50 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0071 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 2.68% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.52% / 0.89% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 97% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.92.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.36 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.08 |
| residual Sharpe after momentum and reversal | 0.27 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.39 |
| rank IC x 100 | 0.24 | 0.32 |
| IC t-stat | 2.50 | 2.53 |
| P&L t-stat, gross, unsmoothed | 0.82 | 0.27 |
| Sharpe, gross, best-net half-life | 0.52 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.52 | **0.27** | 0.97 | -0.04 | 0.75 |
| unsmoothed (h0) | 0.25 | 0.05 | 0.80 | -0.20 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.18 | 0.12 | 0.04 | -0.04 | -0.03 | 0.80 | 0.03 | 0.36 | 0.16 | -0.38 | -0.38 | -0.30 | -0.26 | 0.25 | 0.72 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.25 | -0.18% | 1.68% | 13.3% |
| 2 | 0.04 | 0.26 | 0.24% | 1.23% | 9.8% |
| 5 | 0.08 | 0.27 | 0.52% | 1.00% | 7.9% |
| 10 | 0.12 | 0.27 | 0.77% | 0.80% | 6.3% |
| 20 | 0.21 | 0.34 | 1.39% | 0.62% | 4.9% |
| 40 | 0.32 | 0.43 | 2.12% | 0.50% | 4.0% |
| 60 | 0.42 | 0.52 | 2.68% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.23 | 0.27 | 0.28 | 0.31 | 0.32 | 0.32 | 0.33 | 0.32 | 0.33 | 0.32 | 0.30 | 0.30 | 0.29 | 0.29 | 0.32 | 0.31 | 0.29 | 0.27 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.25 | 0.12 | 0.53 | 0.19 | 0.25 | 0.12 |
| 2013 | 0.48 | 1.94 | 1.77 | 1.39 | 0.94 | 1.94 | 1.77 |
| 2014 | 0.27 | 0.97 | 0.81 | 1.06 | 0.75 | 0.97 | 0.81 |
| 2015 | 0.55 | 1.57 | 1.49 | 1.80 | 1.58 | 1.57 | 1.49 |
| 2016 | -0.09 | -0.93 | -1.05 | -0.29 | -0.56 | -0.93 | -1.05 |
| 2017 | -0.44 | 0.08 | -0.07 | -0.87 | -1.09 | 0.08 | -0.07 |
| 2018 | 0.22 | 0.81 | 0.69 | -0.29 | -0.61 | 0.81 | 0.69 |
| 2019 | 0.23 | -0.61 | -0.70 | -0.48 | -0.78 | -0.61 | -0.70 |
| 2020 | 0.55 | 0.93 | 0.86 | 0.26 | 0.04 | 0.93 | 0.86 |
| 2021 | 0.28 | 0.46 | 0.35 | -0.48 | -0.85 | 0.46 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.52

- Top 1% of name-days: -32% of the gross P&L (26% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 3.34% against 3.37%).
- Against the market: long side 2.52% a year (Sharpe 0.58), short side 0.89% (Sharpe 0.26; positive = its names lagged the market); long share 74%. Raw: long 10.35%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.27% | 0.19 | 0.13 |
| mid | 28% | 0.93% | 0.46 | 0.27 |
| high | 64% | 2.16% | 0.43 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.219% | 6.5% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.196% | 5.8% | 2517 |
| INHX@2004-06-04 |  | 0.176% | 5.2% | 40 |
| AMD@2004-01-02 | AMD | 0.173% | 5.1% | 1404 |
| SHOP@2015-05-21 | SHOP | 0.167% | 5.0% | 1324 |
| CMG@2006-01-26 | CMG | 0.114% | 3.4% | 2517 |
| AKS@2004-01-02 | AKS | -0.113% | -3.4% | 546 |
| TDSC@2004-01-02 | DDD | 0.111% | 3.3% | 2434 |
| AVXS@2016-02-11 |  | 0.105% | 3.1% | 77 |
| TSLA@2010-06-29 | TSLA | 0.103% | 3.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01191 | 140.1% | 1.6686% | 5.0% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.01382 | 81.6% | 1.1277% | 3.4% |  |
| 2017-08-07 | ZYNE@2015-08-05 | ZYNE | 0.01951 | -55.7% | -1.0867% | -3.2% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | 0.01971 | 52.5% | 1.0349% | 3.1% |  |
| 2017-12-11 | OSTK@2004-01-02 | OSTK | 0.03948 | 22.0% | 0.8692% | 2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00531 | 145.0% | 0.7696% | 2.3% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.01233 | 46.6% | -0.5750% | -1.7% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | 0.01538 | 37.0% | 0.5690% | 1.7% |  |
| 2017-12-13 | OSTK@2004-01-02 | OSTK | 0.04022 | 13.9% | 0.5606% | 1.7% |  |
| 2016-09-23 | TWTR@2013-11-07 | TWTR | -0.02438 | 21.4% | -0.5223% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -25% of the gross P&L (21% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.74% against 1.74%).
- Against the market: long side 1.20% a year (Sharpe 0.27), short side 0.55% (Sharpe 0.13; positive = its names lagged the market); long share 69%. Raw: long 8.68%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.10% | 0.06 | 0.10 |
| mid | -24% | -0.41% | -0.15 | 0.24 |
| high | 118% | 2.05% | 0.38 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | 0.349% | 20.1% | 721 |
| WLL@2004-01-02 | WLL | 0.343% | 19.7% | 558 |
| FSLR@2006-11-17 | FSLR | 0.257% | 14.8% | 765 |
| MW@2004-01-02 | TLRD | -0.245% | -14.1% | 126 |
| PCYC@2004-01-02 | PCYC | 0.222% | 12.8% | 338 |
| SOLR@2008-07-24 |  | -0.210% | -12.1% | 155 |
| NVDA@2004-01-02 | NVDA | 0.205% | 11.8% | 1361 |
| AVII@2004-01-02 | SRPT | -0.196% | -11.3% | 812 |
| FNSR@2004-01-02 | FNSR | 0.194% | 11.2% | 424 |
| OSTK@2004-01-02 | OSTK | 0.190% | 10.9% | 204 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-09 | MW@2004-01-02 | TLRD | 0.05235 | -32.2% | -1.6866% | -9.7% |  |
| 2017-11-02 | FNSR@2004-01-02 | FNSR | -0.10461 | -14.2% | 1.4870% | 8.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.01458 | -92.8% | -1.3528% | -7.8% | yes |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.01545 | 81.6% | 1.2600% | 7.3% |  |
| 2017-06-07 | BLUE@2013-06-19 | BLUE | 0.10739 | 11.2% | 1.1975% | 6.9% |  |
| 2012-06-27 | ARNA@2004-01-02 | ARNA | 0.04112 | 28.7% | 1.1802% | 6.8% |  |
| 2017-02-17 | SPWRA@2008-09-30 | SPWR | -0.06747 | 16.7% | -1.1278% | -6.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01486 | 74.6% | -1.1084% | -6.4% |  |
| 2017-06-14 | WLL@2004-01-02 | WLL | -0.08775 | -12.5% | 1.0953% | 6.3% |  |
| 2017-06-21 | BLUE@2013-06-19 | BLUE | 0.15923 | 6.5% | 1.0286% | 5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.21 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **92,367**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
