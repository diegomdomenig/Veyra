# r2_ow80_activist_sub5__z

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; z transform (Own sizes the bet).

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.14 / -0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1310% / 36% / -344% |
| rank IC (1 session ahead), mean | -0.0062 |
| IC information ratio, annualised | -1.16 |
| IC t-stat (Newey-West, 10 lags) | -3.96 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / -0.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | 0.01 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.42 | -0.20 |
| residual Sharpe after momentum and reversal | -0.19 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | 0.05 |
| rank IC x 100 | -0.62 | -0.09 |
| IC t-stat | -3.96 | -0.61 |
| P&L t-stat, gross, unsmoothed | -1.35 | -0.62 |
| Sharpe, gross, best-net half-life | -0.15 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.16 |
| best-net half-life | 60 | 40 |
| style R² | 0.08 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.15 | **-0.19** | -0.08 | 0.07 | 0.03 |
| unsmoothed (h0) | -0.42 | -0.43 | -0.11 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | -0.08 | 0.07 | -0.06 | 0.12 | -0.15 | -0.09 | -0.09 | 0.04 | 0.03 | 0.15 | 0.12 | 0.16 | -0.03 | 0.08 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.42 | -2.13% | 0.56% | 4.5% |
| 2 | -0.61 | -0.37 | -1.88% | 0.48% | 3.8% |
| 5 | -0.56 | -0.34 | -1.72% | 0.43% | 3.4% |
| 10 | -0.51 | -0.30 | -1.54% | 0.40% | 3.2% |
| 20 | -0.45 | -0.24 | -1.30% | 0.36% | 2.9% |
| 40 | -0.40 | -0.18 | -1.05% | 0.32% | 2.5% |
| 60 | -0.37 | -0.15 | -0.93% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.62 | -0.64 | -0.64 | -0.68 | -0.68 | -0.69 | -0.67 | -0.66 | -0.67 | -0.64 | -0.66 | -0.65 | -0.62 | -0.62 | -0.62 | -0.62 | -0.65 | -0.66 | -0.65 | -0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.65 | -0.11 | -0.35 | -0.88 | -1.13 | -0.11 | -0.35 |
| 2013 | -0.53 | 0.98 | 0.73 | 0.96 | 0.67 | 0.98 | 0.73 |
| 2014 | -0.48 | 0.05 | -0.22 | -0.58 | -0.89 | 0.05 | -0.22 |
| 2015 | -0.80 | -0.86 | -1.11 | -0.97 | -1.27 | -0.86 | -1.11 |
| 2016 | -0.80 | 0.35 | 0.15 | -0.33 | -0.55 | 0.35 | 0.15 |
| 2017 | -0.49 | -1.56 | -1.81 | -0.67 | -0.96 | -1.56 | -1.81 |
| 2018 | -0.34 | 0.00 | -0.22 | -1.09 | -1.37 | 0.00 | -0.22 |
| 2019 | -0.42 | -0.00 | -0.23 | -0.44 | -0.72 | -0.00 | -0.23 |
| 2020 | -1.31 | -0.51 | -0.69 | -0.52 | -0.75 | -0.51 | -0.69 |
| 2021 | -0.41 | 0.13 | -0.08 | 0.13 | -0.10 | 0.13 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.15

- Top 1% of name-days: -1310% of the gross P&L (36% of the absolute contributions); top 10 names: -344%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.34% against -0.38%).
- Against the market: long side 0.23% a year (Sharpe 0.09), short side -0.60% (Sharpe -0.53; positive = its names lagged the market); long share -62%. Raw: long 8.08%, short -8.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 190% | -0.73% | -0.42 | 0.21 |
| mid | 106% | -0.41% | -0.26 | 0.29 |
| high | -196% | 0.75% | 0.38 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HPQ@2004-01-02 | HPQ | 0.265% | -68.7% | 2517 |
| VG@2006-05-24 | VG | 0.256% | -66.5% | 1490 |
| PETD@2004-01-02 | PDCE | 0.254% | -66.0% | 2517 |
| MGG@2004-01-02 | MGM | 0.238% | -61.8% | 2517 |
| GME@2004-01-02 | GME | -0.196% | 50.8% | 2285 |
| URI@2004-01-02 | URI | 0.189% | -49.1% | 2517 |
| ACHC@2011-11-01 | ACHC | 0.174% | -45.2% | 2266 |
| BK@2004-01-02 | BK | 0.173% | -45.0% | 2517 |
| RYAM@2014-06-30 | RYAM | -0.172% | 44.6% | 881 |
| SQ@2015-11-19 | SQ | 0.144% | -37.5% | 1279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01614 | 92.8% | 1.4968% | -38.9% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.02786 | 27.0% | 0.7521% | -19.6% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.01415 | 43.4% | 0.6147% | -16.0% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.01367 | -44.6% | -0.6103% | 15.9% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00703 | 83.9% | 0.5899% | -15.3% |  |
| 2020-03-24 | MGG@2004-01-02 | MGM | 0.01780 | 33.1% | 0.5894% | -15.3% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.01691 | 34.4% | 0.5825% | -15.2% |  |
| 2020-03-16 | MGG@2004-01-02 | MGM | 0.01721 | -33.6% | -0.5786% | 15.0% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.01159 | 48.9% | 0.5668% | -14.7% |  |
| 2014-08-13 | SEAS@2013-04-19 | SEAS | 0.01688 | -32.9% | -0.5545% | 14.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.42

- Top 1% of name-days: -394% of the gross P&L (45% of the absolute contributions); top 10 names: -109%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -1.26% against -1.31%).
- Against the market: long side -0.70% a year (Sharpe -0.21), short side -0.63% (Sharpe -0.46; positive = its names lagged the market); long share 53%. Raw: long 7.18%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | -1.39% | -0.71 | 0.22 |
| mid | 37% | -0.49% | -0.22 | 0.30 |
| high | -43% | 0.56% | 0.25 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | 0.234% | -17.8% | 2517 |
| VG@2006-05-24 | VG | 0.200% | -15.2% | 1490 |
| URI@2004-01-02 | URI | 0.192% | -14.6% | 2517 |
| HAR@2004-01-02 |  | 0.170% | -13.0% | 1321 |
| TEX@2004-01-02 | TEX | -0.167% | 12.7% | 2517 |
| USFD@2016-05-26 | USFD | 0.166% | -12.7% | 1155 |
| AMG@2004-01-02 | AMG | 0.164% | -12.5% | 2517 |
| ACM@2007-05-10 | ACM | 0.158% | -12.0% | 2517 |
| LVLT@2004-01-02 |  | 0.158% | -12.0% | 1490 |
| ACHC@2011-11-01 | ACHC | 0.157% | -11.9% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01995 | 92.8% | 1.8510% | -14.1% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.02725 | 40.9% | 1.1133% | -8.5% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.02306 | 43.4% | 1.0019% | -7.6% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.01949 | -48.2% | -0.9402% | 7.2% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.02684 | 34.4% | 0.9246% | -7.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01203 | 74.6% | 0.8976% | -6.8% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | 0.02028 | -42.7% | -0.8664% | 6.6% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.02306 | -36.4% | -0.8393% | 6.4% |  |
| 2021-02-26 | TCDA@2018-06-28 | TCDA | 0.02502 | -30.6% | -0.7650% | 5.8% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.01677 | -43.6% | -0.7317% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.37 | -0.58 | -0.64 |

## Trials

Trials in this window, every evaluation counted: **70,814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
