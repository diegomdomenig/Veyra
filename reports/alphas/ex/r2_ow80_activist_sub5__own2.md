# r2_ow80_activist_sub5__own2

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; Own floor 2%.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.35** |
| Sharpe, gross, unsmoothed | -0.55 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.32 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.28 / -0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -399% / 42% / -104% |
| rank IC (1 session ahead), mean | -0.0068 |
| IC information ratio, annualised | -1.16 |
| IC t-stat (Newey-West, 10 lags) | -3.90 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.54 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -1.67% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.28% / -0.78% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.35 | -0.27 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.55 | -0.37 |
| residual Sharpe after momentum and reversal | -0.32 | -0.26 |
| Sharpe, gross, returns clipped at ±30% | -0.28 | -0.19 |
| rank IC x 100 | -0.68 | -0.25 |
| IC t-stat | -3.90 | -1.59 |
| P&L t-stat, gross, unsmoothed | -1.74 | -1.16 |
| Sharpe, gross, best-net half-life | -0.35 | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.41 |
| best-net half-life | 60 | 40 |
| style R² | 0.09 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.35 | **-0.32** | -0.11 | 0.02 | 0.03 |
| unsmoothed (h0) | -0.55 | -0.51 | -0.15 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.06 | 0.08 | -0.09 | 0.14 | -0.16 | 0.00 | -0.13 | 0.07 | 0.05 | 0.17 | 0.12 | 0.16 | -0.06 | 0.09 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | -0.55 | -3.01% | 0.61% | 4.8% |
| 2 | -0.70 | -0.50 | -2.69% | 0.51% | 4.1% |
| 5 | -0.69 | -0.50 | -2.63% | 0.47% | 3.7% |
| 10 | -0.67 | -0.48 | -2.50% | 0.43% | 3.4% |
| 20 | -0.61 | -0.43 | -2.18% | 0.39% | 3.1% |
| 40 | -0.55 | -0.37 | -1.81% | 0.35% | 2.7% |
| 60 | -0.54 | -0.35 | -1.67% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.68 | -0.67 | -0.68 | -0.76 | -0.76 | -0.76 | -0.74 | -0.74 | -0.73 | -0.70 | -0.72 | -0.73 | -0.72 | -0.74 | -0.74 | -0.74 | -0.74 | -0.73 | -0.70 | -0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.70 | 0.07 | -0.15 | 0.27 | 0.02 | 0.07 | -0.15 |
| 2013 | -0.67 | -0.01 | -0.22 | 0.21 | -0.05 | -0.01 | -0.22 |
| 2014 | -0.64 | -0.62 | -0.84 | -0.77 | -1.05 | -0.62 | -0.84 |
| 2015 | -0.83 | -0.91 | -1.12 | -1.36 | -1.62 | -0.91 | -1.12 |
| 2016 | -0.82 | -0.07 | -0.26 | -1.04 | -1.26 | -0.07 | -0.26 |
| 2017 | -0.96 | -1.89 | -2.10 | -0.59 | -0.85 | -1.89 | -2.10 |
| 2018 | 0.08 | 0.24 | 0.07 | -0.49 | -0.69 | 0.24 | 0.07 |
| 2019 | -0.07 | -0.55 | -0.72 | -1.25 | -1.44 | -0.55 | -0.72 |
| 2020 | -1.41 | -0.85 | -1.02 | -1.29 | -1.51 | -0.85 | -1.02 |
| 2021 | -0.76 | 0.82 | 0.66 | 0.63 | 0.46 | 0.82 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.35

- Top 1% of name-days: -399% of the gross P&L (42% of the absolute contributions); top 10 names: -104%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.86% against -1.10%).
- Against the market: long side -0.28% a year (Sharpe -0.09), short side -0.78% (Sharpe -0.53; positive = its names lagged the market); long share 26%. Raw: long 7.54%, short -8.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 141% | -1.54% | -0.81 | 0.22 |
| mid | 32% | -0.36% | -0.19 | 0.29 |
| high | -73% | 0.80% | 0.29 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VG@2006-05-24 | VG | 0.454% | -41.3% | 1490 |
| MGG@2004-01-02 | MGM | 0.395% | -36.0% | 2517 |
| GME@2004-01-02 | GME | -0.362% | 33.0% | 2285 |
| RYAM@2014-06-30 | RYAM | -0.316% | 28.8% | 881 |
| URI@2004-01-02 | URI | 0.298% | -27.1% | 2517 |
| SQ@2015-11-19 | SQ | 0.250% | -22.8% | 1279 |
| ACM@2007-05-10 | ACM | 0.227% | -20.7% | 2517 |
| BK@2004-01-02 | BK | 0.207% | -18.9% | 2517 |
| PAH@2014-01-23 | ESI | -0.198% | 18.0% | 1742 |
| AMG@2004-01-02 | AMG | 0.184% | -16.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-22 | VG@2006-05-24 | VG | 0.05226 | 27.0% | 1.4111% | -12.9% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.02538 | 43.4% | 1.1026% | -10.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01430 | 74.6% | 1.0666% | -9.7% |  |
| 2019-05-09 | RYAM@2014-06-30 | RYAM | 0.02965 | -33.7% | -0.9991% | 9.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00726 | 134.8% | -0.9794% | 8.9% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.02563 | -36.4% | -0.9327% | 8.5% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.01897 | 48.9% | 0.9272% | -8.5% |  |
| 2020-03-24 | MGG@2004-01-02 | MGM | 0.02778 | 33.1% | 0.9199% | -8.4% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.02097 | -43.6% | -0.9148% | 8.3% |  |
| 2020-03-16 | MGG@2004-01-02 | MGM | 0.02648 | -33.6% | -0.8901% | 8.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.55

- Top 1% of name-days: -184% of the gross P&L (50% of the absolute contributions); top 10 names: -87%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -1.94% against -2.16%).
- Against the market: long side -1.16% a year (Sharpe -0.28), short side -1.00% (Sharpe -0.54; positive = its names lagged the market); long share 54%. Raw: long 6.70%, short -8.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | -1.98% | -0.87 | 0.23 |
| mid | 30% | -0.64% | -0.27 | 0.30 |
| high | -22% | 0.47% | 0.15 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | 0.384% | -17.8% | 2517 |
| AMG@2004-01-02 | AMG | 0.343% | -15.9% | 2517 |
| URI@2004-01-02 | URI | 0.309% | -14.3% | 2517 |
| VG@2006-05-24 | VG | 0.288% | -13.4% | 1490 |
| USFD@2016-05-26 | USFD | 0.284% | -13.2% | 1155 |
| GME@2004-01-02 | GME | -0.280% | 13.0% | 2285 |
| KBR@2006-11-16 | KBR | 0.271% | -12.6% | 2517 |
| ACM@2007-05-10 | ACM | 0.264% | -12.2% | 2517 |
| HAR@2004-01-02 |  | 0.261% | -12.1% | 1321 |
| RYAM@2014-06-30 | RYAM | -0.256% | 11.9% | 881 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.03516 | 74.6% | 2.6224% | -12.2% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.05002 | 43.4% | 2.1735% | -10.1% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.05007 | -36.4% | -1.8225% | 8.5% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.03084 | -52.4% | -1.6150% | 7.5% |  |
| 2021-02-26 | TCDA@2018-06-28 | TCDA | 0.04376 | -30.6% | -1.3379% | 6.2% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.03059 | -43.6% | -1.3344% | 6.2% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | 0.03108 | -42.7% | -1.3280% | 6.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00975 | 134.8% | -1.3150% | 6.1% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.04796 | 27.0% | 1.2949% | -6.0% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.03478 | 34.4% | 1.1978% | -5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.65 | -0.80 |

## Trials

Trials in this window, every evaluation counted: **71,185**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
