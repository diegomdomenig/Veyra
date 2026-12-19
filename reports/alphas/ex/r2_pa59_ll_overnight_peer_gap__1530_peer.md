# r2_pa59_ll_overnight_peer_gap__1530_peer

PA59 at 15:30, the peer leg alone: b x the peers' residual from the close of t-1 to 15:30 of t / sd.

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 11% / 1% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.22 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -2.09 |
| annual return, net of 5 bps | -1.35% |
| daily turnover | 17.1% |
| cost-model cost a year | 5.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.44% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.69 |
| residual Sharpe after momentum and reversal | 0.79 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.68 |
| rank IC x 100 | -0.05 | -0.05 |
| IC t-stat | -0.46 | -0.41 |
| P&L t-stat, gross, unsmoothed | 2.06 | 1.95 |
| Sharpe, gross, best-net half-life | 0.47 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.79** | -0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 0.73 | 0.79 | -0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.26 | -0.00 | 0.05 | -0.07 | -0.08 | 0.54 | 0.30 | 0.23 | 0.21 | -0.27 | -0.31 | -0.18 | -0.19 | 0.16 | 0.46 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.22 | 0.73 | -14.98% | 16.06% | 127.4% |
| 2 | -4.93 | 0.44 | -9.60% | 10.21% | 81.0% |
| 5 | -3.38 | 0.27 | -6.70% | 6.98% | 55.4% |
| 10 | -2.42 | 0.22 | -4.87% | 5.06% | 40.2% |
| 20 | -1.58 | 0.29 | -3.27% | 3.62% | 28.8% |
| 40 | -0.88 | 0.42 | -1.92% | 2.60% | 20.6% |
| 60 | -0.60 | 0.47 | -1.35% | 2.16% | 17.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | 0.02 | -0.07 | -0.09 | 0.06 | -0.05 | 0.07 | 0.15 | -0.01 | -0.00 | 0.01 | -0.04 | 0.11 | -0.19 | 0.18 | 0.05 | 0.06 | -0.03 | -0.06 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.29 | -13.37 | 1.29 | -13.37 | 1.37 | -0.32 |
| 2013 | 0.59 | 2.11 | -13.21 | 2.11 | -13.21 | 2.06 | 0.53 |
| 2014 | 0.16 | 1.84 | -11.53 | 1.84 | -11.53 | 1.83 | 0.09 |
| 2015 | -0.17 | 0.78 | -9.17 | 0.78 | -9.17 | 0.92 | -0.11 |
| 2016 | -0.31 | -0.68 | -10.17 | -0.68 | -10.17 | -1.05 | -2.56 |
| 2017 | -0.36 | 0.22 | -12.35 | 0.22 | -12.35 | 0.51 | -0.94 |
| 2018 | -0.17 | 0.51 | -11.95 | 0.51 | -11.95 | -0.21 | -1.59 |
| 2019 | 0.21 | 1.33 | -10.08 | 1.33 | -10.08 | -0.42 | -1.71 |
| 2020 | 0.01 | 1.68 | -3.20 | 1.68 | -3.20 | 0.74 | 0.19 |
| 2021 | -0.49 | -0.44 | -6.88 | -0.44 | -6.88 | -0.14 | -1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: 88% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.30% against 1.33%).
- Against the market: long side 0.69% a year (Sharpe 0.60), short side 0.64% (Sharpe 0.59; positive = its names lagged the market); long share 52%. Raw: long 8.58%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.32% | 0.48 | 0.28 |
| mid | 44% | 0.58% | 0.72 | 0.33 |
| high | 32% | 0.42% | 0.39 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.040% | 3.0% | 2039 |
| AG@2010-12-15 | AG | -0.034% | -2.5% | 1986 |
| TGI@2004-01-02 | TGI | 0.033% | 2.5% | 2517 |
| BAS@2005-12-09 | BAS | 0.033% | 2.5% | 1255 |
| CWEI@2004-01-02 |  | -0.029% | -2.2% | 1336 |
| SA@2004-04-20 | SA | -0.028% | -2.1% | 2389 |
| AAOI@2013-09-26 | AAOI | -0.027% | -2.1% | 1409 |
| AEM@2004-01-02 | AEM | -0.027% | -2.0% | 2517 |
| MDB@2017-10-19 | MDB | 0.027% | 2.0% | 669 |
| WATT@2014-03-28 | WATT | 0.025% | 1.9% | 542 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1300% | -1.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00134 | 92.6% | -0.1243% | -0.9% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00143 | 76.2% | 0.1088% | 0.8% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00189 | -53.9% | -0.1020% | -0.8% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | 0.00159 | 64.0% | 0.1018% | 0.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00102 | 96.0% | 0.0977% | 0.7% |  |
| 2012-07-23 | NXY@2004-01-02 | NXY | -0.00188 | 51.8% | -0.0974% | -0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00064 | 151.2% | 0.0961% | 0.7% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00147 | 60.8% | 0.0893% | 0.7% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00115 | -75.5% | -0.0871% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.09 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **87,705**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
