# r2_fc31_cfo_resid_10q__ctrl_e

Control on the main's book: e = SUR(net_income_q / A1) alone (public since the release), DECAY 20 from the 10-Q.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.31 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.49 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 33% / -31% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.68 |
| IC t-stat (Newey-West, 10 lags) | 4.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 3.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.52 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.52 |
| residual Sharpe after momentum and reversal | 0.31 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.54 |
| rank IC x 100 | 0.31 | 0.33 |
| IC t-stat | 4.95 | 5.05 |
| P&L t-stat, gross, unsmoothed | 1.37 | 1.64 |
| Sharpe, gross, best-net half-life | 0.03 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.26 |
| best-net half-life | 60 | 5 |
| style R² | 0.53 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.45 | **0.31** | 0.26 | -0.01 | 0.22 |
| unsmoothed (h0) | 0.44 | 0.33 | 0.25 | -0.02 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.19 | 0.08 | 0.00 | -0.02 | -0.01 | 0.66 | -0.05 | 0.27 | 0.16 | -0.29 | -0.27 | -0.11 | -0.16 | 0.36 | 0.53 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.44 | -2.40% | 3.41% | 27.1% |
| 2 | -0.47 | 0.45 | -1.19% | 2.08% | 16.5% |
| 5 | -0.43 | 0.35 | -0.86% | 1.32% | 10.5% |
| 10 | -0.47 | 0.15 | -0.82% | 0.83% | 6.6% |
| 20 | -0.38 | 0.07 | -0.67% | 0.55% | 4.4% |
| 40 | -0.32 | 0.04 | -0.60% | 0.43% | 3.4% |
| 60 | -0.30 | 0.03 | -0.58% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.31 | 0.29 | 0.26 | 0.26 | 0.29 | 0.24 | 0.21 | 0.20 | 0.16 | 0.20 | 0.17 | 0.15 | 0.13 | 0.15 | 0.14 | 0.14 | 0.18 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.00 | 0.02 | 0.91 | -0.35 | 0.52 | 0.12 |
| 2013 | 0.19 | -1.56 | -2.77 | -1.55 | -3.03 | -0.85 | -1.42 |
| 2014 | 0.31 | 0.63 | -0.63 | 0.89 | -0.86 | 1.40 | 0.84 |
| 2015 | 0.82 | 2.69 | 1.57 | 2.69 | 1.20 | 1.34 | 1.00 |
| 2016 | 0.28 | 0.13 | -0.88 | 0.78 | -0.57 | -2.17 | -2.50 |
| 2017 | 0.65 | 1.64 | 0.54 | 2.26 | 0.85 | -0.18 | -0.53 |
| 2018 | 0.18 | 0.24 | -0.77 | -1.11 | -2.69 | -0.35 | -0.76 |
| 2019 | 0.13 | -1.06 | -2.09 | -1.04 | -2.48 | -1.38 | -1.75 |
| 2020 | -0.04 | -0.32 | -0.86 | -0.22 | -1.01 | 0.45 | 0.24 |
| 2021 | 0.33 | 1.77 | 0.93 | 1.41 | 0.14 | 1.30 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.45

- Top 1% of name-days: -8% of the gross P&L (33% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.23% against 1.14%).
- Against the market: long side 0.12% a year (Sharpe 0.05), short side 0.98% (Sharpe 0.43; positive = its names lagged the market); long share 11%. Raw: long 7.64%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.17% | 0.12 | 0.28 |
| mid | -10% | -0.12% | -0.08 | 0.31 |
| high | 96% | 1.09% | 0.71 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFIX@2017-11-17 | SFIX | -0.132% | -11.6% | 518 |
| KBH@2004-01-02 | KBH | -0.123% | -10.8% | 2314 |
| AYI@2004-01-02 | AYI | -0.120% | -10.5% | 2261 |
| STZ@2004-01-02 | STZ | -0.106% | -9.4% | 2314 |
| AVAV@2007-01-23 | AVAV | -0.100% | -8.8% | 2100 |
| KMX@2004-01-02 | KMX | -0.097% | -8.5% | 2309 |
| SIG@2004-11-16 | SIG | 0.083% | 7.3% | 2394 |
| ADBE@2004-01-02 | ADBE | 0.082% | 7.2% | 2468 |
| WDFC@2004-01-02 | WDFC | 0.080% | 7.1% | 2008 |
| ANF@2004-01-02 | ANF | 0.080% | 7.0% | 2309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.01613 | 45.4% | -0.7320% | -6.4% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.02457 | 27.8% | -0.6826% | -6.0% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00771 | 81.1% | -0.6252% | -5.5% |  |
| 2012-10-03 | HPQ@2004-01-02 | HPQ | -0.04770 | -13.0% | 0.6182% | 5.4% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.03090 | -19.2% | -0.5949% | -5.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00766 | 72.5% | -0.5558% | -4.9% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | 0.01916 | 27.1% | 0.5203% | 4.6% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.01679 | -22.8% | 0.3829% | 3.4% |  |
| 2021-01-27 | RAD@2004-01-02 | RAD | 0.01989 | 19.1% | 0.3794% | 3.3% |  |
| 2020-04-17 | GCO@2004-01-02 | GCO | 0.01830 | 20.2% | 0.3700% | 3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: 3% of the gross P&L (22% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.29% against 1.25%).
- Against the market: long side -0.08% a year (Sharpe -0.03), short side 1.28% (Sharpe 0.49; positive = its names lagged the market); long share -6%. Raw: long 7.02%, short -5.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.12% | 0.07 | 0.28 |
| mid | -9% | -0.12% | -0.07 | 0.30 |
| high | 99% | 1.24% | 0.71 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AYI@2004-01-02 | AYI | -0.184% | -14.8% | 706 |
| SFIX@2017-11-17 | SFIX | -0.165% | -13.2% | 171 |
| KBH@2004-01-02 | KBH | -0.159% | -12.8% | 710 |
| NTNX@2016-09-30 | NTNX | 0.115% | 9.2% | 255 |
| KMX@2004-01-02 | KMX | -0.111% | -8.9% | 602 |
| LEN@2004-01-02 | LEN | 0.106% | 8.5% | 690 |
| SHLM@2004-01-02 | SHLM | 0.105% | 8.4% | 378 |
| PAY@2005-04-29 | PAY | -0.104% | -8.3% | 440 |
| REVG@2017-01-27 | REVG | -0.104% | -8.3% | 159 |
| PVH@2004-01-02 | PVH | -0.100% | -8.0% | 754 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-28 | PETS@2004-01-23 | PETS | 0.03508 | -26.4% | -0.9251% | -7.4% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.03224 | 27.8% | -0.8956% | -7.2% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00994 | 81.1% | -0.8057% | -6.5% |  |
| 2012-10-03 | HPQ@2004-01-02 | HPQ | -0.06186 | -13.0% | 0.8017% | 6.4% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.03732 | -19.2% | -0.7184% | -5.8% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | 0.02082 | 27.1% | 0.5651% | 4.5% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.02182 | -22.8% | 0.4976% | 4.0% |  |
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.00906 | 50.7% | -0.4594% | -3.7% |  |
| 2020-06-29 | VVI@2004-01-02 | VVI | -0.02526 | 18.2% | -0.4587% | -3.7% |  |
| 2016-01-26 | GBX@2004-01-02 | GBX | 0.05923 | 7.7% | 0.4552% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.25 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **73,719**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
