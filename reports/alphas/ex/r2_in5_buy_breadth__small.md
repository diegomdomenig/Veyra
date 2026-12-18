# r2_in5_buy_breadth__small

IN5: how many insiders are buying. NB = distinct officers and directors (people) with a discretionary open-market purchase owner-day of at least $10,000 (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close) known in the last W sessions, CEO, CFO, COO, president or chair counted twice; ROSTER = officers and directors with a Form 3/4/5 known in the 400 days up to t; NB / sqrt(ROSTER + 1) where NB >= 2, traded in the less liquid half only; W = 30 sessions.

Family IN, catalogue idea IN5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.15 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1275% / 31% / -91% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0070 / 1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.16% / -0.29% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.09 | 0.12 |
| residual Sharpe after momentum and reversal | 0.15 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.20 |
| rank IC x 100 | 0.37 | 0.18 |
| IC t-stat | 2.33 | 1.16 |
| P&L t-stat, gross, unsmoothed | 0.28 | 0.38 |
| Sharpe, gross, best-net half-life | -0.16 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **0.15** | -0.16 | 0.02 | 0.05 |
| unsmoothed (h0) | 0.09 | 0.15 | -0.16 | 0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.17 | -0.10 | -0.07 | 0.01 | 0.02 | -0.37 | -0.08 | -0.23 | -0.05 | 0.23 | 0.32 | 0.20 | 0.30 | -0.14 | 0.24 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.09 | -1.81% | 1.87% | 14.8% |
| 2 | -0.49 | -0.05 | -1.63% | 1.21% | 9.6% |
| 5 | -0.49 | -0.12 | -1.55% | 0.92% | 7.3% |
| 10 | -0.56 | -0.25 | -1.67% | 0.69% | 5.5% |
| 20 | -0.50 | -0.21 | -1.39% | 0.54% | 4.3% |
| 40 | -0.43 | -0.17 | -1.13% | 0.43% | 3.4% |
| 60 | -0.42 | -0.16 | -1.06% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.34 | 0.30 | 0.31 | 0.31 | 0.29 | 0.32 | 0.32 | 0.30 | 0.30 | 0.34 | 0.34 | 0.33 | 0.38 | 0.41 | 0.42 | 0.42 | 0.41 | 0.37 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.62 | -0.07 | 0.62 | -0.07 | 1.08 | 0.78 |
| 2013 | 0.24 | 0.66 | 0.02 | 0.66 | 0.02 | -0.28 | -0.55 |
| 2014 | 0.80 | 0.22 | -0.57 | 0.22 | -0.57 | -1.81 | -2.07 |
| 2015 | -0.03 | -1.31 | -1.85 | -1.31 | -1.85 | -1.70 | -1.91 |
| 2016 | -0.62 | 0.78 | 0.19 | 0.78 | 0.19 | 1.40 | 1.14 |
| 2017 | 0.62 | 0.18 | -0.50 | 0.18 | -0.50 | 0.89 | 0.60 |
| 2018 | 0.34 | -0.69 | -1.35 | -0.69 | -1.35 | -0.81 | -1.10 |
| 2019 | 0.75 | 1.10 | 0.46 | 1.10 | 0.46 | 2.29 | 2.06 |
| 2020 | 0.56 | -0.63 | -1.20 | -0.63 | -1.20 | -0.74 | -0.96 |
| 2021 | 0.87 | 0.26 | -0.32 | 0.26 | -0.32 | -1.32 | -1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: 1275% of the gross P&L (31% of the absolute contributions); top 10 names: -91%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.72% against 0.30%).
- Against the market: long side 0.10% a year (Sharpe 0.02), short side 0.18% (Sharpe 0.06; positive = its names lagged the market); long share 35%. Raw: long 8.03%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 166% | 0.49% | 0.17 | 0.66 |
| mid | -66% | -0.19% | -0.09 | 0.30 |
| high | -0% | -0.00% | -0.28 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.256% | 86.4% | 1840 |
| UNT@2004-01-02 | UNT | -0.211% | -70.9% | 1881 |
| MTDR@2012-02-02 | MTDR | 0.201% | 67.8% | 572 |
| ZONA@2004-01-02 | RPRX | -0.192% | -64.5% | 651 |
| ETM@2004-01-02 | ETM | -0.161% | -54.2% | 380 |
| CLB@2004-01-02 | CLB | -0.155% | -52.1% | 443 |
| VOG@2011-03-01 | EOX | -0.143% | -48.2% | 102 |
| LOGI@2004-01-02 | LOGI | 0.134% | 45.3% | 2104 |
| AAVL@2014-07-31 | ADVM | -0.134% | -45.2% | 620 |
| GTT@2013-06-17 | GTT | 0.132% | 44.5% | 808 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-07 | ETM@2004-01-02 | ETM | 0.03316 | -36.0% | -1.1936% | -40.3% |  |
| 2021-11-05 | ANVS@2020-01-29 | ANVS | 0.06331 | 18.1% | 1.1477% | 38.7% |  |
| 2013-10-23 | ZONA@2004-01-02 | RPRX | 0.03997 | -27.7% | -1.1086% | -37.4% |  |
| 2021-11-09 | ANVS@2020-01-29 | ANVS | 0.07196 | -14.8% | -1.0659% | -35.9% |  |
| 2015-08-03 | BKS@2004-01-02 | BKS | 0.02776 | -34.4% | -0.9557% | -32.2% |  |
| 2012-10-17 | BMI@2004-01-02 | BMI | 0.05393 | 15.1% | 0.8155% | 27.5% |  |
| 2013-07-30 | IPI@2008-04-22 | IPI | -0.02709 | -28.5% | 0.7734% | 26.1% |  |
| 2020-11-09 | MTDR@2012-02-02 | MTDR | 0.02465 | 28.4% | 0.6999% | 23.6% |  |
| 2012-11-02 | BTH@2004-01-02 | BTH | 0.04816 | -13.7% | -0.6597% | -22.3% |  |
| 2020-02-26 | CVM@2004-01-02 | CVM | 0.01895 | -33.8% | -0.6399% | -21.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.26 | -2.36 |

## Trials

Trials in this window, every evaluation counted: **31,992**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
