# r2_lc11_passenger_rev__both_ownok

As both, passengers with own single-ticker news kept.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.18 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.12 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 231% / 26% / 1628% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.85 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0103 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.22% / 0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | 0.05 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | -0.15 | -0.11 |
| residual Sharpe after momentum and reversal | -0.18 | -0.07 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.16 |
| rank IC x 100 | -0.19 | -0.12 |
| IC t-stat | -0.85 | -0.67 |
| P&L t-stat, gross, unsmoothed | -0.50 | -0.37 |
| Sharpe, gross, best-net half-life | -0.04 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.02 | **-0.18** | -0.05 | 0.18 | 0.06 |
| unsmoothed (h0) | -0.15 | -0.21 | 0.01 | 0.12 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.10 | -0.12 | 0.11 | -0.08 | -0.03 | -0.18 | -0.15 | 0.02 | -0.04 | 0.04 | 0.12 | 0.13 | 0.12 | 0.01 | 0.11 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.62 | -0.15 | -22.11% | 20.92% | 166.0% |
| 2 | -2.18 | -0.20 | -8.76% | 7.69% | 61.1% |
| 5 | -1.35 | -0.09 | -4.58% | 4.03% | 32.0% |
| 10 | -0.91 | -0.03 | -2.78% | 2.45% | 19.5% |
| 20 | -0.65 | -0.02 | -1.84% | 1.55% | 12.3% |
| 40 | -0.50 | -0.02 | -1.38% | 1.06% | 8.4% |
| 60 | -0.45 | -0.04 | -1.26% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.40 | 0.12 | -0.14 | 0.26 | 0.01 | 0.18 | 0.32 | 0.28 | 0.17 | 0.07 | -0.38 | -0.37 | 0.24 | 0.29 | 0.17 | -0.01 | -0.01 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.03 | 1.97 | 1.01 | 0.13 | -3.48 | 2.02 | 1.42 |
| 2013 | -0.53 | -1.09 | -2.04 | -0.68 | -5.27 | -0.71 | -1.31 |
| 2014 | -1.06 | 0.01 | -1.01 | -0.47 | -5.64 | 0.00 | -0.58 |
| 2015 | -0.59 | -0.80 | -1.61 | -0.86 | -4.76 | -0.80 | -1.26 |
| 2016 | -0.29 | 0.89 | -0.08 | 0.02 | -4.50 | 0.69 | 0.11 |
| 2017 | 1.86 | 3.07 | 1.95 | 3.62 | -0.69 | 1.71 | 1.06 |
| 2018 | 0.99 | 1.32 | 0.32 | 0.07 | -4.01 | 1.01 | 0.36 |
| 2019 | -0.36 | -0.40 | -1.32 | -1.33 | -4.68 | 0.88 | 0.26 |
| 2020 | -1.45 | 0.24 | -0.28 | -0.80 | -3.57 | 0.25 | -0.15 |
| 2021 | -1.54 | -1.50 | -1.81 | -0.46 | -2.52 | -1.55 | -1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.02

- Top 1% of name-days: 231% of the gross P&L (26% of the absolute contributions); top 10 names: 1628%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.30% against -0.04%).
- Against the market: long side -0.24% a year (Sharpe -0.13), short side 0.21% (Sharpe 0.08; positive = its names lagged the market); long share 877%. Raw: long 7.61%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1547% | -0.66% | -0.52 | 0.17 |
| mid | -811% | 0.35% | 0.30 | 0.25 |
| high | -636% | 0.27% | 0.10 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | -0.260% | 609.8% | 142 |
| IPOC@2020-06-12 | CLOV | -0.249% | 583.4% | 128 |
| GME@2004-01-02 | GME | -0.136% | 317.5% | 2285 |
| CGC@2018-05-24 | CGC | 0.118% | -277.4% | 652 |
| TSLA@2010-06-29 | TSLA | -0.112% | 261.6% | 2517 |
| AMC@2013-12-18 | AMC | 0.111% | -259.3% | 1491 |
| NFLX@2004-01-02 | NFLX | -0.101% | 236.5% | 2517 |
| SAVE@2011-05-26 | SAVE | 0.094% | -221.3% | 2412 |
| ROKU@2017-09-28 | ROKU | -0.084% | 196.9% | 819 |
| FDX@2004-01-02 | FDX | -0.077% | 180.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.06125 | -41.2% | 2.5236% | -591.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.02196 | 85.8% | -1.8844% | 441.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01131 | 95.2% | -1.0773% | 252.6% |  |
| 2021-01-06 | APHA@2018-11-02 | APHA | -0.09070 | 11.9% | -1.0764% | 252.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00780 | 134.8% | -1.0519% | 246.6% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | -0.02665 | 32.4% | -0.8647% | 202.7% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.01653 | -49.7% | 0.8213% | -192.6% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.01427 | 50.9% | -0.7266% | 170.4% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.01063 | 61.6% | -0.6552% | 153.6% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | -0.01810 | -30.0% | 0.5425% | -127.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 160% of the gross P&L (53% of the absolute contributions); top 10 names: 121%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.69% against -0.94%).
- Against the market: long side -2.12% a year (Sharpe -0.49), short side 1.25% (Sharpe 0.23; positive = its names lagged the market); long share 244%. Raw: long 5.93%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 142% | -1.34% | -0.54 | 0.21 |
| mid | 22% | -0.21% | -0.06 | 0.25 |
| high | -65% | 0.61% | 0.12 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.453% | 48.0% | 2278 |
| RIMM@2004-01-02 | BB | -0.432% | 45.8% | 2302 |
| AA@2016-11-01 | AA | 0.327% | -34.6% | 1038 |
| VVUS@2004-01-02 | VVUS | 0.278% | -29.5% | 627 |
| AMC@2013-12-18 | AMC | 0.271% | -28.7% | 1487 |
| MU@2004-01-02 | MU | -0.258% | 27.4% | 2505 |
| MLNX@2007-02-08 |  | -0.239% | 25.3% | 2092 |
| NCLH@2013-01-18 | NCLH | -0.213% | 22.6% | 2003 |
| AMBA@2012-10-10 | AMBA | -0.213% | 22.5% | 2066 |
| BBBY@2004-01-02 | BBBY | -0.207% | 22.0% | 2484 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.03156 | 77.5% | 2.4471% | -26.0% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.04071 | 52.1% | -2.1217% | 22.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01460 | 134.8% | -1.9686% | 20.9% |  |
| 2021-06-02 | RIMM@2004-01-02 | BB | -0.06117 | 31.9% | -1.9525% | 20.7% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.03661 | -49.7% | 1.8190% | -19.3% |  |
| 2019-02-12 | PAMT@2012-03-22 | HEAR | -0.21443 | 7.9% | -1.7019% | 18.1% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.05172 | 32.4% | 1.6741% | -17.8% |  |
| 2021-06-10 | GME@2004-01-02 | GME | -0.05847 | -27.2% | 1.5880% | -16.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.03812 | -41.2% | 1.5706% | -16.7% |  |
| 2013-05-02 | YELP@2012-03-02 | YELP | 0.05366 | 27.4% | 1.4678% | -15.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.21 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **14,688**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
