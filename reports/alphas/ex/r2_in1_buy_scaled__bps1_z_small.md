# r2_in1_buy_scaled__bps1_z_small

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 1 bp of market cap; size LB, decayed over 40 sessions, z-scored, traded in the less liquid half only.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 337% / 31% / 52% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.83 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 95% |
| event IC (scored names only), mean / t-stat | 0.0021 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.02 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 3.5% |
| cost-model cost a year | 2.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.39 | 0.39 |
| residual Sharpe after momentum and reversal | 0.50 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.49 |
| rank IC x 100 | 0.45 | 0.18 |
| IC t-stat | 2.83 | 1.14 |
| P&L t-stat, gross, unsmoothed | 1.25 | 1.24 |
| Sharpe, gross, best-net half-life | 0.25 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.06 |
| best-net half-life | 40 | 40 |
| style R² | 0.13 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.39 | **0.50** | -0.14 | -0.04 | 0.04 |
| unsmoothed (h0) | 0.39 | 0.50 | -0.14 | -0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.15 | -0.05 | -0.04 | -0.02 | 0.05 | -0.27 | -0.02 | -0.13 | -0.07 | 0.18 | 0.20 | 0.09 | 0.22 | -0.10 | 0.13 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.39 | -0.29% | 1.40% | 11.1% |
| 2 | -0.11 | 0.25 | -0.37% | 0.99% | 7.9% |
| 5 | -0.13 | 0.18 | -0.45% | 0.80% | 6.4% |
| 10 | -0.07 | 0.21 | -0.23% | 0.66% | 5.2% |
| 20 | -0.02 | 0.24 | -0.06% | 0.53% | 4.2% |
| 40 | 0.01 | 0.25 | 0.03% | 0.45% | 3.5% |
| 60 | 0.01 | 0.24 | 0.02% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.44 | 0.47 | 0.50 | 0.51 | 0.52 | 0.50 | 0.49 | 0.50 | 0.50 | 0.51 | 0.53 | 0.56 | 0.52 | 0.52 | 0.53 | 0.54 | 0.55 | 0.56 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 1.06 | 0.57 | 1.06 | 0.57 | 1.07 | 0.83 |
| 2013 | 0.33 | 0.22 | -0.27 | 0.22 | -0.27 | -0.28 | -0.51 |
| 2014 | 1.03 | -0.36 | -0.95 | -0.36 | -0.95 | -0.91 | -1.17 |
| 2015 | 0.17 | -1.48 | -1.93 | -1.48 | -1.93 | -0.52 | -0.74 |
| 2016 | -0.30 | 0.69 | 0.23 | 0.69 | 0.23 | 1.03 | 0.76 |
| 2017 | 0.66 | 1.05 | 0.51 | 1.05 | 0.51 | 0.28 | 0.00 |
| 2018 | 0.14 | 0.08 | -0.37 | 0.08 | -0.37 | -0.31 | -0.55 |
| 2019 | 0.80 | 2.27 | 1.81 | 2.27 | 1.81 | 3.06 | 2.85 |
| 2020 | 0.52 | 0.43 | 0.01 | 0.43 | 0.01 | -0.03 | -0.27 |
| 2021 | 0.66 | 0.06 | -0.39 | 0.06 | -0.39 | -1.46 | -1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.39

- Top 1% of name-days: 337% of the gross P&L (31% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.90% against 1.36%).
- Against the market: long side 1.22% a year (Sharpe 0.27), short side 0.14% (Sharpe 0.04; positive = its names lagged the market); long share 90%. Raw: long 9.07%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 1.59% | 0.52 | 0.71 |
| mid | -17% | -0.23% | -0.12 | 0.28 |
| high | -0% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXK@2004-01-02 | AXDX | 0.388% | 28.5% | 1291 |
| ASPS@2009-08-10 | ASPS | 0.267% | 19.6% | 1886 |
| REXX@2007-07-25 | REXX | -0.221% | -16.3% | 838 |
| AAVL@2014-07-31 | ADVM | -0.217% | -15.9% | 638 |
| KOD@2018-10-04 | KOD | 0.214% | 15.7% | 392 |
| ARVN@2018-09-27 | ARVN | 0.211% | 15.5% | 425 |
| AAOI@2013-09-26 | AAOI | 0.201% | 14.8% | 1109 |
| ZOLT@2004-01-02 |  | 0.183% | 13.4% | 543 |
| TMSTw@2014-06-19 | TMST | -0.166% | -12.2% | 1173 |
| USCR@2011-02-01 |  | -0.151% | -11.1% | 1413 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.02514 | -62.3% | -1.5664% | -11.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.01463 | 95.1% | 1.3906% | 10.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01031 | -81.2% | -0.8367% | -6.2% | yes |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.04541 | 18.1% | 0.8231% | 6.1% |  |
| 2021-02-11 | AXK@2004-01-02 | AXDX | 0.05038 | 15.1% | 0.7591% | 5.6% |  |
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.02089 | -36.0% | -0.7521% | -5.5% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | 0.01938 | 38.4% | 0.7447% | 5.5% |  |
| 2013-08-02 | BTH@2004-01-02 | BTH | 0.03305 | -21.9% | -0.7239% | -5.3% |  |
| 2021-05-07 | EPZM@2013-05-31 | EPZM | 0.03205 | 21.7% | 0.6965% | 5.1% |  |
| 2021-11-09 | ANVS@2020-01-29 | ANVS | 0.04189 | -14.8% | -0.6205% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.70 | 0.20 | -2.19 |

## Trials

Trials in this window, every evaluation counted: **14,436**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
