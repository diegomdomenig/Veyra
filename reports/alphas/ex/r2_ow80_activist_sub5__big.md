# r2_ow80_activist_sub5__big

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; more liquid half at t - 1.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.24 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.16 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -890% / 37% / -292% |
| rank IC (1 session ahead), mean | -0.0068 |
| IC information ratio, annualised | -1.10 |
| IC t-stat (Newey-West, 10 lags) | -3.74 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0028 / 0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.10 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.44 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -1.09% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.68% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | 0.03 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | -0.33 | -0.06 |
| residual Sharpe after momentum and reversal | -0.24 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | 0.10 |
| rank IC x 100 | -0.68 | -0.01 |
| IC t-stat | -3.74 | -0.05 |
| P&L t-stat, gross, unsmoothed | -1.10 | -0.20 |
| Sharpe, gross, best-net half-life | -0.22 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.13 |
| best-net half-life | 60 | 10 |
| style R² | 0.09 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.22 | **-0.24** | -0.08 | 0.06 | 0.03 |
| unsmoothed (h0) | -0.33 | -0.32 | -0.09 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | -0.09 | 0.06 | -0.09 | 0.13 | -0.15 | -0.08 | -0.11 | 0.04 | 0.02 | 0.14 | 0.12 | 0.16 | -0.04 | 0.09 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | -0.33 | -1.89% | 0.61% | 4.9% |
| 2 | -0.52 | -0.28 | -1.60% | 0.50% | 4.0% |
| 5 | -0.49 | -0.26 | -1.49% | 0.45% | 3.6% |
| 10 | -0.48 | -0.26 | -1.42% | 0.41% | 3.2% |
| 20 | -0.48 | -0.26 | -1.34% | 0.36% | 2.9% |
| 40 | -0.47 | -0.25 | -1.21% | 0.32% | 2.5% |
| 60 | -0.44 | -0.22 | -1.09% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.68 | -0.69 | -0.69 | -0.72 | -0.73 | -0.73 | -0.72 | -0.74 | -0.74 | -0.71 | -0.71 | -0.72 | -0.70 | -0.73 | -0.71 | -0.73 | -0.76 | -0.75 | -0.76 | -0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.77 | -0.08 | -0.31 | -0.61 | -0.87 | -0.08 | -0.31 |
| 2013 | -0.56 | 0.86 | 0.62 | 1.09 | 0.81 | 0.86 | 0.62 |
| 2014 | -0.55 | -0.08 | -0.34 | -0.42 | -0.76 | -0.08 | -0.34 |
| 2015 | -0.86 | -0.78 | -1.04 | -1.22 | -1.56 | -0.78 | -1.04 |
| 2016 | 0.08 | -0.01 | -0.25 | -0.02 | -0.31 | -0.01 | -0.25 |
| 2017 | -0.83 | -0.93 | -1.14 | -0.61 | -0.90 | -0.93 | -1.14 |
| 2018 | -0.59 | 0.48 | 0.25 | -0.87 | -1.13 | 0.48 | 0.25 |
| 2019 | -0.69 | -0.56 | -0.78 | -0.67 | -0.96 | -0.56 | -0.78 |
| 2020 | -1.26 | -0.25 | -0.46 | -0.19 | -0.47 | -0.25 | -0.46 |
| 2021 | -0.74 | -0.71 | -0.90 | -0.10 | -0.34 | -0.71 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.22

- Top 1% of name-days: -890% of the gross P&L (37% of the absolute contributions); top 10 names: -292%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.38% against -0.55%).
- Against the market: long side 0.14% a year (Sharpe 0.05), short side -0.68% (Sharpe -0.49; positive = its names lagged the market); long share -26%. Raw: long 8.00%, short -8.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 129% | -0.71% | -0.61 | 0.14 |
| mid | 178% | -0.98% | -0.64 | 0.26 |
| high | -208% | 1.14% | 0.43 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | 0.326% | -59.6% | 2517 |
| HPQ@2004-01-02 | HPQ | 0.302% | -55.1% | 2517 |
| GME@2004-01-02 | GME | -0.286% | 52.2% | 2285 |
| URI@2004-01-02 | URI | 0.224% | -40.9% | 2517 |
| BK@2004-01-02 | BK | 0.190% | -34.6% | 2517 |
| SQ@2015-11-19 | SQ | 0.182% | -33.3% | 1279 |
| ACM@2007-05-10 | ACM | 0.175% | -31.9% | 2517 |
| AAP@2004-01-02 | AAP | 0.171% | -31.3% | 2517 |
| IACI@2004-01-02 |  | 0.161% | -29.4% | 2160 |
| LVLT@2004-01-02 |  | 0.154% | -28.1% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.02009 | 43.4% | 0.8730% | -16.0% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.01716 | -44.6% | -0.7662% | 14.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00566 | 134.8% | -0.7635% | 14.0% |  |
| 2020-03-24 | MGG@2004-01-02 | MGM | 0.02305 | 33.1% | 0.7633% | -14.0% |  |
| 2020-03-16 | MGG@2004-01-02 | MGM | 0.02243 | -33.6% | -0.7538% | 13.8% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.02028 | -36.4% | -0.7380% | 13.5% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.01475 | 48.9% | 0.7211% | -13.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00876 | 74.6% | 0.6536% | -12.0% |  |
| 2017-11-21 | SIG@2004-11-16 | SIG | 0.02039 | -30.4% | -0.6196% | 11.3% |  |
| 2018-05-01 | COMM@2013-10-25 | COMM | 0.02222 | -27.8% | -0.6179% | 11.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: -488% of the gross P&L (44% of the absolute contributions); top 10 names: -176%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.90% against -1.03%).
- Against the market: long side -0.34% a year (Sharpe -0.10), short side -0.72% (Sharpe -0.43; positive = its names lagged the market); long share 32%. Raw: long 7.56%, short -8.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | -0.91% | -0.77 | 0.15 |
| mid | 110% | -1.13% | -0.56 | 0.26 |
| high | -99% | 1.01% | 0.35 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | 0.324% | -31.6% | 2517 |
| USFD@2016-05-26 | USFD | 0.251% | -24.5% | 1155 |
| ACM@2007-05-10 | ACM | 0.239% | -23.3% | 2517 |
| URI@2004-01-02 | URI | 0.232% | -22.6% | 2517 |
| FLEX@2004-01-02 | FLEX | 0.220% | -21.5% | 2517 |
| IACI@2004-01-02 |  | 0.191% | -18.7% | 2160 |
| HAR@2004-01-02 |  | 0.184% | -18.0% | 1321 |
| GME@2004-01-02 | GME | -0.183% | 17.8% | 2285 |
| LVLT@2004-01-02 |  | 0.177% | -17.3% | 1490 |
| YHOO@2004-01-02 | AABA | 0.166% | -16.2% | 1427 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.04015 | 40.9% | 1.6403% | -16.0% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.03366 | 43.4% | 1.4627% | -14.3% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.03362 | -36.4% | -1.2235% | 11.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01483 | 74.6% | 1.1066% | -10.8% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.02288 | -48.2% | -1.1036% | 10.8% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.03172 | -33.8% | -1.0706% | 10.4% |  |
| 2020-11-09 | USFD@2016-05-26 | USFD | 0.03500 | 28.9% | 1.0132% | -9.9% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.02828 | 34.4% | 0.9742% | -9.5% |  |
| 2021-11-04 | VTIQ@2018-06-11 | NKLA | 0.04386 | 21.5% | 0.9421% | -9.2% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.02399 | -38.4% | -0.9213% | 9.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.54 | -0.57 |

## Trials

Trials in this window, every evaluation counted: **71,605**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
