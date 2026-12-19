# r2_fc82_early_reporter_nowcast__h10_mkt

N = mean clipped (+-3) revenue_sue of the firm's 15 KNN peers (D10) whose latest released quarter ends within 45 days of its expected period end (at least 3), each dated at the peer's own release; held for the first 10 sessions of the waiting episode only (at most until the release); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.76 / 0.75 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 21% / 7% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.75 |
| IC t-stat (Newey-West, 10 lags) | 3.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0152 / 4.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 37% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.91.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.54 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.54 |
| residual Sharpe after momentum and reversal | 0.65 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.55 |
| rank IC x 100 | 0.39 | 0.44 |
| IC t-stat | 3.40 | 3.60 |
| P&L t-stat, gross, unsmoothed | 2.29 | 1.84 |
| Sharpe, gross, best-net half-life | 0.51 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.76 | **0.65** | 0.16 | -0.01 | 0.09 |
| unsmoothed (h0) | 0.71 | 0.65 | 0.10 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | 0.15 | 0.03 | -0.05 | 0.13 | 0.44 | -0.03 | 0.49 | -0.02 | -0.41 | -0.41 | -0.27 | -0.31 | 0.38 | 0.48 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.71 | -0.76% | 3.17% | 25.2% |
| 2 | 0.06 | 0.67 | 0.19% | 1.78% | 14.1% |
| 5 | 0.20 | 0.76 | 0.59% | 1.49% | 11.8% |
| 10 | 0.13 | 0.64 | 0.39% | 1.43% | 11.3% |
| 20 | 0.18 | 0.59 | 0.61% | 1.09% | 8.7% |
| 40 | 0.34 | 0.52 | 1.16% | 0.36% | 2.8% |
| 60 | 0.34 | 0.51 | 1.18% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.28 | 0.28 | 0.25 | 0.25 | 0.23 | 0.20 | 0.34 | 0.31 | 0.29 | 0.40 | 0.29 | 0.26 | 0.27 | 0.20 | 0.24 | 0.17 | 0.14 | 0.05 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.89 | 0.17 | 0.35 | -0.72 | 1.11 | 0.86 |
| 2013 | 0.32 | 0.13 | -0.71 | 0.78 | -0.52 | 1.67 | 1.35 |
| 2014 | 0.09 | 0.09 | -0.64 | -0.76 | -2.02 | 0.05 | -0.23 |
| 2015 | 0.37 | 1.21 | 0.72 | 0.89 | 0.03 | 0.60 | 0.44 |
| 2016 | 0.26 | -0.78 | -1.23 | 1.15 | 0.36 | -1.79 | -1.92 |
| 2017 | 0.92 | 1.13 | 0.39 | 0.93 | -0.01 | 1.83 | 1.66 |
| 2018 | 0.49 | 2.13 | 1.47 | 1.77 | 0.83 | 2.43 | 2.27 |
| 2019 | 0.54 | 3.43 | 2.77 | -0.02 | -0.96 | 0.10 | -0.07 |
| 2020 | 1.01 | 1.36 | 0.99 | 1.86 | 1.14 | 1.42 | 1.29 |
| 2021 | -0.23 | -1.00 | -1.48 | -0.55 | -1.41 | -1.06 | -1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.76

- Top 1% of name-days: 32% of the gross P&L (21% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.19% against 2.22%).
- Against the market: long side 2.00% a year (Sharpe 1.00), short side 0.22% (Sharpe 0.12; positive = its names lagged the market); long share 90%. Raw: long 5.91%, short -3.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.02% | 0.01 | 0.16 |
| mid | 39% | 0.87% | 0.63 | 0.17 |
| high | 60% | 1.33% | 0.81 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HNI@2004-01-02 | HNI | -0.109% | -4.9% | 777 |
| OSTK@2004-01-02 | OSTK | 0.100% | 4.5% | 490 |
| ATI@2004-01-02 | ATI | 0.092% | 4.1% | 826 |
| LCC@2005-09-27 | AAL | -0.085% | -3.9% | 899 |
| LAD@2004-01-02 | LAD | 0.078% | 3.5% | 721 |
| KOP@2006-02-01 | KOP | 0.077% | 3.5% | 1050 |
| HANS@2004-01-02 | MNST | -0.075% | -3.4% | 930 |
| TDW@2004-01-02 | TDW | 0.073% | 3.3% | 503 |
| GGC@2004-01-02 | AXLL | 0.073% | 3.3% | 431 |
| IP@2004-01-02 | IP | -0.062% | -2.8% | 954 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-18 | SVU@2004-01-02 | SVU | -0.05783 | 16.8% | -0.9737% | -4.4% |  |
| 2016-01-13 | SVU@2004-01-02 | SVU | -0.04043 | -15.5% | 0.6256% | 2.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00744 | 83.0% | 0.6171% | 2.8% |  |
| 2021-01-26 | OSTK@2004-01-02 | OSTK | 0.02171 | 28.2% | 0.6132% | 2.8% |  |
| 2014-04-14 | KOP@2006-02-01 | KOP | 0.05305 | 11.2% | 0.5926% | 2.7% |  |
| 2018-04-20 | SKX@2004-01-02 | SKX | -0.01933 | -27.0% | 0.5228% | 2.4% |  |
| 2018-01-24 | GWW@2004-01-02 | GWW | 0.02689 | 18.5% | 0.4982% | 2.3% |  |
| 2019-01-22 | AA@2004-01-02 | ARNC | -0.03023 | -16.0% | 0.4830% | 2.2% |  |
| 2014-01-16 | MELI@2007-08-10 | MELI | 0.04685 | 9.9% | 0.4653% | 2.1% |  |
| 2016-01-13 | MHP@2004-01-02 | MHFI | 0.08944 | -4.9% | -0.4385% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: 40% of the gross P&L (22% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 2.59% against 2.51%).
- Against the market: long side 0.48% a year (Sharpe 0.16), short side 2.03% (Sharpe 0.83; positive = its names lagged the market); long share 19%. Raw: long 3.02%, short -0.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.05% | 0.02 | 0.11 |
| mid | 42% | 1.04% | 0.54 | 0.12 |
| high | 56% | 1.42% | 0.78 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | 0.168% | 6.7% | 118 |
| PTCT@2013-06-20 | PTCT | -0.138% | -5.5% | 100 |
| NVAX@2004-01-02 | NVAX | 0.133% | 5.3% | 83 |
| SPLK@2012-04-19 | SPLK | -0.129% | -5.1% | 322 |
| RATE@2011-06-17 |  | -0.122% | -4.8% | 117 |
| BLI@2004-01-02 | BIG | 0.114% | 4.6% | 356 |
| PLCE@2004-01-02 | PLCE | 0.113% | 4.5% | 80 |
| HNI@2004-01-02 | HNI | -0.108% | -4.3% | 115 |
| TRUE@2014-05-16 | TRUE | -0.107% | -4.2% | 142 |
| DDS@2004-01-02 | DDS | 0.104% | 4.2% | 339 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.04147 | 40.0% | -1.6584% | -6.6% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | 0.03565 | -42.6% | -1.5184% | -6.1% |  |
| 2019-03-05 | ADMS@2014-04-10 | ADMS | 0.03387 | -32.8% | -1.1124% | -4.4% |  |
| 2017-03-02 | PTCT@2013-06-20 | PTCT | 0.05411 | -19.7% | -1.0673% | -4.3% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.03800 | 24.4% | 0.9259% | 3.7% |  |
| 2021-03-02 | FGEN@2014-11-14 | FGEN | 0.03370 | -24.7% | -0.8309% | -3.3% |  |
| 2014-02-25 | PERY@2004-01-02 | PERY | -0.04592 | -17.5% | 0.8054% | 3.2% |  |
| 2018-02-28 | CZN@2004-01-02 | FTR | 0.03292 | -23.9% | -0.7874% | -3.1% |  |
| 2021-01-26 | OSTK@2004-01-02 | OSTK | 0.02613 | 28.2% | 0.7381% | 2.9% |  |
| 2017-05-12 | JCP@2004-01-02 | JCP | -0.05051 | -14.0% | 0.7066% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.30 | 0.76 |

## Trials

Trials in this window, every evaluation counted: **90,694**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
