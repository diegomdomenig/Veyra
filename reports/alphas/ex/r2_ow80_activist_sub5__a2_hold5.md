# r2_ow80_activist_sub5__a2_hold5

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, first 5 sessions.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.06 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.10 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1103% / 44% / -391% |
| rank IC (1 session ahead), mean | -0.0030 |
| IC information ratio, annualised | -0.52 |
| IC t-stat (Newey-West, 10 lags) | -0.80 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0081 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -1.19 |
| Sharpe, net of the cost model ($100M) | -3.19 |
| annual return, net of 5 bps | -1.86% |
| daily turnover | 13.1% |
| cost-model cost a year | 11.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.02% / -0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.04.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | -0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.06 | -0.22 |
| residual Sharpe after momentum and reversal | -0.06 | -0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.10 | -0.25 |
| rank IC x 100 | -0.30 | -0.14 |
| IC t-stat | -0.80 | -0.40 |
| P&L t-stat, gross, unsmoothed | -0.16 | -0.58 |
| Sharpe, gross, best-net half-life | -0.06 | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.50 |
| best-net half-life | 0 | 40 |
| style R² | 0.01 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.06 | **-0.06** | -0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | -0.06 | -0.06 | -0.00 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.01 | -0.03 | 0.01 | -0.00 | 0.00 | 0.00 | 0.01 | -0.00 | -0.02 | -0.06 | -0.01 | 0.00 | -0.01 | 0.01 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.06 | -1.86% | 1.65% | 13.1% |
| 2 | -0.70 | -0.22 | -1.92% | 1.24% | 9.9% |
| 5 | -0.86 | -0.43 | -2.49% | 1.15% | 9.1% |
| 10 | -1.01 | -0.55 | -2.48% | 0.98% | 7.7% |
| 20 | -0.81 | -0.39 | -1.72% | 0.67% | 5.3% |
| 40 | -0.79 | -0.50 | -1.47% | 0.30% | 2.4% |
| 60 | -0.85 | -0.56 | -1.57% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.30 | -0.27 | -0.16 | -0.43 | -0.62 | -0.68 | -0.53 | -0.73 | -0.79 | -0.34 | -0.36 | -0.05 | 0.34 | 0.03 | -0.52 | -0.30 | 0.35 | 0.11 | -0.11 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.21 | 1.57 | 0.94 | 1.57 | 0.94 | 1.57 | 0.94 |
| 2013 | -1.34 | -2.34 | -3.28 | -2.34 | -3.28 | -2.34 | -3.28 |
| 2014 | -0.69 | 0.83 | -0.20 | 0.83 | -0.20 | 0.83 | -0.20 |
| 2015 | -0.69 | -1.67 | -2.07 | -1.67 | -2.07 | -1.67 | -2.07 |
| 2016 | 0.89 | -0.54 | -1.90 | -0.54 | -1.90 | -0.54 | -1.90 |
| 2017 | 0.00 | 0.58 | 0.21 | 0.58 | 0.21 | 0.58 | 0.21 |
| 2018 | 1.31 | -1.00 | -1.90 | -1.00 | -1.90 | -1.00 | -1.90 |
| 2019 | -1.06 | 1.37 | 0.94 | 1.37 | 0.94 | 1.37 | 0.94 |
| 2020 | 0.01 | -0.83 | -1.46 | -0.83 | -1.46 | -0.83 | -1.46 |
| 2021 | -0.88 | 0.10 | -0.64 | 0.10 | -0.64 | 0.10 | -0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.06

- Top 1% of name-days: -1103% of the gross P&L (44% of the absolute contributions); top 10 names: -391%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.25% against -0.16%).
- Against the market: long side 0.02% a year (Sharpe 0.01), short side -0.17% (Sharpe -0.15; positive = its names lagged the market); long share -12%. Raw: long 4.18%, short -4.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 116% | -0.18% | -0.16 | 0.06 |
| mid | -114% | 0.18% | 0.08 | 0.07 |
| high | 98% | -0.15% | -0.10 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DECK@2004-01-02 | DECK | -0.424% | 269.0% | 558 |
| NKTR@2004-01-02 | NKTR | 0.397% | -251.9% | 558 |
| CMG@2006-01-26 | CMG | -0.262% | 166.1% | 558 |
| HHCw@2010-11-05 | HHC | 0.214% | -135.8% | 558 |
| OTEX@2004-01-02 | OTEX | 0.179% | -113.5% | 558 |
| AZPN@2004-01-02 | AZPN | 0.176% | -111.8% | 558 |
| PLCM@2004-01-02 | PLCM | 0.172% | -108.8% | 305 |
| SD@2007-11-06 | SD | 0.159% | -101.1% | 205 |
| AA@2004-01-02 | HWM | 0.135% | -85.5% | 558 |
| OEH@2004-01-02 | BEL | -0.130% | 82.5% | 429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | NKTR@2004-01-02 | NKTR | 0.09149 | 42.6% | 3.9014% | -247.8% |  |
| 2015-11-11 | DECK@2004-01-02 | DECK | 0.37604 | -5.4% | -2.0222% | 128.4% |  |
| 2012-02-02 | OTEX@2004-01-02 | OTEX | 0.12844 | 14.7% | 1.8868% | -119.8% |  |
| 2015-11-13 | DECK@2004-01-02 | DECK | 0.36833 | -5.0% | -1.8553% | 117.9% |  |
| 2012-02-01 | AZPN@2004-01-02 | AZPN | 0.12955 | 12.6% | 1.6329% | -103.7% |  |
| 2017-01-30 | THC@2004-01-02 | THC | 0.28787 | -5.0% | -1.4322% | 91.0% |  |
| 2019-11-25 | TIVO@2004-01-02 | TIVO | 0.16884 | 7.6% | 1.2829% | -81.5% |  |
| 2014-01-03 | PLCM@2004-01-02 | PLCM | 0.34304 | 3.6% | 1.2295% | -78.1% |  |
| 2020-05-27 | AA@2004-01-02 | HWM | 0.16208 | 7.4% | 1.1914% | -75.7% |  |
| 2020-10-28 | CMG@2006-01-26 | CMG | 0.26541 | -4.3% | -1.1468% | 72.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -0.90 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **72,032**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
