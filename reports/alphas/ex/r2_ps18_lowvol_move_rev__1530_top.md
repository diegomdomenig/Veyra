# r2_ps18_lowvol_move_rev__1530_top

PS18 main at 15:30, more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.70 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.99 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 73% / 15% / 2% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.61 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.39 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 23.2% |
| cost-model cost a year | 4.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.53% / 1.75% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.63 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.46 | 0.15 |
| residual Sharpe after momentum and reversal | 0.70 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.65 |
| rank IC x 100 | 0.17 | 0.24 |
| IC t-stat | 1.61 | 1.77 |
| P&L t-stat, gross, unsmoothed | 1.39 | 0.52 |
| Sharpe, gross, best-net half-life | 0.84 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.61 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.97 | **0.70** | -0.11 | 0.87 | 0.73 |
| unsmoothed (h0) | 0.46 | -0.04 | 0.00 | 0.60 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | 0.07 | -0.08 | 0.07 | 0.24 | -0.24 | -0.69 | -0.07 | -0.25 | 0.14 | 0.24 | 0.15 | 0.16 | -0.03 | 0.61 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.41 | 0.46 | -8.68% | 10.09% | 80.1% |
| 2 | -0.65 | 0.94 | -2.48% | 5.81% | 46.1% |
| 5 | -0.13 | 0.97 | -0.50% | 4.02% | 31.9% |
| 10 | 0.02 | 0.84 | 0.09% | 2.93% | 23.2% |
| 20 | -0.04 | 0.56 | -0.14% | 2.09% | 16.6% |
| 40 | -0.17 | 0.25 | -0.71% | 1.48% | 11.7% |
| 60 | -0.27 | 0.08 | -1.15% | 1.21% | 9.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.12 | 0.10 | 0.07 | 0.03 | 0.12 | 0.04 | -0.04 | -0.11 | -0.03 | 0.07 | 0.06 | -0.02 | -0.16 | -0.15 | -0.02 | 0.03 | -0.01 | -0.09 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.78 | -0.27 | 0.83 | -5.25 | 1.96 | 0.58 |
| 2013 | 0.17 | 2.37 | 0.10 | 0.64 | -6.00 | 1.83 | 0.27 |
| 2014 | 0.09 | -0.55 | -2.07 | -0.86 | -5.00 | -0.92 | -1.96 |
| 2015 | 0.49 | 0.25 | -1.14 | 1.10 | -2.93 | -0.37 | -1.31 |
| 2016 | 0.01 | 1.23 | -0.29 | 0.72 | -2.89 | 1.59 | 0.45 |
| 2017 | 0.23 | 2.33 | 0.21 | 1.28 | -4.04 | 2.05 | 0.50 |
| 2018 | 0.18 | 0.74 | -0.94 | 0.88 | -3.75 | 0.54 | -0.64 |
| 2019 | -0.10 | 1.38 | -0.22 | -0.71 | -4.54 | 2.23 | 0.99 |
| 2020 | 0.60 | 1.69 | 1.17 | 1.52 | 0.19 | 1.18 | 0.79 |
| 2021 | -0.18 | 0.43 | -0.37 | -0.59 | -2.66 | 0.55 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.97

- Top 1% of name-days: 73% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.77% against 3.77%).
- Against the market: long side 1.89% a year (Sharpe 0.70), short side 1.89% (Sharpe 0.77; positive = its names lagged the market); long share 50%. Raw: long 9.76%, short -5.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.04 | 0.00 |
| mid | 43% | 1.63% | 1.08 | 0.35 |
| high | 57% | 2.14% | 0.76 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.049% | -1.3% | 1007 |
| MUR@2004-01-02 | MUR | 0.049% | 1.3% | 2517 |
| SPN@2004-01-02 | SPN | 0.047% | 1.2% | 1761 |
| RH@2012-11-02 | RH | -0.046% | -1.2% | 2054 |
| WFR@2004-01-02 | SUNE | 0.044% | 1.2% | 669 |
| CLF@2004-01-02 | CLF | -0.043% | -1.2% | 2219 |
| NBL@2004-01-02 |  | 0.043% | 1.1% | 2224 |
| UAUA@2006-02-02 | UAL | 0.042% | 1.1% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.041% | -1.1% | 2341 |
| CAKE@2004-01-02 | CAKE | 0.041% | 1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00108 | 295.4% | 0.3182% | 0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00241 | 95.2% | -0.2299% | -0.6% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00277 | 73.1% | 0.2026% | 0.5% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00300 | 65.5% | -0.1968% | -0.5% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | -0.00470 | -39.4% | 0.1850% | 0.5% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00305 | 59.9% | 0.1827% | 0.5% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00364 | 50.1% | 0.1824% | 0.5% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00354 | -48.7% | -0.1722% | -0.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00176 | 97.6% | 0.1720% | 0.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00200 | -84.5% | 0.1687% | 0.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.74% against 1.66%).
- Against the market: long side 0.46% a year (Sharpe 0.18), short side 1.20% (Sharpe 0.50; positive = its names lagged the market); long share 28%. Raw: long 8.35%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 41% | 0.67% | 0.45 | 0.34 |
| high | 59% | 0.99% | 0.40 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.079% | -4.8% | 2249 |
| TWLO@2016-06-23 | TWLO | -0.053% | -3.2% | 1132 |
| AMC@2013-12-18 | AMC | -0.047% | -2.8% | 559 |
| IMMU@2004-01-02 |  | -0.047% | -2.8% | 730 |
| PBYI@2012-10-19 | PBYI | 0.046% | 2.8% | 1276 |
| CAKE@2004-01-02 | CAKE | 0.044% | 2.7% | 2445 |
| SEAS@2013-04-19 | SEAS | -0.044% | -2.7% | 1327 |
| AVAN@2008-04-07 | CLDX | -0.041% | -2.5% | 659 |
| FB@2012-05-18 | FB | 0.037% | 2.2% | 2161 |
| NUS@2004-01-02 | NUS | -0.037% | -2.2% | 1744 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00188 | 295.4% | 0.5568% | 3.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00362 | 68.6% | -0.2486% | -1.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00234 | 103.9% | -0.2436% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00246 | 95.2% | -0.2344% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00196 | 98.0% | -0.1925% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00140 | 134.8% | -0.1888% | -1.1% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00272 | 67.6% | -0.1841% | -1.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00246 | 74.6% | -0.1833% | -1.1% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00371 | -48.0% | -0.1781% | -1.1% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00241 | 72.9% | -0.1758% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.06 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **19,420**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
