# r2_ow80_activist_sub5__any

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; no condition on the share change.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.00 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.02 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.00 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7699% / 38% / 1938% |
| rank IC (1 session ahead), mean | -0.0068 |
| IC information ratio, annualised | -1.29 |
| IC t-stat (Newey-West, 10 lags) | -4.36 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0052 / -1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.46% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.21 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.00 | 0.18 |
| residual Sharpe after momentum and reversal | 0.02 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.00 | 0.23 |
| rank IC x 100 | -0.68 | -0.14 |
| IC t-stat | -4.36 | -1.07 |
| P&L t-stat, gross, unsmoothed | 0.02 | 0.58 |
| Sharpe, gross, best-net half-life | 0.03 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | 0.02 |
| best-net half-life | 2 | 2 |
| style R² | 0.06 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.03 | **0.02** | -0.08 | 0.06 | 0.03 |
| unsmoothed (h0) | 0.00 | -0.01 | -0.08 | 0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | -0.10 | 0.09 | -0.04 | 0.05 | -0.16 | -0.06 | -0.07 | 0.03 | 0.03 | 0.13 | 0.06 | 0.15 | -0.01 | 0.06 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.00 | -0.68% | 0.44% | 3.5% |
| 2 | -0.22 | 0.03 | -0.55% | 0.38% | 3.0% |
| 5 | -0.23 | 0.01 | -0.57% | 0.35% | 2.8% |
| 10 | -0.25 | -0.01 | -0.60% | 0.33% | 2.6% |
| 20 | -0.27 | -0.03 | -0.63% | 0.30% | 2.4% |
| 40 | -0.29 | -0.05 | -0.65% | 0.28% | 2.2% |
| 60 | -0.32 | -0.08 | -0.69% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.68 | -0.68 | -0.68 | -0.70 | -0.70 | -0.70 | -0.71 | -0.71 | -0.71 | -0.70 | -0.72 | -0.72 | -0.70 | -0.71 | -0.68 | -0.69 | -0.68 | -0.68 | -0.67 | -0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.61 | -0.49 | -0.77 | -0.60 | -0.89 | -0.49 | -0.77 |
| 2013 | -0.69 | 1.49 | 1.19 | 1.43 | 1.10 | 1.49 | 1.19 |
| 2014 | -0.94 | 0.00 | -0.36 | -0.28 | -0.69 | 0.00 | -0.36 |
| 2015 | -0.78 | -1.20 | -1.49 | -1.10 | -1.42 | -1.20 | -1.49 |
| 2016 | -0.28 | -0.12 | -0.35 | -0.19 | -0.45 | -0.12 | -0.35 |
| 2017 | -0.41 | -0.92 | -1.21 | -0.85 | -1.16 | -0.92 | -1.21 |
| 2018 | -0.63 | -0.06 | -0.34 | -0.06 | -0.35 | -0.06 | -0.34 |
| 2019 | -0.44 | 0.21 | -0.06 | 0.21 | -0.08 | 0.21 | -0.06 |
| 2020 | -1.30 | 0.30 | 0.10 | 0.27 | 0.05 | 0.30 | 0.10 |
| 2021 | -0.68 | 0.79 | 0.57 | 0.82 | 0.59 | 0.79 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.03

- Top 1% of name-days: 7699% of the gross P&L (38% of the absolute contributions); top 10 names: 1938%.
- Returns clipped at ±30%: gross Sharpe 0.00 (return a year 0.01% against 0.08%).
- Against the market: long side 0.53% a year (Sharpe 0.20), short side -0.46% (Sharpe -0.35; positive = its names lagged the market); long share 710%. Raw: long 8.40%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -729% | -0.58% | -0.33 | 0.20 |
| mid | 471% | 0.37% | 0.19 | 0.30 |
| high | 358% | 0.28% | 0.16 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | 0.179% | 226.1% | 2517 |
| VG@2006-05-24 | VG | 0.170% | 215.5% | 1490 |
| AMG@2004-01-02 | AMG | 0.169% | 213.3% | 2517 |
| ACHC@2011-11-01 | ACHC | 0.168% | 212.1% | 2266 |
| URI@2004-01-02 | URI | 0.163% | 206.3% | 2517 |
| SC@2014-01-23 | SC | 0.157% | 198.5% | 1742 |
| AA@2004-01-02 | HWM | 0.142% | 179.5% | 2517 |
| SLM@2004-01-02 | SLM | 0.141% | 178.1% | 2517 |
| BK@2004-01-02 | BK | 0.126% | 158.8% | 2517 |
| CSC@2004-01-02 |  | 0.118% | 149.8% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01389 | 92.8% | 1.2883% | 163.1% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.01280 | 83.9% | 1.0735% | 135.9% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.02113 | 40.9% | 0.8633% | 109.3% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.01821 | 43.4% | 0.7910% | 100.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00928 | 74.6% | 0.6924% | 87.6% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.01820 | -36.4% | -0.6625% | -83.9% |  |
| 2020-11-09 | CHEF@2011-07-28 | CHEF | 0.01464 | 42.7% | 0.6252% | 79.1% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.01205 | -50.5% | -0.6084% | -77.0% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.01218 | -48.2% | -0.5872% | -74.3% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | 0.01391 | 42.1% | 0.5853% | 74.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.00

- Top 1% of name-days: 49702% of the gross P&L (39% of the absolute contributions); top 10 names: 12533%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.05% against 0.01%).
- Against the market: long side 0.41% a year (Sharpe 0.15), short side -0.40% (Sharpe -0.31; positive = its names lagged the market); long share 7015%. Raw: long 8.27%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4873% | -0.59% | -0.33 | 0.20 |
| mid | 3491% | 0.42% | 0.21 | 0.30 |
| high | 1482% | 0.18% | 0.10 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | 0.175% | 1449.6% | 2517 |
| VG@2006-05-24 | VG | 0.171% | 1415.9% | 1490 |
| AMG@2004-01-02 | AMG | 0.168% | 1391.9% | 2517 |
| URI@2004-01-02 | URI | 0.164% | 1357.4% | 2517 |
| ACHC@2011-11-01 | ACHC | 0.162% | 1341.3% | 2266 |
| AA@2004-01-02 | HWM | 0.147% | 1214.1% | 2517 |
| SC@2014-01-23 | SC | 0.144% | 1187.9% | 1742 |
| SLM@2004-01-02 | SLM | 0.140% | 1158.1% | 2517 |
| BK@2004-01-02 | BK | 0.126% | 1044.3% | 2517 |
| CSC@2004-01-02 |  | 0.118% | 972.3% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01389 | 92.8% | 1.2882% | 1065.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.01282 | 83.9% | 1.0753% | 889.7% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.02126 | 40.9% | 0.8686% | 718.7% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.01821 | 43.4% | 0.7911% | 654.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00909 | 74.6% | 0.6779% | 560.9% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.01821 | -36.4% | -0.6628% | -548.4% |  |
| 2020-11-09 | CHEF@2011-07-28 | CHEF | 0.01457 | 42.7% | 0.6218% | 514.5% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | 0.01202 | -50.5% | -0.6066% | -501.9% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.01214 | -48.2% | -0.5853% | -484.3% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | 0.01381 | 42.1% | 0.5813% | 480.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | -0.62 | -0.61 |

## Trials

Trials in this window, every evaluation counted: **71,353**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
