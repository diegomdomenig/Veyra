# r2_fq49_owner_earnings_yield__xmom

Rank of the main score less its fit on the rank of 12-1 momentum.

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.28 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.22 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -205% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.38 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / 0.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.15 |
| residual Sharpe after momentum and reversal | 0.28 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.24 |
| rank IC x 100 | 0.39 | 0.61 |
| IC t-stat | 2.38 | 3.17 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.43 |
| Sharpe, gross, best-net half-life | 0.16 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.04 |
| best-net half-life | 0 | 0 |
| style R² | 0.72 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.28** | -0.28 | 0.06 | 0.17 |
| unsmoothed (h0) | 0.16 | 0.28 | -0.28 | 0.06 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.05 | -0.43 | -0.02 | 0.06 | -0.15 | -0.40 | -0.06 | -0.49 | 0.13 | 0.40 | 0.41 | 0.68 | 0.44 | -0.33 | 0.72 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.16 | -0.30% | 0.54% | 4.3% |
| 2 | -0.17 | 0.03 | -0.52% | 0.37% | 2.9% |
| 5 | -0.23 | -0.05 | -0.73% | 0.33% | 2.6% |
| 10 | -0.28 | -0.10 | -0.88% | 0.31% | 2.5% |
| 20 | -0.32 | -0.15 | -1.01% | 0.30% | 2.3% |
| 40 | -0.36 | -0.19 | -1.13% | 0.29% | 2.3% |
| 60 | -0.36 | -0.19 | -1.14% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.34 | 0.30 | 0.28 | 0.26 | 0.25 | 0.25 | 0.24 | 0.22 | 0.22 | 0.22 | 0.21 | 0.20 | 0.20 | 0.20 | 0.19 | 0.18 | 0.17 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.65 | 1.45 | 0.90 | 1.45 | 0.90 | 1.45 | 0.90 |
| 2013 | 1.10 | 1.75 | 1.26 | 1.75 | 1.26 | 1.75 | 1.26 |
| 2014 | 0.95 | 0.36 | 0.00 | 0.36 | 0.00 | 0.36 | 0.00 |
| 2015 | 0.41 | 0.27 | -0.04 | 0.27 | -0.04 | 0.27 | -0.04 |
| 2016 | 1.37 | 2.72 | 2.45 | 2.72 | 2.45 | 2.72 | 2.45 |
| 2017 | 0.10 | -1.60 | -1.92 | -1.60 | -1.92 | -1.60 | -1.92 |
| 2018 | -0.13 | -0.54 | -0.82 | -0.54 | -0.82 | -0.54 | -0.82 |
| 2019 | -0.57 | -1.07 | -1.34 | -1.07 | -1.34 | -1.07 | -1.34 |
| 2020 | -1.39 | -1.89 | -2.07 | -1.89 | -2.07 | -1.89 | -2.07 |
| 2021 | 1.39 | 2.15 | 1.97 | 2.15 | 1.97 | 2.15 | 1.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: -205% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.68% against 0.49%).
- Against the market: long side 0.35% a year (Sharpe 0.18), short side 0.14% (Sharpe 0.07; positive = its names lagged the market); long share 71%. Raw: long 8.23%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 131% | 0.64% | 0.47 | 0.36 |
| mid | -43% | -0.21% | -0.15 | 0.33 |
| high | 12% | 0.06% | 0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.062% | 12.6% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.058% | -11.8% | 2478 |
| HEES@2006-01-31 | HEES | 0.055% | 11.2% | 2412 |
| AVII@2004-01-02 | SRPT | -0.051% | -10.4% | 2327 |
| MNK@2013-07-01 | MNK | -0.048% | -9.8% | 1302 |
| MOV@2004-01-02 | MOV | 0.048% | 9.7% | 2454 |
| W@2014-10-02 | W | -0.045% | -9.1% | 1574 |
| USNA@2004-01-02 | USNA | 0.044% | 8.9% | 2466 |
| URI@2004-01-02 | URI | 0.042% | 8.6% | 2491 |
| AMD@2004-01-02 | AMD | -0.041% | -8.3% | 1532 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00093 | 230.9% | -0.2150% | -4.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00125 | 168.1% | -0.2105% | -4.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00112 | 171.6% | -0.1924% | -3.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00211 | 87.7% | 0.1848% | 3.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00088 | 193.5% | -0.1701% | -3.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00128 | 124.5% | -0.1599% | -3.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00135 | 112.4% | -0.1514% | -3.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00053 | 281.1% | -0.1497% | -3.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00161 | 91.1% | 0.1463% | 3.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00167 | 86.9% | -0.1452% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.67 | 0.25 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **58,690**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
