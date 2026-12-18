# r2_ow80_activist_sub5__hold63

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; only the first 63 sessions after each 13F report.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.18** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.22 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.17 / -0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1090% / 36% / -295% |
| rank IC (1 session ahead), mean | -0.0063 |
| IC information ratio, annualised | -1.16 |
| IC t-stat (Newey-West, 10 lags) | -3.98 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -1.00% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / -0.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.18 | -0.01 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.44 | -0.21 |
| residual Sharpe after momentum and reversal | -0.22 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.17 | 0.02 |
| rank IC x 100 | -0.63 | -0.08 |
| IC t-stat | -3.98 | -0.55 |
| P&L t-stat, gross, unsmoothed | -1.40 | -0.67 |
| Sharpe, gross, best-net half-life | -0.18 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.19 |
| best-net half-life | 60 | 40 |
| style R² | 0.08 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.18 | **-0.22** | -0.08 | 0.07 | 0.03 |
| unsmoothed (h0) | -0.44 | -0.45 | -0.11 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.02 | -0.08 | 0.07 | -0.06 | 0.12 | -0.14 | -0.08 | -0.08 | 0.04 | 0.03 | 0.14 | 0.12 | 0.16 | -0.02 | 0.08 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.44 | -2.32% | 0.69% | 5.5% |
| 2 | -0.60 | -0.36 | -1.85% | 0.49% | 3.9% |
| 5 | -0.57 | -0.34 | -1.72% | 0.44% | 3.5% |
| 10 | -0.52 | -0.30 | -1.55% | 0.40% | 3.2% |
| 20 | -0.47 | -0.25 | -1.34% | 0.36% | 2.9% |
| 40 | -0.42 | -0.21 | -1.11% | 0.32% | 2.5% |
| 60 | -0.40 | -0.18 | -1.00% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.63 | -0.64 | -0.64 | -0.68 | -0.65 | -0.69 | -0.68 | -0.68 | -0.67 | -0.63 | -0.68 | -0.65 | -0.63 | -0.63 | -0.62 | -0.65 | -0.64 | -0.67 | -0.65 | -0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.65 | -0.11 | -0.34 | -0.84 | -1.09 | -0.11 | -0.34 |
| 2013 | -0.52 | 0.92 | 0.68 | 0.82 | 0.49 | 0.92 | 0.68 |
| 2014 | -0.45 | 0.07 | -0.20 | -0.47 | -0.84 | 0.07 | -0.20 |
| 2015 | -0.78 | -0.87 | -1.13 | -0.88 | -1.24 | -0.87 | -1.13 |
| 2016 | -0.73 | 0.31 | 0.11 | -0.53 | -0.79 | 0.31 | 0.11 |
| 2017 | -0.58 | -1.49 | -1.74 | -0.66 | -1.00 | -1.49 | -1.74 |
| 2018 | -0.34 | -0.23 | -0.46 | -1.49 | -1.77 | -0.23 | -0.46 |
| 2019 | -0.38 | -0.00 | -0.23 | -0.49 | -0.82 | -0.00 | -0.23 |
| 2020 | -1.40 | -0.53 | -0.71 | -0.29 | -0.56 | -0.53 | -0.71 |
| 2021 | -0.44 | 0.12 | -0.09 | 0.26 | -0.02 | 0.12 | -0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.18

- Top 1% of name-days: -1090% of the gross P&L (36% of the absolute contributions); top 10 names: -295%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.41% against -0.45%).
- Against the market: long side 0.13% a year (Sharpe 0.05), short side -0.57% (Sharpe -0.50; positive = its names lagged the market); long share -28%. Raw: long 7.98%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 170% | -0.77% | -0.45 | 0.21 |
| mid | 94% | -0.42% | -0.28 | 0.29 |
| high | -164% | 0.74% | 0.38 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HPQ@2004-01-02 | HPQ | 0.265% | -58.6% | 2517 |
| VG@2006-05-24 | VG | 0.257% | -56.8% | 1490 |
| PETD@2004-01-02 | PDCE | 0.252% | -55.7% | 2517 |
| MGG@2004-01-02 | MGM | 0.240% | -53.3% | 2517 |
| GME@2004-01-02 | GME | -0.189% | 41.9% | 2285 |
| URI@2004-01-02 | URI | 0.187% | -41.4% | 2517 |
| ACHC@2011-11-01 | ACHC | 0.174% | -38.6% | 2266 |
| BK@2004-01-02 | BK | 0.172% | -38.2% | 2517 |
| RYAM@2014-06-30 | RYAM | -0.169% | 37.4% | 881 |
| SQ@2015-11-19 | SQ | 0.145% | -32.1% | 1279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01580 | 92.8% | 1.4653% | -32.5% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.02805 | 27.0% | 0.7573% | -16.8% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.01391 | 43.4% | 0.6045% | -13.4% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.01331 | -44.6% | -0.5943% | 13.2% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.01705 | 34.4% | 0.5871% | -13.0% |  |
| 2020-03-24 | MGG@2004-01-02 | MGM | 0.01770 | 33.1% | 0.5861% | -13.0% |  |
| 2020-03-16 | MGG@2004-01-02 | MGM | 0.01708 | -33.6% | -0.5740% | 12.7% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00676 | 83.9% | 0.5669% | -12.6% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.01154 | 48.9% | 0.5641% | -12.5% |  |
| 2014-08-13 | SEAS@2013-04-19 | SEAS | 0.01685 | -32.9% | -0.5537% | 12.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: -371% of the gross P&L (45% of the absolute contributions); top 10 names: -101%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -1.33% against -1.37%).
- Against the market: long side -0.78% a year (Sharpe -0.24), short side -0.61% (Sharpe -0.44; positive = its names lagged the market); long share 56%. Raw: long 7.12%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | -1.46% | -0.76 | 0.22 |
| mid | 14% | -0.19% | -0.09 | 0.30 |
| high | -20% | 0.27% | 0.12 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | 0.227% | -16.5% | 2515 |
| VG@2006-05-24 | VG | 0.201% | -14.6% | 1488 |
| URI@2004-01-02 | URI | 0.187% | -13.6% | 2515 |
| PCG@2004-01-02 | PCG | -0.174% | 12.7% | 2515 |
| HAR@2004-01-02 |  | 0.171% | -12.4% | 1321 |
| AMG@2004-01-02 | AMG | 0.169% | -12.3% | 2515 |
| USFD@2016-05-26 | USFD | 0.159% | -11.6% | 1153 |
| NFLX@2004-01-02 | NFLX | 0.151% | -11.0% | 2515 |
| LVLT@2004-01-02 |  | 0.150% | -10.9% | 1489 |
| ACOR@2006-02-10 | ACOR | 0.149% | -10.8% | 1928 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01968 | 92.8% | 1.8255% | -13.3% |  |
| 2018-11-15 | PCG@2004-01-02 | PCG | 0.04377 | -30.7% | -1.3426% | 9.8% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.02722 | 40.9% | 1.1122% | -8.1% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.02320 | 43.4% | 1.0079% | -7.3% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.01971 | -48.2% | -0.9507% | 6.9% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.02698 | 34.4% | 0.9292% | -6.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01208 | 74.6% | 0.9012% | -6.6% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | 0.02023 | -42.7% | -0.8644% | 6.3% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.02320 | -36.4% | -0.8444% | 6.2% |  |
| 2020-11-16 | NAVI@2014-05-01 | NAVI | 0.31382 | 2.4% | 0.7558% | -5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.39 | -0.57 | -0.62 |

## Trials

Trials in this window, every evaluation counted: **71,535**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
