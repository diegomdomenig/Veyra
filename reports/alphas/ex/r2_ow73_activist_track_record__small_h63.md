# r2_ow73_activist_track_record__small_h63

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, DECAY 63.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | -0.00 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.22 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 300% / 55% / 89% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.00 |
| IC t-stat (Newey-West, 10 lags) | -0.01 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.65% / -1.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.00 | 0.02 |
| residual Sharpe after momentum and reversal | 0.25 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.30 |
| rank IC x 100 | -0.00 | -0.35 |
| IC t-stat | -0.01 | -2.30 |
| P&L t-stat, gross, unsmoothed | -0.00 | 0.07 |
| Sharpe, gross, best-net half-life | 0.24 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **0.25** | -0.06 | 0.03 | 0.00 |
| unsmoothed (h0) | -0.00 | 0.01 | -0.07 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.00 | -0.04 | 0.01 | 0.02 | -0.00 | -0.03 | -0.02 | -0.05 | 0.03 | 0.03 | 0.02 | 0.01 | 0.06 | -0.06 | 0.01 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | -0.00 | -1.24% | 0.99% | 7.9% |
| 2 | -0.11 | 0.01 | -1.04% | 0.84% | 6.7% |
| 5 | -0.13 | -0.02 | -1.19% | 0.75% | 5.9% |
| 10 | -0.09 | 0.02 | -0.77% | 0.66% | 5.3% |
| 20 | 0.00 | 0.10 | 0.03% | 0.57% | 4.5% |
| 40 | 0.09 | 0.20 | 0.68% | 0.50% | 4.0% |
| 60 | 0.14 | 0.24 | 0.90% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | 0.00 | 0.01 | -0.00 | -0.01 | 0.01 | 0.00 | 0.00 | -0.03 | -0.03 | -0.15 | -0.17 | -0.11 | -0.10 | -0.10 | -0.19 | -0.29 | -0.35 | -0.34 | -0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | -0.35 | -0.44 | -1.60 | -1.72 | -0.35 | -0.44 |
| 2013 | -0.90 | -0.68 | -0.77 | 0.90 | 0.79 | -0.68 | -0.77 |
| 2014 | -0.58 | -0.17 | -0.28 | -0.49 | -0.65 | -0.17 | -0.28 |
| 2015 | 0.65 | 0.50 | 0.39 | 1.45 | 1.29 | 0.50 | 0.39 |
| 2016 | 0.12 | 1.33 | 1.19 | 0.23 | 0.13 | 1.33 | 1.19 |
| 2017 | -0.56 | 0.81 | 0.73 | 0.94 | 0.81 | 0.81 | 0.73 |
| 2018 | -0.67 | -0.02 | -0.16 | -0.53 | -0.71 | -0.02 | -0.16 |
| 2019 | 0.78 | 0.95 | 0.83 | -0.87 | -1.05 | 0.95 | 0.83 |
| 2020 | -0.78 | -0.07 | -0.18 | -1.52 | -1.63 | -0.07 | -0.18 |
| 2021 | 2.29 | 0.52 | 0.37 | 2.27 | 2.09 | 0.52 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: 300% of the gross P&L (55% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 1.41% against 1.63%).
- Against the market: long side 2.65% a year (Sharpe 0.49), short side -1.00% (Sharpe -0.22; positive = its names lagged the market); long share 161%. Raw: long 10.40%, short -8.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.45% | -0.08 | 0.44 |
| mid | 150% | 2.44% | 0.53 | 0.36 |
| high | -22% | -0.36% | -0.33 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REZI@2018-10-29 | REZI | 0.747% | 45.9% | 103 |
| BETR@2015-08-05 |  | 0.677% | 41.7% | 356 |
| BLOX@2012-04-20 |  | 0.613% | 37.7% | 905 |
| FMI@2013-09-25 |  | -0.572% | -35.2% | 862 |
| DGIT@2004-01-02 |  | -0.568% | -34.9% | 543 |
| TQNT@2004-01-02 |  | 0.540% | 33.2% | 670 |
| EVH@2015-06-05 | EVH | 0.484% | 29.8% | 1300 |
| GBX@2004-01-02 | GBX | -0.478% | -29.4% | 2517 |
| LOCK@2012-10-03 |  | 0.437% | 26.9% | 859 |
| GMS@2016-05-26 | GMS | -0.428% | -26.3% | 1090 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-18 | BETR@2015-08-05 | BETR | 0.09317 | 71.6% | 6.6685% | 41.1% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.15084 | 26.5% | -3.9952% | -24.6% |  |
| 2013-07-25 | TQNT@2004-01-02 | TQNT | 0.15698 | 17.5% | 2.7512% | 16.9% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.09431 | -28.2% | 2.6569% | 16.4% |  |
| 2012-05-10 | DGIT@2004-01-02 | DGIT | -0.13602 | -19.1% | 2.5993% | 16.0% |  |
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.10552 | 24.4% | 2.5709% | 15.8% |  |
| 2015-11-02 | MDAS@2007-12-13 | MDAS | 0.08139 | 30.9% | 2.5161% | 15.5% |  |
| 2012-07-17 | DGIT@2004-01-02 | DGIT | -0.09031 | 22.8% | -2.0582% | -12.7% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | 0.05215 | -37.6% | -1.9607% | -12.1% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.04217 | -45.5% | -1.9180% | -11.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.00

- Top 1% of name-days: -24586% of the gross P&L (55% of the absolute contributions); top 10 names: -27740%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.33% against -0.01%).
- Against the market: long side 0.70% a year (Sharpe 0.09), short side -0.55% (Sharpe -0.09; positive = its names lagged the market); long share 465%. Raw: long 8.15%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -567% | 0.05% | 0.01 | 0.39 |
| mid | -2691% | 0.25% | 0.04 | 0.36 |
| high | 3359% | -0.31% | -0.21 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TQNT@2004-01-02 |  | 0.858% | -9261.6% | 654 |
| SUP@2004-01-02 | SUP | 0.818% | -8828.0% | 1701 |
| GCP@2016-02-04 | GCP | -0.812% | 8765.0% | 1204 |
| FMI@2013-09-25 |  | -0.625% | 6743.8% | 818 |
| NSI@2004-05-11 |  | 0.617% | -6654.3% | 1762 |
| BLOX@2012-04-20 |  | 0.587% | -6336.1% | 854 |
| TSAI@2004-01-02 | ACIW | 0.575% | -6208.5% | 2429 |
| MDAS@2007-12-13 |  | 0.563% | -6073.8% | 1010 |
| IDTI@2004-01-02 |  | -0.560% | 6042.2% | 1783 |
| REZI@2018-10-29 | REZI | 0.549% | -5928.4% | 103 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | -8798.3% |  |
| 2013-10-29 | NSI@2004-05-11 | NTRI | 0.29055 | 20.7% | 6.0160% | -6499.8% |  |
| 2013-02-19 | DGIT@2004-01-02 | DGIT | -0.16651 | -28.2% | 4.6912% | -5068.5% |  |
| 2015-11-02 | MDAS@2007-12-13 | MDAS | 0.14730 | 30.9% | 4.5534% | -4919.6% |  |
| 2012-05-10 | DGIT@2004-01-02 | DGIT | -0.20040 | -19.1% | 3.8295% | -4137.4% |  |
| 2012-06-06 | DGIT@2004-01-02 | DGIT | -0.14158 | 26.5% | -3.7500% | 4051.6% |  |
| 2013-07-25 | TQNT@2004-01-02 | TQNT | 0.18474 | 17.5% | 3.2377% | -3498.1% |  |
| 2012-12-20 | GBX@2004-01-02 | GBX | -0.25471 | -11.9% | 3.0279% | -3271.4% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | 0.06470 | -45.5% | -2.9430% | 3179.6% |  |
| 2020-06-11 | SWIR@2004-01-02 | SWIR | 0.17844 | -15.9% | -2.8454% | 3074.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.10 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **65,620**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
