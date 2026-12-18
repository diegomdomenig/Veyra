# r2_pr20_semibeta_spread__c_xret_w126

As __c_xret over 126 sessions (plateau check).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.12** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.21 / 1.09 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.06 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0063 |
| IC information ratio, annualised | 1.68 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.73 |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.24 |
| annual return, net of 5 bps | 1.88% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 2.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.12 | 0.97 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.02 | 0.84 |
| residual Sharpe after momentum and reversal | 1.21 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.89 |
| rank IC x 100 | 0.63 | 0.54 |
| IC t-stat | 2.33 | 1.85 |
| P&L t-stat, gross, unsmoothed | 1.42 | 1.20 |
| Sharpe, gross, best-net half-life | 1.12 | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.73 | 0.61 |
| best-net half-life | 2 | 5 |
| style R² | 0.52 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.12 | **1.21** | 0.31 | 0.09 | 0.39 |
| unsmoothed (h0) | 1.02 | 1.09 | 0.32 | 0.11 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.03 | 0.02 | -0.08 | -0.04 | 0.65 | -0.06 | 0.17 | 0.06 | 0.00 | 0.06 | 0.21 | 0.07 | 0.16 | 0.52 | 0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 1.02 | 0.96% | 1.45% | 11.5% |
| 2 | 0.73 | 1.12 | 1.88% | 0.74% | 5.9% |
| 5 | 0.70 | 1.02 | 1.77% | 0.56% | 4.5% |
| 10 | 0.58 | 0.87 | 1.47% | 0.47% | 3.8% |
| 20 | 0.44 | 0.71 | 1.11% | 0.42% | 3.4% |
| 40 | 0.24 | 0.49 | 0.60% | 0.39% | 3.1% |
| 60 | 0.11 | 0.36 | 0.29% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.63 | 0.65 | 0.71 | 0.74 | 0.69 | 0.70 | 0.70 | 0.61 | 0.59 | 0.62 | 0.60 | 0.55 | 0.54 | 0.48 | 0.49 | 0.50 | 0.46 | 0.48 | 0.44 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.64 | 1.26 | 0.87 | 1.17 | 0.51 | 1.26 | 0.87 |
| 2023 | 0.62 | 0.96 | 0.57 | 0.86 | 0.20 | 0.96 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.12

- Top 1% of name-days: -1% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.72% against 2.87%).
- Against the market: long side 0.76% a year (Sharpe 0.43), short side 2.14% (Sharpe 0.91; positive = its names lagged the market); long share 26%. Raw: long 1.66%, short 1.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.76% | 0.56 | 0.35 |
| mid | 83% | 2.38% | 1.95 | 0.34 |
| high | -10% | -0.28% | -0.21 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.144% | 5.0% | 481 |
| MOTV@2021-02-01 | FRGE | 0.133% | 4.6% | 64 |
| SI@2019-11-07 | SI | -0.130% | -4.5% | 314 |
| SNTA@2007-02-06 | MDGL | 0.125% | 4.4% | 501 |
| FRC@2010-12-09 |  | 0.119% | 4.1% | 333 |
| USM@2004-01-02 | USM | 0.109% | 3.8% | 501 |
| NFE@2019-01-31 | NFE | -0.108% | -3.8% | 501 |
| XMTR@2021-06-30 | XMTR | -0.108% | -3.8% | 362 |
| RXDX@2021-03-12 |  | 0.107% | 3.7% | 187 |
| STPK@2020-10-08 | STEM | -0.107% | -3.7% | 417 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00079 | 268.1% | 0.2109% | 3.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00076 | 259.7% | 0.1986% | 3.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00099 | 165.7% | 0.1634% | 2.9% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00130 | 118.4% | -0.1533% | -2.7% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00169 | 81.7% | -0.1384% | -2.4% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00139 | 92.9% | 0.1293% | 2.3% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00142 | 87.8% | 0.1247% | 2.2% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00130 | 82.0% | -0.1067% | -1.9% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00094 | 109.2% | 0.1022% | 1.8% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00138 | 66.5% | 0.0918% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.02

- Top 1% of name-days: -7% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.54% against 2.66%).
- Against the market: long side 0.69% a year (Sharpe 0.39), short side 1.98% (Sharpe 0.84; positive = its names lagged the market); long share 26%. Raw: long 1.60%, short 1.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.80% | 0.60 | 0.35 |
| mid | 83% | 2.21% | 1.78 | 0.34 |
| high | -13% | -0.35% | -0.27 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.138% | 5.2% | 481 |
| MOTV@2021-02-01 | FRGE | 0.128% | 4.8% | 64 |
| SI@2019-11-07 | SI | -0.126% | -4.7% | 314 |
| RDFN@2017-07-28 | RDFN | 0.116% | 4.4% | 420 |
| MSTR@2004-01-02 | MSTR | -0.113% | -4.2% | 501 |
| USM@2004-01-02 | USM | 0.110% | 4.1% | 501 |
| NFE@2019-01-31 | NFE | -0.110% | -4.1% | 501 |
| XMTR@2021-06-30 | XMTR | -0.105% | -4.0% | 362 |
| FRC@2010-12-09 |  | 0.105% | 3.9% | 333 |
| RXDX@2021-03-12 |  | 0.103% | 3.9% | 185 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00071 | 259.7% | 0.1848% | 3.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00096 | 165.7% | 0.1586% | 3.0% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00131 | 118.4% | -0.1552% | -2.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00057 | 268.1% | 0.1540% | 2.9% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | -0.00164 | 81.7% | -0.1336% | -2.5% |  |
| 2023-08-04 | USM@2004-01-02 | USM | 0.00142 | 92.9% | 0.1316% | 2.5% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00143 | 87.8% | 0.1258% | 2.4% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00134 | 82.0% | -0.1098% | -2.1% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00097 | 109.2% | 0.1056% | 2.0% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | 0.00134 | 66.5% | 0.0893% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.75 | 0.69 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **624**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
