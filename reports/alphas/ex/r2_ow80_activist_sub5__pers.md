# r2_ow80_activist_sub5__pers

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; 13D reporting-person names also matched to 13F.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.17 / -0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.15 / -0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1440% / 35% / -329% |
| rank IC (1 session ahead), mean | -0.0060 |
| IC information ratio, annualised | -1.16 |
| IC t-stat (Newey-West, 10 lags) | -3.90 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.70% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.45 | -0.26 |
| residual Sharpe after momentum and reversal | -0.17 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | 0.05 |
| rank IC x 100 | -0.60 | -0.12 |
| IC t-stat | -3.90 | -0.94 |
| P&L t-stat, gross, unsmoothed | -1.47 | -0.82 |
| Sharpe, gross, best-net half-life | -0.15 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.17 |
| best-net half-life | 60 | 40 |
| style R² | 0.09 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.15 | **-0.17** | -0.09 | 0.07 | 0.04 |
| unsmoothed (h0) | -0.45 | -0.46 | -0.11 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.09 | 0.07 | -0.06 | 0.13 | -0.18 | -0.09 | -0.10 | 0.04 | 0.04 | 0.15 | 0.12 | 0.17 | -0.03 | 0.09 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.45 | -2.17% | 0.56% | 4.5% |
| 2 | -0.65 | -0.41 | -1.94% | 0.47% | 3.8% |
| 5 | -0.61 | -0.38 | -1.80% | 0.43% | 3.4% |
| 10 | -0.55 | -0.32 | -1.58% | 0.40% | 3.2% |
| 20 | -0.46 | -0.24 | -1.28% | 0.36% | 2.9% |
| 40 | -0.39 | -0.17 | -1.00% | 0.32% | 2.5% |
| 60 | -0.37 | -0.15 | -0.91% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.60 | -0.62 | -0.62 | -0.65 | -0.65 | -0.67 | -0.65 | -0.64 | -0.65 | -0.62 | -0.65 | -0.64 | -0.61 | -0.62 | -0.60 | -0.62 | -0.64 | -0.65 | -0.64 | -0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.55 | -0.12 | -0.40 | -0.95 | -1.24 | -0.12 | -0.40 |
| 2013 | -0.41 | 1.54 | 1.28 | 0.93 | 0.62 | 1.54 | 1.28 |
| 2014 | -0.48 | -0.11 | -0.39 | -0.53 | -0.88 | -0.11 | -0.39 |
| 2015 | -0.74 | -0.94 | -1.20 | -0.90 | -1.21 | -0.94 | -1.20 |
| 2016 | -0.78 | 0.32 | 0.12 | -0.38 | -0.61 | 0.32 | 0.12 |
| 2017 | -0.52 | -1.50 | -1.74 | -0.64 | -0.92 | -1.50 | -1.74 |
| 2018 | -0.36 | -0.01 | -0.24 | -1.09 | -1.37 | -0.01 | -0.24 |
| 2019 | -0.41 | -0.01 | -0.23 | -0.45 | -0.73 | -0.01 | -0.23 |
| 2020 | -1.30 | -0.61 | -0.79 | -0.79 | -1.02 | -0.61 | -0.79 |
| 2021 | -0.48 | 0.10 | -0.11 | 0.23 | -0.01 | 0.10 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.15

- Top 1% of name-days: -1440% of the gross P&L (35% of the absolute contributions); top 10 names: -329%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.34% against -0.36%).
- Against the market: long side 0.34% a year (Sharpe 0.13), short side -0.70% (Sharpe -0.63; positive = its names lagged the market); long share -98%. Raw: long 8.20%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 202% | -0.72% | -0.43 | 0.20 |
| mid | 132% | -0.47% | -0.32 | 0.29 |
| high | -234% | 0.84% | 0.44 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VG@2006-05-24 | VG | 0.231% | -64.6% | 1490 |
| PETD@2004-01-02 | PDCE | 0.229% | -63.9% | 2517 |
| HPQ@2004-01-02 | HPQ | 0.210% | -58.8% | 2517 |
| MGG@2004-01-02 | MGM | 0.208% | -58.0% | 2517 |
| CBG@2004-06-10 | CBRE | 0.196% | -54.7% | 2517 |
| GME@2004-01-02 | GME | -0.173% | 48.4% | 2285 |
| RYAM@2014-06-30 | RYAM | -0.169% | 47.1% | 881 |
| ACHC@2011-11-01 | ACHC | 0.153% | -42.8% | 2266 |
| URI@2004-01-02 | URI | 0.151% | -42.3% | 2517 |
| BK@2004-01-02 | BK | 0.139% | -38.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01559 | 92.8% | 1.4463% | -40.4% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.02500 | 27.0% | 0.6749% | -18.9% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.01754 | 34.4% | 0.6042% | -16.9% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.01332 | -44.6% | -0.5945% | 16.6% |  |
| 2020-03-24 | MGG@2004-01-02 | MGM | 0.01759 | 33.1% | 0.5823% | -16.3% |  |
| 2020-03-16 | MGG@2004-01-02 | MGM | 0.01700 | -33.6% | -0.5715% | 16.0% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00674 | 83.9% | 0.5659% | -15.8% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.01144 | 48.9% | 0.5591% | -15.6% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.01270 | 43.4% | 0.5516% | -15.4% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.01184 | -43.6% | -0.5165% | 14.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.45

- Top 1% of name-days: -392% of the gross P&L (44% of the absolute contributions); top 10 names: -94%.
- Returns clipped at ±30%: gross Sharpe -0.46 (return a year -1.33% against -1.36%).
- Against the market: long side -0.73% a year (Sharpe -0.23), short side -0.65% (Sharpe -0.49; positive = its names lagged the market); long share 53%. Raw: long 7.16%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 104% | -1.42% | -0.74 | 0.21 |
| mid | 42% | -0.57% | -0.27 | 0.30 |
| high | -47% | 0.64% | 0.29 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CBG@2004-06-10 | CBRE | 0.205% | -15.0% | 2517 |
| MGG@2004-01-02 | MGM | 0.199% | -14.6% | 2517 |
| VG@2006-05-24 | VG | 0.180% | -13.2% | 1490 |
| TEX@2004-01-02 | TEX | -0.162% | 11.9% | 2517 |
| USFD@2016-05-26 | USFD | 0.148% | -10.9% | 1155 |
| ACM@2007-05-10 | ACM | 0.146% | -10.8% | 2517 |
| AMG@2004-01-02 | AMG | 0.144% | -10.6% | 2517 |
| URI@2004-01-02 | URI | 0.144% | -10.6% | 2517 |
| HTWR@2009-02-25 |  | 0.141% | -10.3% | 1175 |
| NFLX@2004-01-02 | NFLX | 0.139% | -10.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01968 | 92.8% | 1.8255% | -13.4% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.02392 | 40.9% | 0.9770% | -7.2% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.02698 | 34.4% | 0.9292% | -6.8% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.01915 | -48.2% | -0.9235% | 6.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01208 | 74.6% | 0.9012% | -6.6% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.02040 | 43.4% | 0.8864% | -6.5% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | 0.01946 | -42.7% | -0.8317% | 6.1% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | 0.02043 | 37.2% | 0.7608% | -5.6% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.02040 | -36.4% | -0.7425% | 5.5% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.01657 | -43.6% | -0.7226% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.40 | -0.54 | -0.57 |

## Trials

Trials in this window, every evaluation counted: **70,912**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
