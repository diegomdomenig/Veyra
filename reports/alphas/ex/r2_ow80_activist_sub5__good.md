# r2_ow80_activist_sub5__good

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; filers with an OW73 record tr >= 0.5 only.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.11 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.02 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2054% / 42% / -417% |
| rank IC (1 session ahead), mean | -0.0033 |
| IC information ratio, annualised | -0.54 |
| IC t-stat (Newey-West, 10 lags) | -1.86 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0058 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.54% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | -0.03 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | -0.19 | -0.12 |
| residual Sharpe after momentum and reversal | -0.11 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.04 |
| rank IC x 100 | -0.33 | -0.08 |
| IC t-stat | -1.86 | -0.52 |
| P&L t-stat, gross, unsmoothed | -0.62 | -0.40 |
| Sharpe, gross, best-net half-life | -0.09 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.17 |
| best-net half-life | 60 | 40 |
| style R² | 0.06 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.09 | **-0.11** | -0.08 | 0.07 | 0.02 |
| unsmoothed (h0) | -0.19 | -0.17 | -0.11 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.09 | 0.01 | -0.02 | 0.08 | -0.13 | -0.07 | -0.08 | 0.06 | 0.06 | 0.11 | 0.15 | 0.11 | -0.02 | 0.06 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | -0.19 | -1.58% | 0.60% | 4.7% |
| 2 | -0.42 | -0.22 | -1.60% | 0.51% | 4.1% |
| 5 | -0.41 | -0.21 | -1.52% | 0.47% | 3.7% |
| 10 | -0.36 | -0.18 | -1.33% | 0.44% | 3.5% |
| 20 | -0.31 | -0.13 | -1.09% | 0.39% | 3.1% |
| 40 | -0.28 | -0.10 | -0.91% | 0.35% | 2.7% |
| 60 | -0.27 | -0.09 | -0.85% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.33 | -0.38 | -0.41 | -0.43 | -0.45 | -0.43 | -0.38 | -0.41 | -0.40 | -0.42 | -0.43 | -0.47 | -0.43 | -0.46 | -0.45 | -0.42 | -0.46 | -0.46 | -0.47 | -0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.62 | 0.32 | 0.09 | -0.93 | -1.18 | 0.32 | 0.09 |
| 2013 | -0.14 | 1.04 | 0.82 | 0.84 | 0.56 | 1.04 | 0.82 |
| 2014 | -0.81 | 0.11 | -0.11 | -0.03 | -0.27 | 0.11 | -0.11 |
| 2015 | -0.65 | 0.36 | 0.15 | -0.43 | -0.68 | 0.36 | 0.15 |
| 2016 | 0.12 | -0.05 | -0.29 | 0.10 | -0.14 | -0.05 | -0.29 |
| 2017 | -0.54 | -1.71 | -1.91 | -0.71 | -0.95 | -1.71 | -1.91 |
| 2018 | -0.22 | 0.07 | -0.12 | -0.74 | -0.97 | 0.07 | -0.12 |
| 2019 | -0.40 | -1.03 | -1.20 | -0.46 | -0.69 | -1.03 | -1.20 |
| 2020 | -0.41 | -0.30 | -0.44 | -0.01 | -0.18 | -0.30 | -0.44 |
| 2021 | 0.40 | 0.68 | 0.51 | 0.23 | 0.05 | 0.68 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.09

- Top 1% of name-days: -2054% of the gross P&L (42% of the absolute contributions); top 10 names: -417%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.06% against -0.27%).
- Against the market: long side 0.27% a year (Sharpe 0.08), short side -0.54% (Sharpe -0.40; positive = its names lagged the market); long share -102%. Raw: long 8.12%, short -8.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 316% | -0.86% | -0.38 | 0.23 |
| mid | 125% | -0.34% | -0.15 | 0.31 |
| high | -341% | 0.93% | 0.45 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VG@2006-05-24 | VG | 0.410% | -150.2% | 1490 |
| PETD@2004-01-02 | PDCE | 0.383% | -140.6% | 2517 |
| GME@2004-01-02 | GME | -0.313% | 114.7% | 2285 |
| MGG@2004-01-02 | MGM | 0.301% | -110.4% | 2517 |
| RYAM@2014-06-30 | RYAM | -0.299% | 109.6% | 881 |
| ACHC@2011-11-01 | ACHC | 0.265% | -97.1% | 2266 |
| PAH@2014-01-23 | ESI | -0.248% | 90.9% | 1742 |
| LVLT@2004-01-02 |  | 0.242% | -88.6% | 1490 |
| ACM@2007-05-10 | ACM | 0.203% | -74.5% | 2517 |
| BK@2004-01-02 | BK | 0.192% | -70.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-22 | VG@2006-05-24 | VG | 0.04633 | 27.0% | 1.2509% | -45.9% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.01455 | 83.9% | 1.2207% | -44.8% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.02201 | 43.4% | 0.9561% | -35.1% |  |
| 2019-05-09 | RYAM@2014-06-30 | RYAM | 0.02838 | -33.7% | -0.9561% | 35.1% |  |
| 2020-02-14 | SVMK@2018-09-26 | SVMK | 0.04934 | 18.2% | 0.8985% | -33.0% |  |
| 2020-03-24 | BBBY@2004-01-02 | BBBY | 0.03111 | 28.3% | 0.8788% | -32.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00637 | 134.8% | -0.8583% | 31.5% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.02489 | 34.4% | 0.8574% | -31.5% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | 0.01929 | -42.7% | -0.8244% | 30.3% |  |
| 2020-02-18 | VG@2006-05-24 | VG | 0.04508 | 18.0% | 0.8101% | -29.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.19

- Top 1% of name-days: -587% of the gross P&L (49% of the absolute contributions); top 10 names: -224%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.48% against -0.73%).
- Against the market: long side -0.43% a year (Sharpe -0.11), short side -0.31% (Sharpe -0.18; positive = its names lagged the market); long share 58%. Raw: long 7.44%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 200% | -1.46% | -0.66 | 0.23 |
| mid | 18% | -0.13% | -0.05 | 0.32 |
| high | -118% | 0.86% | 0.32 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGG@2004-01-02 | MGM | 0.470% | -64.5% | 2517 |
| VG@2006-05-24 | VG | 0.409% | -56.1% | 1490 |
| ACHC@2011-11-01 | ACHC | 0.347% | -47.6% | 2266 |
| ACM@2007-05-10 | ACM | 0.320% | -43.8% | 2517 |
| LVLT@2004-01-02 |  | 0.316% | -43.3% | 1490 |
| HAR@2004-01-02 |  | 0.283% | -38.8% | 1321 |
| TEX@2004-01-02 | TEX | -0.280% | 38.4% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.267% | -36.7% | 2517 |
| RYAM@2014-06-30 | RYAM | -0.262% | 35.9% | 881 |
| PAH@2014-01-23 | ESI | -0.240% | 32.9% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.04451 | 40.9% | 1.8183% | -25.0% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.06420 | 27.0% | 1.7335% | -23.8% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.03808 | 43.4% | 1.6545% | -22.7% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.04387 | 34.4% | 1.5112% | -20.8% |  |
| 2021-01-28 | BBBY@2004-01-02 | BBBY | 0.03808 | -36.4% | -1.3861% | 19.0% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | 0.03167 | -42.7% | -1.3535% | 18.6% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.02653 | -48.2% | -1.2796% | 17.6% |  |
| 2021-02-26 | TCDA@2018-06-28 | TCDA | 0.03992 | -30.6% | -1.2204% | 16.8% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.03529 | -33.8% | -1.1912% | 16.4% |  |
| 2014-01-30 | HAR@2004-01-02 | HAR | 0.06542 | 17.4% | 1.1376% | -15.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.33 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **71,661**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
