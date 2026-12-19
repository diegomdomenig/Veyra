# r2_nw41_rumor_unconfirmed_fade__both

Both signs faded: |CAR(k-1, k)| >= 2%, -zr (variants a + e).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.86 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.96 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 34% / 19% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.45% |
| daily turnover | 6.6% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.10% / 2.45% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.90 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.10 | 0.13 |
| residual Sharpe after momentum and reversal | 0.86 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.98 |
| rank IC x 100 | 0.01 | 0.13 |
| IC t-stat | 0.07 | 0.90 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.49 |
| Sharpe, gross, best-net half-life | 0.88 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.58 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.88 | **0.86** | -0.12 | 0.11 | 0.06 |
| unsmoothed (h0) | 0.10 | -0.08 | -0.03 | 0.28 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.19 | -0.00 | -0.09 | 0.07 | 0.02 | -0.16 | -0.14 | -0.03 | -0.15 | 0.07 | 0.12 | 0.09 | 0.04 | -0.07 | 0.09 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.65 | 0.10 | -2.86% | 3.04% | 24.1% |
| 2 | -0.17 | 0.37 | -0.72% | 2.00% | 15.9% |
| 5 | 0.19 | 0.68 | 0.71% | 1.55% | 12.3% |
| 10 | 0.44 | 0.88 | 1.42% | 1.17% | 9.3% |
| 20 | 0.50 | 0.88 | 1.45% | 0.84% | 6.6% |
| 40 | 0.43 | 0.75 | 1.16% | 0.62% | 4.9% |
| 60 | 0.37 | 0.68 | 0.98% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.05 | 0.18 | 0.19 | 0.17 | 0.14 | 0.14 | 0.08 | 0.04 | -0.12 | -0.15 | -0.21 | -0.28 | -0.17 | -0.26 | -0.38 | -0.34 | -0.32 | -0.33 | -0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 0.21 | -0.15 | -0.24 | -1.08 | 0.21 | -0.15 |
| 2013 | -0.07 | 0.54 | 0.12 | -0.11 | -1.00 | 0.54 | 0.12 |
| 2014 | -0.73 | 0.49 | 0.03 | 1.48 | 0.56 | 0.49 | 0.03 |
| 2015 | 0.20 | 1.19 | 0.75 | -1.06 | -2.04 | 1.19 | 0.75 |
| 2016 | 0.40 | 1.35 | 0.92 | 0.85 | -0.01 | 1.35 | 0.92 |
| 2017 | 0.48 | 0.57 | 0.12 | -0.51 | -1.48 | 0.57 | 0.12 |
| 2018 | 0.08 | 0.60 | 0.18 | -0.30 | -1.20 | 0.60 | 0.18 |
| 2019 | -0.29 | 2.74 | 2.27 | 1.39 | 0.48 | 2.74 | 2.27 |
| 2020 | -0.02 | 0.63 | 0.35 | 0.58 | -0.06 | 0.63 | 0.35 |
| 2021 | -0.44 | 1.01 | 0.73 | -0.58 | -1.01 | 1.01 | 0.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.88

- Top 1% of name-days: 66% of the gross P&L (34% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.67% against 2.53%).
- Against the market: long side 0.10% a year (Sharpe 0.04), short side 2.45% (Sharpe 0.84; positive = its names lagged the market); long share 4%. Raw: long 7.95%, short -5.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.08% | 0.07 | 0.16 |
| mid | 22% | 0.56% | 0.36 | 0.26 |
| high | 75% | 1.90% | 0.79 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MOXC@2016-11-15 | MOXC | -0.211% | -8.3% | 85 |
| AVII@2004-01-02 | SRPT | 0.158% | 6.2% | 2328 |
| P@2011-06-15 |  | 0.154% | 6.1% | 1635 |
| JCP@2004-01-02 | JCP | 0.147% | 5.8% | 1385 |
| LEAP@2005-06-29 |  | -0.146% | -5.8% | 564 |
| FCEL@2004-01-02 | FCEL | 0.137% | 5.4% | 273 |
| LCC@2005-09-27 | AAL | 0.126% | 5.0% | 2516 |
| IPOA@2017-09-29 | SPCE | 0.121% | 4.8% | 545 |
| W@2014-10-02 | W | -0.116% | -4.6% | 1574 |
| GME@2004-01-02 | GME | 0.112% | 4.4% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00967 | 112.4% | -1.0875% | -4.3% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.02533 | -35.6% | -0.9029% | -3.6% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | 0.01376 | -58.7% | -0.8075% | -3.2% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01870 | -41.2% | 0.7705% | 3.0% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.01094 | -62.9% | 0.6882% | 2.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00684 | 97.6% | -0.6678% | -2.6% |  |
| 2021-08-03 | MOXC@2016-11-15 | MOXC | 0.02491 | -24.7% | -0.6159% | -2.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00593 | 95.2% | -0.5643% | -2.2% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.00963 | -57.2% | 0.5504% | 2.2% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.01154 | 47.2% | 0.5443% | 2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.10

- Top 1% of name-days: -90% of the gross P&L (49% of the absolute contributions); top 10 names: -130%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.91% against 0.43%).
- Against the market: long side -0.44% a year (Sharpe -0.14), short side 0.88% (Sharpe 0.22; positive = its names lagged the market); long share -101%. Raw: long 7.42%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.01% | -0.01 | 0.17 |
| mid | 61% | 0.26% | 0.12 | 0.25 |
| high | 41% | 0.18% | 0.05 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.353% | -82.6% | 2285 |
| LEAP@2005-06-29 |  | -0.248% | -58.1% | 564 |
| AMC@2013-12-18 | AMC | -0.225% | -52.7% | 1491 |
| CZR@2012-02-08 |  | 0.224% | 52.3% | 1827 |
| IMMU@2004-01-02 |  | 0.180% | 42.2% | 926 |
| FB@2012-05-18 | FB | 0.157% | 36.8% | 2162 |
| MOXC@2016-11-15 | MOXC | -0.155% | -36.3% | 85 |
| AMD@2004-01-02 | AMD | -0.138% | -32.4% | 1532 |
| P@2011-06-15 |  | 0.135% | 31.6% | 1635 |
| BA@2004-01-02 | BA | -0.133% | -31.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01790 | 134.8% | -2.4130% | -56.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01880 | 112.4% | -2.1134% | -49.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01957 | 92.7% | -1.8141% | -42.5% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.01839 | 73.9% | -1.3580% | -31.8% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02179 | 51.1% | -1.1130% | -26.1% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.01863 | 57.4% | 1.0691% | 25.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01487 | 67.9% | -1.0091% | -23.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00984 | 99.8% | 0.9819% | 23.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.01282 | 74.6% | 0.9565% | 22.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00968 | 95.2% | -0.9220% | -21.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.01 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **79,417**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
