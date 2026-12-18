# r2_pm64_dividend_month_premium__last3

Doubt clause: only the last 3 sessions before the predicted ex-date (1-3 ahead).

Family PM, catalogue idea PM64; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.12 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.36 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 12% / -36% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.77 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0018 / 0.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.22 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.22 |
| residual Sharpe after momentum and reversal | 0.12 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.18 |
| rank IC x 100 | -0.11 | -0.38 |
| IC t-stat | -0.77 | -2.21 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.65 |
| Sharpe, gross, best-net half-life | 0.31 | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.72 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.35 | **0.12** | 0.19 | 0.03 | 0.28 |
| unsmoothed (h0) | 0.27 | 0.14 | 0.12 | 0.02 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | 0.32 | 0.05 | -0.05 | 0.25 | 0.51 | -0.08 | 0.47 | -0.01 | -0.62 | -0.40 | -0.41 | -0.35 | 0.45 | 0.72 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.10 | 0.27 | -5.64% | 5.89% | 46.7% |
| 2 | -1.56 | 0.28 | -2.44% | 2.64% | 20.9% |
| 5 | -0.71 | 0.35 | -1.16% | 1.49% | 11.8% |
| 10 | -0.31 | 0.34 | -0.57% | 0.95% | 7.5% |
| 20 | -0.11 | 0.31 | -0.22% | 0.61% | 4.8% |
| 40 | 0.00 | 0.31 | 0.00% | 0.41% | 3.2% |
| 60 | 0.03 | 0.31 | 0.06% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.10 | -0.14 | -0.08 | 0.01 | 0.00 | -0.07 | -0.00 | -0.05 | -0.00 | -0.07 | -0.16 | -0.13 | -0.16 | -0.17 | -0.19 | -0.22 | -0.13 | -0.19 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.72 | -0.77 | 1.41 | -2.90 | 0.72 | 0.24 |
| 2013 | 0.11 | 0.96 | -0.89 | 0.33 | -3.75 | 1.39 | 0.86 |
| 2014 | -0.53 | -0.27 | -2.13 | -1.74 | -6.59 | 0.78 | 0.24 |
| 2015 | -0.49 | 0.25 | -1.04 | 0.20 | -3.65 | 0.06 | -0.34 |
| 2016 | -0.98 | -2.05 | -3.04 | -2.28 | -5.71 | -2.67 | -2.95 |
| 2017 | 0.11 | 1.95 | 0.47 | 1.22 | -3.01 | 0.95 | 0.59 |
| 2018 | 0.39 | 1.10 | -0.20 | -0.20 | -4.07 | 1.53 | 1.18 |
| 2019 | 0.21 | 0.64 | -0.61 | 0.18 | -3.95 | 0.03 | -0.29 |
| 2020 | 1.07 | 1.64 | 1.01 | 2.54 | 0.52 | 1.55 | 1.37 |
| 2021 | -0.85 | -0.96 | -1.79 | -0.62 | -3.64 | -0.62 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.35

- Top 1% of name-days: 24% of the gross P&L (12% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.59% against 0.58%).
- Against the market: long side 0.39% a year (Sharpe 0.38), short side 0.21% (Sharpe 0.12; positive = its names lagged the market); long share 65%. Raw: long 8.24%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -0.22% | -0.30 | 0.32 |
| mid | 71% | 0.41% | 0.54 | 0.32 |
| high | 67% | 0.39% | 0.50 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | -0.049% | -8.4% | 2517 |
| DKS@2004-01-02 | DKS | -0.037% | -6.4% | 2517 |
| SAH@2004-01-02 | SAH | -0.034% | -6.0% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.033% | 5.8% | 2517 |
| SCST@2004-01-02 | SAIA | 0.032% | 5.5% | 2517 |
| KLAC@2004-01-02 | KLAC | -0.031% | -5.4% | 2517 |
| CGNX@2004-01-02 | CGNX | -0.031% | -5.4% | 2517 |
| ALB@2004-01-02 | ALB | -0.031% | -5.4% | 2517 |
| ASF@2004-01-02 | NSP | -0.031% | -5.4% | 2517 |
| POL@2004-01-02 | AVNT | -0.030% | -5.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | NOI@2004-01-02 | NOV | 0.00438 | -29.0% | -0.1268% | -2.2% |  |
| 2016-12-08 | MW@2004-01-02 | TLRD | 0.00306 | 39.7% | 0.1214% | 2.1% |  |
| 2020-03-17 | BLI@2004-01-02 | BIG | 0.00386 | 28.5% | 0.1099% | 1.9% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00167 | 65.8% | 0.1098% | 1.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00119 | 83.0% | -0.0985% | -1.7% |  |
| 2020-03-16 | DKS@2004-01-02 | DKS | 0.00454 | -21.3% | -0.0966% | -1.7% |  |
| 2017-05-24 | OLG@2004-01-02 | BRS | 0.00259 | -35.6% | -0.0922% | -1.6% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00143 | 62.4% | -0.0893% | -1.5% |  |
| 2020-03-09 | IGT@2004-01-02 | IGT | 0.00263 | -33.5% | -0.0881% | -1.5% |  |
| 2020-03-12 | GES@2004-01-02 | GES | 0.00398 | -21.9% | -0.0874% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 514% of the gross P&L (24% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.54% against 0.50%).
- Against the market: long side 0.37% a year (Sharpe 0.20), short side 0.15% (Sharpe 0.08; positive = its names lagged the market); long share 71%. Raw: long 8.22%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.11% | 0.10 | 0.31 |
| mid | -4% | -0.02% | -0.02 | 0.32 |
| high | 83% | 0.41% | 0.37 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | -0.118% | -23.8% | 2517 |
| AZZ@2004-01-02 | AZZ | -0.079% | -16.0% | 2517 |
| APA@2004-01-02 | APA | 0.065% | 13.1% | 2496 |
| LNC@2004-01-02 | LNC | 0.061% | 12.3% | 2517 |
| PNC@2004-01-02 | PNC | -0.059% | -12.0% | 2517 |
| AEOS@2004-01-02 | AEO | -0.059% | -12.0% | 2517 |
| SNHY@2004-01-02 | HLIO | -0.056% | -11.3% | 2517 |
| CNQ@2004-01-02 | CNQ | -0.055% | -11.2% | 2517 |
| BKE@2004-01-02 | BKE | -0.055% | -11.0% | 2517 |
| DCOM@2004-01-02 | DCOM | 0.053% | 10.8% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.01361 | -50.5% | -0.6869% | -13.9% |  |
| 2020-03-24 | DSW@2005-06-29 | DBI | 0.01763 | 33.5% | 0.5911% | 11.9% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.01484 | 35.6% | 0.5287% | 10.7% |  |
| 2020-03-17 | BLI@2004-01-02 | BIG | 0.01825 | 28.5% | 0.5197% | 10.5% |  |
| 2020-03-24 | IBOC@2004-01-02 | IBOC | 0.01856 | 22.8% | 0.4232% | 8.5% |  |
| 2020-03-09 | CNQ@2004-01-02 | CNQ | 0.01338 | -30.4% | -0.4067% | -8.2% |  |
| 2016-12-08 | MW@2004-01-02 | TLRD | 0.01018 | 39.7% | 0.4039% | 8.2% |  |
| 2020-03-09 | NOI@2004-01-02 | NOV | 0.01360 | -29.0% | -0.3937% | -8.0% |  |
| 2020-03-17 | INT@2004-01-02 | INT | 0.01907 | 19.0% | 0.3616% | 7.3% |  |
| 2013-12-02 | CNI@2004-01-02 | CNI | 0.00733 | -48.6% | -0.3567% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.07 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **57,514**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
