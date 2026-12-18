# r2_ea4_rev_surp_z__small

EA4 main score on releases by the less liquid half of the universe (63-session dollar volume rank through a-1, fixed at the release).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.08 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -270% / 15% / 51% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.87 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 1.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.55 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / -0.77% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.07 |
| residual Sharpe after momentum and reversal | -0.08 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.29 |
| rank IC x 100 | 0.18 | 0.21 |
| IC t-stat | 2.87 | 3.24 |
| P&L t-stat, gross, unsmoothed | 0.36 | 0.21 |
| Sharpe, gross, best-net half-life | 0.19 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.19 | **-0.08** | 0.31 | 0.02 | 0.35 |
| unsmoothed (h0) | 0.12 | -0.01 | 0.21 | -0.02 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.08 | 0.15 | -0.00 | -0.02 | 0.11 | 0.54 | -0.05 | 0.31 | 0.12 | -0.29 | -0.28 | -0.19 | -0.18 | 0.33 | 0.39 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.12 | -1.89% | 1.94% | 15.4% |
| 2 | -0.55 | 0.13 | -1.19% | 1.24% | 9.8% |
| 5 | -0.36 | 0.17 | -0.74% | 0.84% | 6.7% |
| 10 | -0.22 | 0.19 | -0.46% | 0.60% | 4.8% |
| 20 | -0.16 | 0.17 | -0.34% | 0.47% | 3.7% |
| 40 | -0.10 | 0.17 | -0.24% | 0.39% | 3.1% |
| 60 | -0.07 | 0.19 | -0.17% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.17 | 0.16 | 0.14 | 0.17 | 0.15 | 0.16 | 0.18 | 0.17 | 0.18 | 0.17 | 0.16 | 0.17 | 0.14 | 0.14 | 0.13 | 0.13 | 0.16 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.42 | -0.61 | 0.41 | -0.04 | -0.42 | -0.61 |
| 2013 | 0.18 | 1.04 | 0.61 | 1.13 | 0.01 | 1.04 | 0.61 |
| 2014 | 0.14 | 0.55 | 0.17 | 1.04 | -0.27 | 0.55 | 0.17 |
| 2015 | 0.33 | 0.23 | -0.04 | -0.26 | -1.25 | 0.23 | -0.04 |
| 2016 | -0.02 | -1.59 | -1.84 | -1.75 | -2.76 | -1.59 | -1.84 |
| 2017 | 0.28 | 1.19 | 0.90 | 0.24 | -0.85 | 1.19 | 0.90 |
| 2018 | 0.20 | 1.36 | 1.06 | -0.32 | -1.48 | 1.36 | 1.06 |
| 2019 | 0.16 | -0.97 | -1.27 | -0.49 | -1.43 | -0.97 | -1.27 |
| 2020 | 0.25 | 0.60 | 0.41 | 0.37 | -0.26 | 0.60 | 0.41 |
| 2021 | 0.30 | 0.53 | 0.26 | 0.88 | -0.17 | 0.53 | 0.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.19

- Top 1% of name-days: -270% of the gross P&L (15% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.56% against 0.44%).
- Against the market: long side 1.20% a year (Sharpe 0.62), short side -0.77% (Sharpe -0.37; positive = its names lagged the market); long share 279%. Raw: long 8.95%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.08% | 0.04 | 0.60 |
| mid | 69% | 0.30% | 0.23 | 0.35 |
| high | 13% | 0.06% | 0.38 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.124% | 28.4% | 2404 |
| ALOG@2004-01-02 |  | -0.111% | -25.3% | 1522 |
| OCZ@2010-04-23 | OCZ | -0.106% | -24.3% | 57 |
| GIII@2004-01-02 | GIII | 0.089% | 20.2% | 2404 |
| TRUP@2014-07-18 | TRUP | 0.060% | 13.7% | 924 |
| TASR@2004-01-02 | AXON | 0.058% | 13.2% | 2232 |
| CASY@2004-01-02 | CASY | 0.057% | 13.1% | 2404 |
| REGI@2012-01-19 | REGI | 0.055% | 12.5% | 2052 |
| STRP@2013-08-01 |  | -0.054% | -12.3% | 557 |
| SCST@2004-01-02 | SAIA | 0.051% | 11.7% | 2373 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.16271 | 5.6% | 0.9069% | 20.7% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.03331 | 23.0% | -0.7671% | -17.5% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.02479 | 30.1% | -0.7474% | -17.1% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | -0.15637 | -4.2% | 0.6575% | 15.0% |  |
| 2012-06-29 | ALOG@2004-01-02 | ALOG | -0.13565 | 4.1% | -0.5510% | -12.6% |  |
| 2012-07-02 | CYBX@2004-01-02 | CYBX | 0.11824 | 4.5% | 0.5315% | 12.2% |  |
| 2012-06-19 | GIII@2004-01-02 | GIII | 0.08179 | 6.1% | 0.5021% | 11.5% |  |
| 2012-06-19 | MOV@2004-01-02 | MOV | 0.11992 | 4.1% | 0.4936% | 11.3% |  |
| 2012-06-29 | MOV@2004-01-02 | MOV | 0.09301 | 5.2% | 0.4850% | 11.1% |  |
| 2012-06-22 | ALOG@2004-01-02 | ALOG | -0.15487 | 3.1% | -0.4796% | -11.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -55% of the gross P&L (15% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.35% against 0.29%).
- Against the market: long side 1.07% a year (Sharpe 0.45), short side -0.80% (Sharpe -0.30; positive = its names lagged the market); long share 392%. Raw: long 8.83%, short -8.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.23% | 0.12 | 0.62 |
| mid | 7% | 0.02% | 0.01 | 0.33 |
| high | 14% | 0.04% | 0.34 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WOR@2004-01-02 | WOR | 0.138% | 47.8% | 1431 |
| LE@2014-04-07 | LE | 0.120% | 41.6% | 1112 |
| LNN@2004-01-02 | LNN | 0.114% | 39.5% | 1554 |
| MW@2004-01-02 | TLRD | -0.111% | -38.4% | 522 |
| SGH@2017-05-24 | SGH | -0.107% | -37.1% | 546 |
| OXM@2004-01-02 | OXM | -0.105% | -36.4% | 1525 |
| CONN@2004-01-02 | CONN | 0.103% | 35.6% | 629 |
| OCZ@2010-04-23 | OCZ | -0.100% | -34.7% | 42 |
| ATU@2004-01-02 | EPAC | -0.099% | -34.3% | 1351 |
| AZZ@2004-01-02 | AZZ | -0.097% | -33.6% | 1434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-16 | NAV@2004-01-02 | NAV | -0.05252 | 22.9% | -1.2011% | -41.6% |  |
| 2020-10-14 | NAV@2004-01-02 | NAV | -0.05461 | -19.0% | 1.0392% | 36.0% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.03829 | 23.0% | -0.8817% | -30.5% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.13886 | 5.6% | 0.7740% | 26.8% |  |
| 2012-06-29 | WOR@2004-01-02 | WOR | 0.11353 | 6.7% | 0.7572% | 26.2% |  |
| 2012-06-28 | LNN@2004-01-02 | LNN | 0.11232 | 6.3% | 0.7041% | 24.4% |  |
| 2012-06-21 | ALOG@2004-01-02 | ALOG | -0.14490 | -4.2% | 0.6092% | 21.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00340 | 172.2% | 0.5849% | 20.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00607 | 96.0% | -0.5826% | -20.2% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.02090 | 27.8% | -0.5805% | -20.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.32 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **30,438**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
