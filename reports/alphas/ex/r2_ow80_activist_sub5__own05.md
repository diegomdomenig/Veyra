# r2_ow80_activist_sub5__own05

13F positions of point-in-time activists (13D filers with at least 3 subject companies with an original activist 13D known in the last 1,000 sessions) with 1% <= Own < 5%, w >= 2%, shares not reduced, no live 13D/G stake: X = sum Own (1 + 1{shares up >= 20%}), held until the filer's next report; Own floor 0.5%.

Family OW, catalogue idea OW80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.13 / -0.29 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.06 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2815% / 34% / -599% |
| rank IC (1 session ahead), mean | -0.0056 |
| IC information ratio, annualised | -1.10 |
| IC t-stat (Newey-West, 10 lags) | -3.69 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0030 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.78 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.73% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / -0.45% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | 0.15 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.24 | 0.01 |
| residual Sharpe after momentum and reversal | -0.13 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | -0.06 | 0.20 |
| rank IC x 100 | -0.56 | -0.03 |
| IC t-stat | -3.69 | -0.21 |
| P&L t-stat, gross, unsmoothed | -0.78 | 0.04 |
| Sharpe, gross, best-net half-life | -0.08 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.04 |
| best-net half-life | 40 | 20 |
| style R² | 0.07 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.08 | **-0.13** | -0.06 | 0.08 | 0.03 |
| unsmoothed (h0) | -0.24 | -0.29 | -0.08 | 0.09 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.07 | 0.02 | -0.03 | 0.11 | -0.14 | -0.11 | -0.08 | 0.05 | 0.02 | 0.14 | 0.09 | 0.15 | -0.02 | 0.07 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | -0.24 | -1.40% | 0.53% | 4.2% |
| 2 | -0.49 | -0.22 | -1.26% | 0.45% | 3.5% |
| 5 | -0.44 | -0.19 | -1.14% | 0.41% | 3.2% |
| 10 | -0.39 | -0.14 | -0.99% | 0.38% | 3.0% |
| 20 | -0.34 | -0.10 | -0.83% | 0.34% | 2.7% |
| 40 | -0.32 | -0.08 | -0.73% | 0.30% | 2.4% |
| 60 | -0.32 | -0.08 | -0.70% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.56 | -0.54 | -0.54 | -0.57 | -0.56 | -0.56 | -0.54 | -0.55 | -0.54 | -0.53 | -0.54 | -0.53 | -0.51 | -0.51 | -0.51 | -0.53 | -0.55 | -0.57 | -0.56 | -0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | -0.18 | -0.44 | -0.86 | -1.15 | -0.18 | -0.44 |
| 2013 | -0.17 | 1.55 | 1.24 | 1.41 | 1.06 | 1.55 | 1.24 |
| 2014 | -0.57 | -0.09 | -0.41 | 0.04 | -0.35 | -0.09 | -0.41 |
| 2015 | -0.75 | -1.06 | -1.33 | -1.50 | -1.82 | -1.06 | -1.33 |
| 2016 | -0.88 | 0.33 | 0.11 | -0.41 | -0.69 | 0.33 | 0.11 |
| 2017 | -0.66 | -1.77 | -2.07 | -1.29 | -1.62 | -1.77 | -2.07 |
| 2018 | -0.07 | -0.86 | -1.10 | -1.55 | -1.86 | -0.86 | -1.10 |
| 2019 | -0.35 | 0.72 | 0.46 | 0.13 | -0.19 | 0.72 | 0.46 |
| 2020 | -1.03 | 0.03 | -0.17 | 0.37 | 0.13 | 0.03 | -0.17 |
| 2021 | -0.74 | 0.44 | 0.22 | 0.71 | 0.45 | 0.44 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.08

- Top 1% of name-days: -2815% of the gross P&L (34% of the absolute contributions); top 10 names: -599%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.14% against -0.17%).
- Against the market: long side 0.30% a year (Sharpe 0.12), short side -0.45% (Sharpe -0.41; positive = its names lagged the market); long share -202%. Raw: long 8.14%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 437% | -0.75% | -0.50 | 0.19 |
| mid | 291% | -0.50% | -0.35 | 0.29 |
| high | -628% | 1.07% | 0.62 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LBIO@2015-02-26 | IOVA | 0.190% | -111.4% | 946 |
| VG@2006-05-24 | VG | 0.185% | -108.3% | 1490 |
| PETD@2004-01-02 | PDCE | 0.168% | -98.2% | 2517 |
| HPQ@2004-01-02 | HPQ | 0.158% | -92.3% | 2517 |
| AA@2016-11-01 | AA | 0.152% | -88.9% | 1048 |
| MGG@2004-01-02 | MGM | 0.145% | -85.1% | 2517 |
| URI@2004-01-02 | URI | 0.140% | -82.0% | 2517 |
| LVLT@2004-01-02 |  | 0.125% | -73.5% | 1490 |
| RYAM@2014-06-30 | RYAM | -0.124% | 72.8% | 881 |
| GME@2004-01-02 | GME | -0.117% | 68.3% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01384 | 92.8% | 1.2839% | -75.3% |  |
| 2021-11-22 | VG@2006-05-24 | VG | 0.02109 | 27.0% | 0.5694% | -33.4% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.01571 | 34.4% | 0.5410% | -31.7% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.01306 | 40.9% | 0.5336% | -31.3% |  |
| 2020-03-24 | LBIO@2015-02-26 | IOVA | 0.01370 | 35.0% | 0.4794% | -28.1% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00971 | 48.9% | 0.4746% | -27.8% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00541 | 83.9% | 0.4542% | -26.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00600 | 74.6% | 0.4474% | -26.2% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.00986 | -43.6% | -0.4299% | 25.2% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.00972 | 43.4% | 0.4225% | -24.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: -863% of the gross P&L (40% of the absolute contributions); top 10 names: -191%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.54% against -0.62%).
- Against the market: long side -0.29% a year (Sharpe -0.11), short side -0.34% (Sharpe -0.27; positive = its names lagged the market); long share 46%. Raw: long 7.58%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 165% | -1.02% | -0.59 | 0.20 |
| mid | 111% | -0.69% | -0.37 | 0.29 |
| high | -176% | 1.09% | 0.56 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LBIO@2015-02-26 | IOVA | 0.212% | -34.3% | 946 |
| NFLX@2004-01-02 | NFLX | 0.158% | -25.5% | 2517 |
| MDCO@2004-01-02 |  | 0.143% | -23.2% | 2034 |
| VG@2006-05-24 | VG | 0.140% | -22.7% | 1490 |
| XLNX@2004-01-02 | XLNX | 0.139% | -22.5% | 2517 |
| VIA.B@2004-01-02 | VIAC | 0.139% | -22.4% | 2517 |
| FD@2004-01-02 | M | -0.137% | 22.1% | 2496 |
| LVLT@2004-01-02 |  | 0.131% | -21.2% | 1490 |
| MGG@2004-01-02 | MGM | 0.128% | -20.6% | 2517 |
| URI@2004-01-02 | URI | 0.126% | -20.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.01408 | 92.8% | 1.3065% | -21.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00936 | 74.6% | 0.6985% | -11.3% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | 0.01411 | -48.2% | -0.6806% | 11.0% |  |
| 2014-06-02 | OIS@2004-01-02 | OIS | 0.01492 | -42.7% | -0.6376% | 10.3% |  |
| 2012-11-14 | ANF@2004-01-02 | ANF | 0.01835 | 34.4% | 0.6320% | -10.2% |  |
| 2020-12-10 | TGTX@2013-05-30 | TGTX | 0.01467 | 40.9% | 0.5991% | -9.7% |  |
| 2021-11-30 | TGTX@2013-05-30 | TGTX | 0.01656 | -34.9% | -0.5786% | 9.4% |  |
| 2016-12-15 | PACB@2010-10-27 | PACB | 0.01311 | -43.6% | -0.5718% | 9.3% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.01254 | 43.4% | 0.5450% | -8.8% |  |
| 2021-02-26 | TCDA@2018-06-28 | TCDA | 0.01739 | -30.6% | -0.5315% | 8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.49 | -0.44 |

## Trials

Trials in this window, every evaluation counted: **71,115**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
