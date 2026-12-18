# r2_ow80_activist_sub5__rise

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; only positions with shares up >= 20% or NEW.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.17 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.10 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1443% / 42% / 307% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -1.85 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0056 / -0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.37 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.22% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / 0.33% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.23 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.11 | -0.06 |
| residual Sharpe after momentum and reversal | 0.17 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.22 |
| rank IC x 100 | -0.35 | 0.13 |
| IC t-stat | -1.85 | 0.81 |
| P&L t-stat, gross, unsmoothed | -0.37 | -0.20 |
| Sharpe, gross, best-net half-life | 0.13 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.09 |
| best-net half-life | 20 | 20 |
| style R² | 0.07 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.13 | **0.17** | -0.12 | 0.03 | 0.03 |
| unsmoothed (h0) | -0.11 | -0.04 | -0.19 | -0.00 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.05 | -0.07 | 0.11 | -0.09 | 0.06 | -0.19 | -0.01 | -0.05 | 0.04 | 0.02 | 0.10 | 0.03 | 0.12 | -0.01 | 0.07 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | -0.11 | -1.47% | 0.72% | 5.7% |
| 2 | -0.20 | -0.01 | -0.88% | 0.61% | 4.8% |
| 5 | -0.13 | 0.06 | -0.53% | 0.55% | 4.4% |
| 10 | -0.07 | 0.12 | -0.28% | 0.50% | 4.0% |
| 20 | -0.06 | 0.13 | -0.22% | 0.44% | 3.5% |
| 40 | -0.06 | 0.13 | -0.21% | 0.38% | 3.0% |
| 60 | -0.08 | 0.12 | -0.25% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.38 | -0.41 | -0.43 | -0.42 | -0.44 | -0.44 | -0.43 | -0.43 | -0.42 | -0.45 | -0.45 | -0.43 | -0.48 | -0.47 | -0.46 | -0.47 | -0.45 | -0.51 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.82 | 0.01 | -0.15 | -1.14 | -1.33 | -0.23 | -0.38 |
| 2013 | -0.31 | 1.87 | 1.65 | 1.78 | 1.53 | 1.90 | 1.68 |
| 2014 | -0.37 | 0.38 | 0.14 | -0.26 | -0.53 | 0.49 | 0.26 |
| 2015 | -0.52 | -1.48 | -1.69 | -1.43 | -1.68 | -1.28 | -1.49 |
| 2016 | -0.37 | 0.51 | 0.33 | -0.99 | -1.19 | 0.13 | -0.04 |
| 2017 | -0.42 | -1.87 | -2.10 | -0.47 | -0.75 | -1.47 | -1.70 |
| 2018 | -0.90 | -0.19 | -0.40 | -1.28 | -1.52 | -0.45 | -0.66 |
| 2019 | -0.07 | 0.59 | 0.41 | 1.64 | 1.39 | 0.55 | 0.37 |
| 2020 | -1.04 | -0.37 | -0.54 | -0.24 | -0.44 | -0.10 | -0.26 |
| 2021 | 1.37 | 1.56 | 1.38 | 1.62 | 1.42 | 1.57 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.13

- Top 1% of name-days: 1443% of the gross P&L (42% of the absolute contributions); top 10 names: 307%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.30% against 0.42%).
- Against the market: long side 0.23% a year (Sharpe 0.07), short side 0.21% (Sharpe 0.15; positive = its names lagged the market); long share 52%. Raw: long 8.07%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -194% | -0.81% | -0.43 | 0.22 |
| mid | 2% | 0.01% | 0.00 | 0.30 |
| high | 291% | 1.22% | 0.50 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VG@2006-05-24 | VG | 0.289% | 69.0% | 1490 |
| IACI@2004-01-02 |  | 0.274% | 65.3% | 2160 |
| ANF@2004-01-02 | ANF | 0.214% | 51.0% | 2517 |
| LVLT@2004-01-02 |  | 0.207% | 49.3% | 1490 |
| VRX@2004-01-02 | BHC | -0.193% | -45.9% | 2517 |
| MGG@2004-01-02 | MGM | 0.183% | 43.6% | 2517 |
| URI@2004-01-02 | URI | 0.179% | 42.7% | 2517 |
| PACB@2010-10-27 | PACB | -0.177% | -42.2% | 881 |
| HAR@2004-01-02 |  | 0.159% | 37.9% | 1321 |
| KBR@2006-11-16 | KBR | 0.154% | 36.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.05105 | 34.4% | 1.7583% | 42.0% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.05818 | 27.0% | 1.5708% | 37.5% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.02889 | 48.9% | 1.4121% | 33.7% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.01502 | 83.9% | 1.2601% | 30.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01639 | 74.6% | 1.2224% | 29.2% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.02796 | -43.6% | -1.2197% | -29.1% |  |
| 2012-08-17 | CKP@2004-01-02 | CKP | 0.04946 | 21.5% | 1.0643% | 25.4% |  |
| 2017-11-15 | ACOR@2006-02-10 | ACOR | 0.01994 | -39.7% | -0.7921% | -18.9% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.01455 | -52.4% | -0.7621% | -18.2% |  |
| 2020-03-19 | LAUR@2017-02-01 | LAUR | 0.02157 | 34.0% | 0.7327% | 17.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: -850% of the gross P&L (50% of the absolute contributions); top 10 names: -151%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.51% against -0.50%).
- Against the market: long side -1.02% a year (Sharpe -0.22), short side 0.48% (Sharpe 0.26; positive = its names lagged the market); long share 187%. Raw: long 6.89%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 385% | -1.91% | -0.85 | 0.23 |
| mid | -156% | 0.77% | 0.23 | 0.31 |
| high | -129% | 0.64% | 0.20 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGTX@2013-05-30 | TGTX | 0.347% | -69.9% | 1579 |
| IACI@2004-01-02 |  | 0.319% | -64.4% | 2160 |
| VG@2006-05-24 | VG | 0.317% | -64.0% | 1490 |
| ANF@2004-01-02 | ANF | 0.290% | -58.5% | 2517 |
| LAUR@2017-02-01 | LAUR | -0.276% | 55.7% | 796 |
| VRX@2004-01-02 | BHC | -0.260% | 52.5% | 2517 |
| MGG@2004-01-02 | MGM | 0.252% | -50.9% | 2517 |
| JOYG@2004-01-02 |  | -0.250% | 50.4% | 1340 |
| USFD@2016-05-26 | USFD | 0.236% | -47.6% | 1155 |
| HPQ@2004-01-02 | HPQ | -0.229% | 46.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.06201 | 40.9% | 2.5330% | -51.2% |  |
| 2020-11-09 | USFD@2016-05-26 | USFD | 0.07154 | 28.9% | 2.0708% | -41.8% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.05527 | 34.4% | 1.9038% | -38.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.02345 | 74.6% | 1.7488% | -35.3% |  |
| 2020-03-19 | LAUR@2017-02-01 | LAUR | 0.04766 | 34.0% | 1.6187% | -32.7% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.03665 | -43.6% | -1.5990% | 32.3% |  |
| 2020-09-09 | TSAI@2004-01-02 | ACIW | 0.13864 | -11.1% | -1.5432% | 31.2% |  |
| 2021-02-26 | TCDA@2018-06-28 | TCDA | 0.04857 | -30.6% | -1.4848% | 30.0% |  |
| 2018-04-23 | AKN@2004-11-24 | AKRX | 0.04029 | -33.8% | -1.3602% | 27.5% |  |
| 2020-03-24 | SC@2014-01-23 | SC | 0.04882 | 27.6% | 1.3474% | -27.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | -0.25 | -0.54 |

## Trials

Trials in this window, every evaluation counted: **71,241**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
