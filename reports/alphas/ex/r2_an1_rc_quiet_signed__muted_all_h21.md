# r2_an1_rc_quiet_signed__muted_all_h21

As muted_all, DECAY 21.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.68 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.00 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 21% / 8% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.50 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 3.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 0.82% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.70 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.70 |
| residual Sharpe after momentum and reversal | 0.68 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.81 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 2.50 | 2.87 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.58 |
| Sharpe, gross, best-net half-life | 0.85 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.39 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.86 | **0.68** | 0.04 | 0.11 | 0.05 |
| unsmoothed (h0) | 0.74 | 0.59 | 0.04 | 0.18 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.22 | 0.07 | 0.03 | 0.02 | 0.02 | 0.12 | -0.23 | 0.01 | -0.12 | -0.11 | 0.03 | -0.03 | 0.04 | 0.03 | 0.16 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.74 | -0.85% | 3.32% | 26.4% |
| 2 | -0.13 | 0.57 | -0.42% | 2.07% | 16.4% |
| 5 | 0.07 | 0.66 | 0.20% | 1.50% | 11.9% |
| 10 | 0.23 | 0.75 | 0.58% | 1.09% | 8.7% |
| 20 | 0.38 | 0.84 | 0.84% | 0.77% | 6.1% |
| 40 | 0.45 | 0.86 | 0.88% | 0.56% | 4.4% |
| 60 | 0.47 | 0.85 | 0.89% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.10 | 0.08 | 0.10 | 0.10 | 0.12 | 0.09 | 0.10 | 0.09 | 0.10 | 0.10 | 0.12 | 0.11 | 0.10 | 0.09 | 0.08 | 0.11 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.96 | 0.61 | 0.38 | -0.73 | 0.78 | 0.46 |
| 2013 | 0.15 | 1.17 | 0.59 | 2.04 | 0.71 | 1.07 | 0.54 |
| 2014 | 0.27 | 0.92 | 0.49 | 0.32 | -0.78 | 1.37 | 0.95 |
| 2015 | 0.13 | 1.25 | 0.78 | 1.61 | 0.51 | 1.11 | 0.65 |
| 2016 | 0.00 | -1.49 | -1.96 | -0.27 | -1.26 | -1.10 | -1.56 |
| 2017 | 0.25 | 1.50 | 1.01 | 2.00 | 0.93 | 1.43 | 0.96 |
| 2018 | 0.28 | 0.74 | 0.31 | 1.34 | 0.29 | 0.68 | 0.27 |
| 2019 | -0.05 | 1.46 | 1.02 | 0.09 | -0.98 | 1.58 | 1.15 |
| 2020 | 0.04 | -0.45 | -0.78 | 0.13 | -0.52 | -0.50 | -0.81 |
| 2021 | 0.12 | 2.89 | 2.55 | 0.63 | -0.16 | 2.75 | 2.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.86

- Top 1% of name-days: 26% of the gross P&L (21% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 1.90% against 1.69%).
- Against the market: long side 0.66% a year (Sharpe 0.35), short side 0.97% (Sharpe 0.52; positive = its names lagged the market); long share 41%. Raw: long 8.54%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.36% | 0.50 | 0.13 |
| mid | 53% | 0.89% | 0.80 | 0.29 |
| high | 26% | 0.44% | 0.30 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.145% | -8.6% | 2328 |
| WLL@2004-01-02 | WLL | 0.109% | 6.5% | 1971 |
| ESPR@2013-06-26 | ESPR | 0.085% | 5.0% | 1750 |
| TLRY@2018-07-19 | TLRY | 0.082% | 4.9% | 410 |
| SPWRA@2008-09-30 | SPWR | 0.082% | 4.8% | 2331 |
| APA@2004-01-02 | APA | -0.081% | -4.8% | 2496 |
| SM@2004-01-02 | SM | -0.073% | -4.3% | 2191 |
| ACHN@2006-10-26 | ACHN | 0.073% | 4.3% | 936 |
| W@2014-10-02 | W | -0.071% | -4.2% | 1456 |
| TSLA@2010-06-29 | TSLA | 0.071% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00647 | 199.7% | -1.2931% | -7.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00528 | 85.8% | -0.4532% | -2.7% |  |
| 2018-11-14 | SWCH@2017-10-06 | SWCH | 0.01765 | -23.7% | -0.4174% | -2.5% |  |
| 2018-08-07 | ASTM@2004-01-02 | VCEL | 0.01599 | 25.0% | 0.3998% | 2.4% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00625 | -53.9% | -0.3366% | -2.0% |  |
| 2019-09-09 | TPNL@2018-08-10 | PAYS | 0.01394 | -21.3% | -0.2975% | -1.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00306 | 96.0% | 0.2938% | 1.7% |  |
| 2014-09-29 | ATHL@2013-08-02 | ATHL | 0.01071 | 24.8% | 0.2657% | 1.6% |  |
| 2021-06-02 | DPHC@2019-04-17 | RIDE | -0.01288 | 19.7% | -0.2544% | -1.5% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.00522 | -46.1% | -0.2410% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 8% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 3.03% against 2.72%).
- Against the market: long side 1.67% a year (Sharpe 0.54), short side 1.04% (Sharpe 0.33; positive = its names lagged the market); long share 62%. Raw: long 9.56%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.89% | 0.64 | 0.10 |
| mid | 39% | 1.06% | 0.49 | 0.27 |
| high | 28% | 0.78% | 0.27 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.292% | -10.7% | 677 |
| RIMM@2004-01-02 | BB | 0.214% | 7.9% | 555 |
| PTEN@2004-01-02 | PTEN | 0.154% | 5.6% | 629 |
| OIS@2004-01-02 | OIS | -0.148% | -5.4% | 372 |
| TSLA@2010-06-29 | TSLA | -0.139% | -5.1% | 681 |
| EOG@2004-01-02 | EOG | 0.137% | 5.0% | 913 |
| SPR@2006-11-21 | SPR | 0.136% | 5.0% | 458 |
| HP@2004-01-02 | HP | -0.136% | -5.0% | 871 |
| PLAY@2014-10-10 | PLAY | -0.131% | -4.8% | 121 |
| VRX@2004-01-02 | BHC | 0.129% | 4.7% | 375 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00792 | 130.4% | -1.0327% | -3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00483 | 199.7% | -0.9653% | -3.5% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.02518 | 35.4% | -0.8917% | -3.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.01054 | 76.6% | -0.8072% | -3.0% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01459 | -53.9% | -0.7861% | -2.9% |  |
| 2015-10-06 | PMCS@2004-01-02 | PMCS | 0.02333 | 33.2% | 0.7735% | 2.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00843 | -87.3% | 0.7358% | 2.7% | yes |
| 2019-09-16 | WLL@2004-01-02 | WLL | -0.01340 | 48.9% | -0.6560% | -2.4% |  |
| 2012-12-21 | RIMM@2004-01-02 | RIMM | -0.02833 | -22.7% | 0.6441% | 2.4% |  |
| 2021-10-08 | ALLO@2018-10-11 | ALLO | 0.01375 | -46.1% | -0.6347% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.15 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **88,090**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
