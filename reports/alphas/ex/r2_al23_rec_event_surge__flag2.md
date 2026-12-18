# r2_al23_rec_event_surge__flag2

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; x = -1 where SURGE >= 2, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.80 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.88 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 26% / 19% |
| rank IC (1 session ahead), mean | 0.0122 |
| IC information ratio, annualised | 1.45 |
| IC t-stat (Newey-West, 10 lags) | 4.53 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0122 / 4.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.77 |
| Sharpe, net, traded one session later | 0.78 |
| Sharpe, net of the cost model ($100M) | 0.62 |
| annual return, net of 5 bps | 4.00% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / 2.91% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.78 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.79 | 0.68 |
| residual Sharpe after momentum and reversal | 0.80 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.69 |
| rank IC x 100 | 1.22 | 0.55 |
| IC t-stat | 4.53 | 2.53 |
| P&L t-stat, gross, unsmoothed | 2.56 | 2.17 |
| Sharpe, gross, best-net half-life | 0.89 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.78 | 0.70 |
| best-net half-life | 20 | 40 |
| style R² | 0.04 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.89 | **0.80** | 0.16 | 0.07 | 0.03 |
| unsmoothed (h0) | 0.79 | 0.72 | 0.10 | 0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.04 | 0.04 | 0.01 | 0.00 | -0.02 | 0.14 | -0.06 | 0.07 | -0.01 | -0.06 | -0.08 | -0.02 | -0.10 | 0.03 | 0.04 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.65 | 0.79 | 3.71% | 0.57% | 4.5% |
| 2 | 0.68 | 0.81 | 3.87% | 0.50% | 3.9% |
| 5 | 0.71 | 0.84 | 4.01% | 0.46% | 3.6% |
| 10 | 0.73 | 0.84 | 3.96% | 0.41% | 3.3% |
| 20 | 0.78 | 0.89 | 4.00% | 0.37% | 3.0% |
| 40 | 0.77 | 0.89 | 3.61% | 0.34% | 2.7% |
| 60 | 0.72 | 0.84 | 3.14% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.22 | 1.23 | 1.21 | 1.21 | 1.18 | 1.13 | 1.16 | 1.16 | 1.13 | 1.12 | 1.08 | 1.05 | 0.97 | 1.05 | 1.05 | 0.99 | 1.03 | 1.06 | 0.98 | 0.97 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 1.27 | 0.73 | 0.52 | 1.31 | 1.06 | 0.86 | 0.64 |
| 2014 | 1.29 | 1.73 | 1.54 | 0.93 | 0.74 | 1.54 | 1.35 |
| 2015 | 0.56 | 0.93 | 0.80 | 0.62 | 0.46 | 0.99 | 0.86 |
| 2016 | 1.57 | 1.02 | 0.90 | 0.45 | 0.25 | 1.04 | 0.91 |
| 2017 | 0.41 | -1.55 | -1.69 | -1.18 | -1.33 | -1.69 | -1.82 |
| 2018 | 1.52 | 1.25 | 1.09 | 2.49 | 2.32 | 1.35 | 1.20 |
| 2019 | 0.89 | 1.55 | 1.45 | 0.74 | 0.64 | 1.27 | 1.19 |
| 2020 | 1.06 | 1.64 | 1.52 | 1.32 | 1.18 | 1.77 | 1.65 |
| 2021 | 2.46 | 1.05 | 0.95 | 1.45 | 1.31 | 1.30 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.89

- Top 1% of name-days: 31% of the gross P&L (26% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 3.94% against 4.17%).
- Against the market: long side 1.58% a year (Sharpe 0.34), short side 2.62% (Sharpe 0.42; positive = its names lagged the market); long share 38%. Raw: long 8.47%, short -4.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.85% | 0.39 | 0.15 |
| mid | 42% | 1.77% | 0.52 | 0.24 |
| high | 37% | 1.56% | 0.56 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.535% | 12.8% | 1697 |
| ABT@2004-01-02 | ABT | -0.410% | -9.8% | 2266 |
| HTWR@2009-02-25 |  | 0.388% | 9.3% | 820 |
| QDEL@2004-01-02 | QDEL | 0.300% | 7.2% | 2266 |
| PEN@2015-09-18 | PEN | -0.293% | -7.0% | 1342 |
| SVU@2004-01-02 |  | 0.271% | 6.5% | 548 |
| MMSI@2004-01-02 | MMSI | -0.253% | -6.1% | 2266 |
| IPXL@2004-01-02 |  | -0.246% | -5.9% | 1363 |
| CYBX@2004-01-02 | LIVN | 0.246% | 5.9% | 2266 |
| SPPI@2004-01-02 | SPPI | 0.242% | 5.8% | 1341 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.04580 | -60.0% | 2.7482% | 6.6% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.07763 | -33.3% | 2.5820% | 6.2% |  |
| 2016-01-12 | HTWR@2009-02-25 | HTWR | -0.07251 | -35.1% | 2.5459% | 6.1% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.04179 | -44.4% | 1.8569% | 4.5% |  |
| 2021-02-10 | THS@2005-06-28 | THS | -0.08970 | 19.4% | -1.7387% | -4.2% |  |
| 2019-05-13 | ENDP@2004-01-02 | ENDP | -0.08459 | -19.2% | 1.6267% | 3.9% |  |
| 2019-03-04 | ENDP@2004-01-02 | ENDP | -0.08895 | -17.0% | 1.5116% | 3.6% |  |
| 2016-02-11 | MYL@2004-01-02 | MYL | -0.08172 | -18.0% | 1.4746% | 3.5% |  |
| 2015-10-13 | HTWR@2009-02-25 | HTWR | -0.06474 | -20.0% | 1.2969% | 3.1% |  |
| 2020-05-07 | LCI@2004-01-02 | LCI | -0.06199 | -20.0% | 1.2423% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: 24% of the gross P&L (32% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 4.17% against 4.50%).
- Against the market: long side 1.79% a year (Sharpe 0.37), short side 2.68% (Sharpe 0.37; positive = its names lagged the market); long share 40%. Raw: long 8.90%, short -4.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.62% | 0.22 | 0.16 |
| mid | 57% | 2.57% | 0.65 | 0.24 |
| high | 29% | 1.31% | 0.36 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.874% | 19.4% | 1678 |
| CYBX@2004-01-02 | LIVN | 0.466% | 10.3% | 2247 |
| ABT@2004-01-02 | ABT | -0.415% | -9.2% | 2247 |
| SPPI@2004-01-02 | SPPI | 0.381% | 8.5% | 1322 |
| DXCM@2005-04-14 | DXCM | -0.364% | -8.1% | 2247 |
| AKN@2004-11-24 | AKRX | 0.308% | 6.8% | 1491 |
| BDX@2004-01-02 | BDX | -0.299% | -6.6% | 2247 |
| HTWR@2009-02-25 |  | 0.295% | 6.6% | 820 |
| MMSI@2004-01-02 | MMSI | -0.293% | -6.5% | 2247 |
| MYL@2004-01-02 |  | 0.281% | 6.2% | 1974 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.07699 | -60.0% | 4.6195% | 10.3% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.06956 | -35.2% | 2.4454% | 5.4% |  |
| 2019-03-04 | ENDP@2004-01-02 | ENDP | -0.13929 | -17.0% | 2.3669% | 5.3% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.06391 | 35.3% | -2.2554% | -5.0% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.08982 | -23.8% | 2.1390% | 4.8% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.05714 | -33.3% | 1.9004% | 4.2% |  |
| 2016-04-25 | PRGO@2004-01-02 | PRGO | -0.10421 | -18.1% | 1.8850% | 4.2% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.04887 | -36.7% | 1.7937% | 4.0% |  |
| 2018-11-08 | ENDP@2004-01-02 | ENDP | -0.09899 | -17.7% | 1.7539% | 3.9% |  |
| 2018-11-20 | CYBX@2004-01-02 | LIVN | -0.09277 | -18.4% | 1.7077% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.93 | 1.28 | 0.83 |

## Trials

Trials in this window, every evaluation counted: **25,748**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
