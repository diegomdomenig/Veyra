# r2_ow80_activist_sub5

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report (catalogue main).

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.16** |
| Sharpe, gross, unsmoothed | -0.42 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.19 / -0.43 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.14 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1278% / 36% / -337% |
| rank IC (1 session ahead), mean | -0.0062 |
| IC information ratio, annualised | -1.16 |
| IC t-stat (Newey-West, 10 lags) | -3.97 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0023 / 0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.94% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.16 | 0.01 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.42 | -0.19 |
| residual Sharpe after momentum and reversal | -0.19 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | 0.05 |
| rank IC x 100 | -0.62 | -0.08 |
| IC t-stat | -3.97 | -0.59 |
| P&L t-stat, gross, unsmoothed | -1.35 | -0.62 |
| Sharpe, gross, best-net half-life | -0.16 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.16 |
| best-net half-life | 60 | 40 |
| style R² | 0.08 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.16 | **-0.19** | -0.08 | 0.07 | 0.03 |
| unsmoothed (h0) | -0.42 | -0.43 | -0.11 | 0.07 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | -0.08 | 0.07 | -0.06 | 0.12 | -0.15 | -0.09 | -0.08 | 0.04 | 0.03 | 0.15 | 0.12 | 0.16 | -0.02 | 0.08 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | -0.42 | -2.12% | 0.56% | 4.5% |
| 2 | -0.61 | -0.37 | -1.87% | 0.47% | 3.8% |
| 5 | -0.56 | -0.34 | -1.72% | 0.43% | 3.4% |
| 10 | -0.51 | -0.30 | -1.53% | 0.40% | 3.2% |
| 20 | -0.45 | -0.24 | -1.30% | 0.36% | 2.9% |
| 40 | -0.40 | -0.18 | -1.05% | 0.32% | 2.5% |
| 60 | -0.38 | -0.16 | -0.94% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.62 | -0.64 | -0.63 | -0.68 | -0.67 | -0.69 | -0.67 | -0.66 | -0.67 | -0.64 | -0.66 | -0.65 | -0.62 | -0.62 | -0.61 | -0.63 | -0.65 | -0.66 | -0.65 | -0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.65 | -0.11 | -0.35 | -0.87 | -1.12 | -0.11 | -0.35 |
| 2013 | -0.53 | 0.96 | 0.71 | 0.91 | 0.62 | 0.96 | 0.71 |
| 2014 | -0.50 | 0.09 | -0.18 | -0.57 | -0.88 | 0.09 | -0.18 |
| 2015 | -0.75 | -0.87 | -1.13 | -0.90 | -1.21 | -0.87 | -1.13 |
| 2016 | -0.78 | 0.32 | 0.12 | -0.38 | -0.61 | 0.32 | 0.12 |
| 2017 | -0.52 | -1.50 | -1.74 | -0.64 | -0.92 | -1.50 | -1.74 |
| 2018 | -0.36 | -0.01 | -0.24 | -1.09 | -1.37 | -0.01 | -0.24 |
| 2019 | -0.41 | -0.01 | -0.23 | -0.45 | -0.73 | -0.01 | -0.23 |
| 2020 | -1.32 | -0.53 | -0.71 | -0.52 | -0.75 | -0.53 | -0.71 |
| 2021 | -0.41 | 0.11 | -0.10 | 0.14 | -0.09 | 0.11 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.16

- Top 1% of name-days: -1278% of the gross P&L (36% of the absolute contributions); top 10 names: -337%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.35% against -0.39%).
- Against the market: long side 0.20% a year (Sharpe 0.08), short side -0.58% (Sharpe -0.51; positive = its names lagged the market); long share -53%. Raw: long 8.05%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 186% | -0.73% | -0.43 | 0.21 |
| mid | 103% | -0.40% | -0.26 | 0.29 |
| high | -189% | 0.74% | 0.38 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HPQ@2004-01-02 | HPQ | 0.262% | -67.2% | 2517 |
| VG@2006-05-24 | VG | 0.255% | -65.3% | 1490 |
| PETD@2004-01-02 | PDCE | 0.252% | -64.4% | 2517 |
| MGG@2004-01-02 | MGM | 0.238% | -61.0% | 2517 |
| GME@2004-01-02 | GME | -0.197% | 50.4% | 2285 |
| URI@2004-01-02 | URI | 0.186% | -47.7% | 2517 |
| ACHC@2011-11-01 | ACHC | 0.173% | -44.3% | 2266 |
| BK@2004-01-02 | BK | 0.172% | -44.0% | 2517 |
| RYAM@2014-06-30 | RYAM | -0.169% | 43.2% | 881 |
| SQ@2015-11-19 | SQ | 0.142% | -36.4% | 1279 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01559 | 92.8% | 1.4464% | -37.1% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.02797 | 27.0% | 0.7552% | -19.4% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.01422 | 43.4% | 0.6177% | -15.8% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.01332 | -44.6% | -0.5945% | 15.2% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.01701 | 34.4% | 0.5860% | -15.0% |  |
| 2020-03-24 | MGG@2004-01-02 | MGM | 0.01759 | 33.1% | 0.5823% | -14.9% |  |
| 2020-03-16 | MGG@2004-01-02 | MGM | 0.01700 | -33.6% | -0.5715% | 14.6% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00674 | 83.9% | 0.5659% | -14.5% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.01144 | 48.9% | 0.5591% | -14.3% |  |
| 2014-08-13 | SEAS@2013-04-19 | SEAS | 0.01674 | -32.9% | -0.5501% | 14.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.42

- Top 1% of name-days: -401% of the gross P&L (45% of the absolute contributions); top 10 names: -109%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -1.25% against -1.31%).
- Against the market: long side -0.69% a year (Sharpe -0.21), short side -0.63% (Sharpe -0.46; positive = its names lagged the market); long share 52%. Raw: long 7.19%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 108% | -1.41% | -0.73 | 0.22 |
| mid | 34% | -0.44% | -0.20 | 0.30 |
| high | -42% | 0.55% | 0.24 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | 0.235% | -18.0% | 2517 |
| VG@2006-05-24 | VG | 0.199% | -15.3% | 1490 |
| URI@2004-01-02 | URI | 0.192% | -14.7% | 2517 |
| HAR@2004-01-02 |  | 0.167% | -12.8% | 1321 |
| USFD@2016-05-26 | USFD | 0.166% | -12.7% | 1155 |
| AMG@2004-01-02 | AMG | 0.165% | -12.6% | 2517 |
| TEX@2004-01-02 | TEX | -0.164% | 12.6% | 2517 |
| ACM@2007-05-10 | ACM | 0.158% | -12.1% | 2517 |
| LVLT@2004-01-02 |  | 0.155% | -11.9% | 1490 |
| ACHC@2011-11-01 | ACHC | 0.152% | -11.7% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01968 | 92.8% | 1.8255% | -14.0% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.02722 | 40.9% | 1.1122% | -8.5% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.02320 | 43.4% | 1.0079% | -7.7% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.02698 | 34.4% | 0.9292% | -7.1% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.01915 | -48.2% | -0.9235% | 7.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01208 | 74.6% | 0.9012% | -6.9% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | 0.02023 | -42.7% | -0.8644% | 6.6% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.02320 | -36.4% | -0.8444% | 6.5% |  |
| 2021-02-26 | TCDA@2018-06-28 | TCDA | 0.02468 | -30.6% | -0.7546% | 5.8% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.01657 | -43.6% | -0.7226% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.58 | -0.62 |

## Trials

Trials in this window, every evaluation counted: **70,786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
