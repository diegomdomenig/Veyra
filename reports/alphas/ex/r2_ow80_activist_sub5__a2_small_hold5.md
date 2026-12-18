# r2_ow80_activist_sub5__a2_small_hold5

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; A2, less liquid half, first 5 sessions.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 217% / 50% / 128% |
| rank IC (1 session ahead), mean | -0.0107 |
| IC information ratio, annualised | -1.82 |
| IC t-stat (Newey-West, 10 lags) | -2.61 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0289 / -2.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.98 |
| Sharpe, net of the cost model ($100M) | -3.03 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 9.1% |
| cost-model cost a year | 14.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / -0.39% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 15% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.36 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.34 | 0.36 |
| residual Sharpe after momentum and reversal | 0.34 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.34 |
| rank IC x 100 | -1.07 | -0.09 |
| IC t-stat | -2.61 | -0.25 |
| P&L t-stat, gross, unsmoothed | 1.00 | 1.03 |
| Sharpe, gross, best-net half-life | 0.34 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | 0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.34 | **0.34** | 0.00 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.34 | 0.34 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | 0.01 | -0.05 | 0.03 | -0.00 | 0.00 | 0.02 | 0.01 | 0.03 | -0.01 | -0.08 | -0.02 | -0.03 | 0.00 | 0.01 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.08 | 0.34 | -0.22% | 1.15% | 9.1% |
| 2 | -0.14 | 0.18 | -0.42% | 0.91% | 7.3% |
| 5 | -0.17 | 0.12 | -0.57% | 0.90% | 7.1% |
| 10 | -0.61 | -0.29 | -1.92% | 0.86% | 6.9% |
| 20 | -0.22 | 0.10 | -0.69% | 0.80% | 6.3% |
| 40 | -0.45 | -0.21 | -1.09% | 0.32% | 2.6% |
| 60 | -0.49 | -0.25 | -1.16% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.07 | -0.97 | -1.11 | -1.40 | -0.41 | -0.59 | -0.31 | -0.09 | -0.27 | -0.35 | 0.48 | 0.23 | 0.58 | -0.24 | 0.21 | -0.37 | 0.38 | -0.21 | 0.13 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.98 | 0.94 | 0.53 | 0.94 | 0.53 | 0.94 | 0.53 |
| 2013 | -2.28 | -0.58 | -1.19 | -0.58 | -1.19 | -0.58 | -1.19 |
| 2014 | -1.49 | -1.33 | -1.69 | -1.33 | -1.69 | -1.33 | -1.69 |
| 2015 | -0.15 | 1.47 | 0.87 | 1.47 | 0.87 | 1.47 | 0.87 |
| 2016 | -1.78 | 0.39 | -0.48 | 0.39 | -0.48 | 0.39 | -0.48 |
| 2017 | -0.07 | 1.06 | 0.81 | 1.06 | 0.81 | 1.06 | 0.81 |
| 2018 | -1.93 | 0.38 | -0.46 | 0.38 | -0.46 | 0.38 | -0.46 |
| 2019 | -0.03 | 1.81 | 1.31 | 1.81 | 1.31 | 1.81 | 1.31 |
| 2020 | -0.15 | -0.26 | -0.57 | -0.26 | -0.57 | -0.26 | -0.57 |
| 2021 | 0.49 | 0.35 | -0.22 | 0.35 | -0.22 | 0.35 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.34

- Top 1% of name-days: 217% of the gross P&L (50% of the absolute contributions); top 10 names: 128%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.83% against 0.96%).
- Against the market: long side 1.35% a year (Sharpe 0.48), short side -0.39% (Sharpe -0.39; positive = its names lagged the market); long share 140%. Raw: long 3.06%, short -2.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.04% | 0.03 | 0.07 |
| mid | 136% | 1.31% | 0.51 | 0.06 |
| high | -41% | -0.39% | -0.70 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | 0.511% | 53.0% | 382 |
| AZPN@2004-01-02 | AZPN | 0.361% | 37.5% | 382 |
| VG@2006-05-24 | VG | 0.331% | 34.3% | 209 |
| DBRN@2004-01-02 | ASNA | -0.210% | -21.8% | 195 |
| LXU@2004-01-02 | LXU | -0.179% | -18.6% | 255 |
| CQB@2004-01-02 | CQB | 0.178% | 18.5% | 131 |
| LAUR@2017-02-01 | LAUR | -0.166% | -17.3% | 109 |
| CCMP@2004-01-02 | CCMP | 0.156% | 16.2% | 382 |
| ZBRA@2004-01-02 | ZBRA | 0.128% | 13.3% | 382 |
| MSG@2015-10-01 | MSGS | 0.120% | 12.5% | 187 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | NKTR@2004-01-02 | NKTR | 0.11213 | 42.6% | 4.7819% | 49.7% |  |
| 2020-02-18 | VG@2006-05-24 | VG | 0.18746 | 18.0% | 3.3688% | 35.0% |  |
| 2012-02-01 | AZPN@2004-01-02 | AZPN | 0.25533 | 12.6% | 3.2182% | 33.4% |  |
| 2014-11-17 | DBRN@2004-01-02 | ASNA | 0.35230 | -8.1% | -2.8522% | -29.6% |  |
| 2020-06-17 | HI@2008-04-01 | HI | 0.38919 | -4.6% | -1.7780% | -18.5% |  |
| 2014-05-14 | LXU@2004-01-02 | LXU | 0.31814 | -4.6% | -1.4774% | -15.3% |  |
| 2020-06-16 | HI@2008-04-01 | HI | 0.40954 | 3.2% | 1.3181% | 13.7% |  |
| 2019-11-25 | TIVO@2004-01-02 | TIVO | 0.16884 | 7.6% | 1.2829% | 13.3% |  |
| 2017-02-24 | ZBRA@2004-01-02 | ZBRA | 0.36628 | 3.4% | 1.2386% | 12.9% |  |
| 2016-08-16 | SEM@2009-09-25 | SEM | 0.33676 | -3.3% | -1.1197% | -11.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.87 | -1.45 |

## Trials

Trials in this window, every evaluation counted: **72,102**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
