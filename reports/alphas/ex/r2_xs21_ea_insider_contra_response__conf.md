# r2_xs21_ea_insider_contra_response__conf

Insider owner-days (officers and directors who are people, no 10b5-1 flag, >= $10,000) known in K - a in [2, 15] after an earnings release a (XS18's SEC events); R = sign(EAR2) if |EAR2| / sigma63 >= 1, else sign(SEC surprise S); confirming buys (R > 0) x = ln(1 + bps) (1 + |EAR2| / sigma63 / 3), DEC(x, 40) (catalogue (d), the comparison).

Family XS, catalogue idea XS21; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1197% / 38% / -20% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.66 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.52 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 6.5% |
| cost-model cost a year | 3.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / -0.53% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.32 |
| residual Sharpe after momentum and reversal | 0.20 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.37 |
| rank IC x 100 | 0.12 | 0.02 |
| IC t-stat | 0.66 | 0.13 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.90 |
| Sharpe, gross, best-net half-life | 0.08 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.26 |
| best-net half-life | 5 | 2 |
| style R² | 0.06 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.20** | -0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.16 | 0.20 | -0.02 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.01 | -0.07 | -0.03 | 0.03 | 0.01 | -0.08 | 0.01 | -0.18 | 0.05 | 0.06 | 0.09 | 0.14 | 0.16 | -0.02 | 0.06 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.16 | -1.08% | 1.20% | 9.5% |
| 2 | -0.50 | 0.06 | -1.01% | 0.93% | 7.4% |
| 5 | -0.42 | 0.08 | -0.87% | 0.82% | 6.5% |
| 10 | -0.51 | -0.13 | -1.09% | 0.57% | 4.6% |
| 20 | -0.57 | -0.23 | -1.12% | 0.42% | 3.3% |
| 40 | -0.54 | -0.21 | -0.96% | 0.34% | 2.7% |
| 60 | -0.56 | -0.23 | -0.95% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.16 | 0.21 | 0.12 | 0.08 | 0.14 | 0.12 | 0.13 | 0.08 | 0.21 | 0.20 | 0.06 | 0.06 | -0.01 | 0.01 | -0.01 | -0.07 | -0.16 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 1.06 | 0.30 | 1.06 | 0.30 | 0.92 | 0.40 |
| 2013 | -0.05 | 2.54 | 1.74 | 2.54 | 1.74 | 0.84 | 0.38 |
| 2014 | 0.74 | -1.89 | -2.63 | -1.89 | -2.63 | -1.36 | -1.87 |
| 2015 | -1.00 | -0.69 | -1.35 | -0.69 | -1.35 | -0.30 | -0.75 |
| 2016 | -0.29 | 0.18 | -0.58 | 0.18 | -0.58 | 0.35 | -0.18 |
| 2017 | 0.39 | 0.55 | -0.22 | 0.55 | -0.22 | 0.39 | -0.20 |
| 2018 | 0.51 | 0.41 | -0.43 | 0.41 | -0.43 | -0.88 | -1.47 |
| 2019 | 0.48 | 1.77 | 1.09 | 1.77 | 1.09 | 1.54 | 1.05 |
| 2020 | 0.60 | -2.55 | -3.14 | -2.55 | -3.14 | -1.73 | -2.17 |
| 2021 | -0.08 | 1.96 | 1.21 | 1.96 | 1.21 | 1.58 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: 1197% of the gross P&L (38% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.48% against 0.32%).
- Against the market: long side 0.55% a year (Sharpe 0.21), short side -0.24% (Sharpe -0.14; positive = its names lagged the market); long share 179%. Raw: long 5.90%, short -5.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | 0.33% | 0.25 | 0.26 |
| mid | -95% | -0.30% | -0.20 | 0.25 |
| high | 91% | 0.29% | 0.26 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REXX@2007-07-25 | REXX | -0.259% | -81.8% | 623 |
| SAVE@2011-05-26 | SAVE | -0.118% | -37.3% | 1904 |
| VRX@2004-01-02 | BHC | 0.102% | 32.1% | 1967 |
| LCI@2004-01-02 | LCI | -0.098% | -30.9% | 1356 |
| OSTK@2004-01-02 | OSTK | 0.082% | 26.0% | 1702 |
| AKS@2004-01-02 | AKS | -0.080% | -25.1% | 679 |
| CLNE@2007-05-25 | CLNE | 0.078% | 24.6% | 861 |
| AXK@2004-01-02 | AXDX | 0.077% | 24.4% | 1034 |
| MTDR@2012-02-02 | MTDR | 0.077% | 24.3% | 1585 |
| CORT@2004-04-14 | CORT | 0.077% | 24.1% | 923 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00408 | 146.0% | 0.5964% | 18.8% |  |
| 2020-11-09 | FHB@2016-08-04 | FHB | 0.02155 | 24.7% | 0.5331% | 16.8% |  |
| 2019-05-01 | ENPH@2012-03-30 | ENPH | 0.01577 | 29.3% | 0.4617% | 14.6% |  |
| 2020-03-09 | PVAC@2016-12-28 | PVAC | 0.00855 | -48.9% | -0.4183% | -13.2% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.00854 | -48.2% | -0.4118% | -13.0% |  |
| 2015-10-20 | HZNP@2011-07-28 | HZNP | 0.01840 | -20.0% | -0.3676% | -11.6% |  |
| 2020-11-09 | TCBI@2004-01-02 | TCBI | 0.02152 | 16.7% | 0.3597% | 11.4% |  |
| 2015-11-05 | LCI@2004-01-02 | LCI | 0.02165 | -16.3% | -0.3536% | -11.2% |  |
| 2018-05-09 | SUP@2004-01-02 | SUP | 0.01516 | 22.9% | 0.3477% | 11.0% |  |
| 2017-12-05 | RVNC@2014-02-06 | RVNC | 0.01011 | 33.7% | 0.3402% | 10.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.12 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **43,122**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
