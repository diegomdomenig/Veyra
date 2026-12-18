# r2_ow80_activist_sub5__a2_small_hold21

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, less liquid half, first 21 sessions.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 742% / 48% / 168% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.34 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.21 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 4.0% |
| cost-model cost a year | 2.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.90% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 47% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.07 |
| residual Sharpe after momentum and reversal | 0.11 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.03 |
| rank IC x 100 | -0.32 | -0.42 |
| IC t-stat | -1.34 | -1.73 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.19 |
| Sharpe, gross, best-net half-life | 0.01 | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.16 |
| best-net half-life | 20 | 40 |
| style R² | 0.02 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.11** | -0.02 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.11 | 0.11 | -0.02 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.01 | -0.01 | 0.06 | 0.01 | -0.08 | -0.02 | 0.02 | 0.00 | -0.03 | 0.04 | 0.01 | 0.05 | 0.00 | 0.02 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.11 | -0.92% | 1.23% | 9.7% |
| 2 | -0.44 | -0.13 | -1.56% | 0.96% | 7.7% |
| 5 | -0.53 | -0.23 | -1.86% | 0.89% | 7.1% |
| 10 | -0.37 | -0.06 | -1.21% | 0.82% | 6.5% |
| 20 | -0.23 | 0.01 | -0.73% | 0.50% | 4.0% |
| 40 | -0.25 | -0.03 | -0.66% | 0.33% | 2.6% |
| 60 | -0.31 | -0.08 | -0.79% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.36 | -0.35 | -0.46 | -0.25 | -0.14 | -0.04 | 0.12 | 0.25 | 0.15 | 0.15 | 0.21 | 0.31 | 0.11 | 0.28 | 0.18 | 0.30 | 0.18 | 0.20 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.43 | 1.28 | 0.93 | 1.28 | 0.93 | 0.58 | 0.37 |
| 2013 | -0.97 | -0.83 | -1.39 | -0.83 | -1.39 | 0.26 | 0.02 |
| 2014 | -0.23 | -0.45 | -0.83 | -0.45 | -0.83 | -0.19 | -0.41 |
| 2015 | -0.54 | 1.50 | 1.13 | 1.50 | 1.13 | 0.57 | 0.33 |
| 2016 | -0.58 | 0.12 | -0.22 | 0.12 | -0.22 | -0.22 | -0.41 |
| 2017 | -0.13 | 0.01 | -0.26 | 0.01 | -0.26 | -0.62 | -0.87 |
| 2018 | -0.25 | -0.62 | -0.99 | -0.62 | -0.99 | 0.17 | -0.16 |
| 2019 | 0.59 | 1.44 | 1.06 | 1.44 | 1.06 | 0.90 | 0.61 |
| 2020 | -0.11 | -0.60 | -0.89 | -0.60 | -0.89 | -0.09 | -0.33 |
| 2021 | -0.62 | -0.75 | -1.38 | -0.75 | -1.38 | -1.07 | -1.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: 742% of the gross P&L (48% of the absolute contributions); top 10 names: 168%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.27% against 0.42%).
- Against the market: long side 1.59% a year (Sharpe 0.42), short side -1.19% (Sharpe -0.80; positive = its names lagged the market); long share 396%. Raw: long 4.00%, short -3.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.30% | 0.10 | 0.21 |
| mid | 220% | 0.92% | 0.31 | 0.18 |
| high | -193% | -0.81% | -0.86 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCMP@2004-01-02 | CCMP | 0.572% | 136.5% | 1174 |
| NKTR@2004-01-02 | NKTR | 0.556% | 132.6% | 1174 |
| AZPN@2004-01-02 | AZPN | 0.437% | 104.1% | 1174 |
| BHE@2004-01-02 | BHE | -0.317% | -75.7% | 1174 |
| OEH@2004-01-02 | BEL | -0.309% | -73.8% | 882 |
| DBRN@2004-01-02 | ASNA | -0.258% | -61.5% | 569 |
| EXTR@2004-01-02 | EXTR | -0.239% | -57.0% | 447 |
| HI@2008-04-01 | HI | 0.223% | 53.2% | 1174 |
| ITCI@2014-01-31 | ITCI | 0.190% | 45.3% | 754 |
| TRMR@2013-06-27 | TLRA | -0.151% | -36.1% | 65 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | NKTR@2004-01-02 | NKTR | 0.09066 | 42.6% | 3.8661% | 92.3% |  |
| 2012-02-01 | AZPN@2004-01-02 | AZPN | 0.25533 | 12.6% | 3.2182% | 76.9% |  |
| 2020-06-29 | HI@2008-04-01 | HI | 0.37120 | 7.9% | 2.9353% | 70.1% |  |
| 2014-11-17 | DBRN@2004-01-02 | ASNA | 0.35230 | -8.1% | -2.8522% | -68.1% |  |
| 2020-02-18 | VG@2006-05-24 | VG | 0.13660 | 18.0% | 2.4548% | 58.6% |  |
| 2017-11-07 | OEH@2004-01-02 | BEL | 0.31270 | -7.7% | -2.3961% | -57.2% |  |
| 2016-07-28 | CCMP@2004-01-02 | CCMP | 0.32302 | 6.9% | 2.2232% | 53.1% |  |
| 2019-12-19 | TIVO@2004-01-02 | TIVO | 0.34858 | 6.1% | 2.1427% | 51.2% |  |
| 2016-06-24 | IBKR@2007-05-04 | IBKR | 0.38298 | -5.5% | -2.1067% | -50.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.02298 | 86.9% | 1.9963% | 47.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.45 | -0.59 |

## Trials

Trials in this window, every evaluation counted: **72,368**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
