# r2_ow67_13d_first_fast__rx

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; value = day-K reaction to 15:30 (+-0.2), signed.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.23 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 408% / 46% / 159% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.08 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 4.7% |
| cost-model cost a year | 2.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.66% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.25 | -0.29 |
| residual Sharpe after momentum and reversal | 0.24 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.35 |
| rank IC x 100 | 0.14 | -0.23 |
| IC t-stat | 0.50 | -1.23 |
| P&L t-stat, gross, unsmoothed | -0.87 | -1.02 |
| Sharpe, gross, best-net half-life | 0.26 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.26 | **0.24** | 0.00 | 0.03 | 0.00 |
| unsmoothed (h0) | -0.25 | -0.12 | -0.12 | -0.39 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.02 | -0.13 | 0.04 | -0.01 | -0.01 | -0.02 | -0.04 | -0.01 | 0.05 | -0.00 | -0.01 | 0.05 | 0.08 | 0.01 | 0.04 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.25 | -7.80% | 5.06% | 40.2% |
| 2 | -0.69 | -0.30 | -6.22% | 3.25% | 25.8% |
| 5 | -0.42 | -0.11 | -3.09% | 2.05% | 16.3% |
| 10 | -0.26 | 0.00 | -1.59% | 1.36% | 10.8% |
| 20 | -0.03 | 0.20 | -0.14% | 0.91% | 7.2% |
| 40 | 0.05 | 0.26 | 0.25% | 0.68% | 5.4% |
| 60 | 0.07 | 0.26 | 0.28% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.06 | 0.09 | -0.08 | 0.18 | 0.06 | 0.07 | -0.21 | -0.24 | -0.40 | -0.22 | 0.02 | 0.46 | 0.54 | 0.47 | 0.38 | 0.16 | -0.27 | -0.32 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -0.53 | -0.79 | -1.55 | -2.06 | -0.53 | -0.79 |
| 2013 | 1.14 | -1.42 | -1.72 | -0.25 | -0.64 | -1.42 | -1.72 |
| 2014 | 0.49 | 0.02 | -0.28 | -0.55 | -1.44 | 0.02 | -0.28 |
| 2015 | 0.79 | -0.02 | -0.25 | 0.02 | -0.67 | -0.02 | -0.25 |
| 2016 | -0.26 | -0.22 | -0.45 | 0.73 | 0.20 | -0.22 | -0.45 |
| 2017 | 0.56 | -1.13 | -1.33 | -0.67 | -1.37 | -1.13 | -1.33 |
| 2018 | -1.47 | 1.56 | 1.42 | -0.39 | -1.00 | 1.56 | 1.42 |
| 2019 | -0.71 | 0.47 | 0.27 | 0.50 | -0.15 | 0.47 | 0.27 |
| 2020 | 0.44 | -0.04 | -0.21 | -0.47 | -0.75 | -0.04 | -0.21 |
| 2021 | 0.65 | 1.90 | 1.72 | 0.41 | -0.15 | 1.90 | 1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.26

- Top 1% of name-days: 408% of the gross P&L (46% of the absolute contributions); top 10 names: 159%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.92% against 1.13%).
- Against the market: long side 0.47% a year (Sharpe 0.12), short side 0.66% (Sharpe 0.20; positive = its names lagged the market); long share 41%. Raw: long 8.32%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.14% | 0.05 | 0.34 |
| mid | 49% | 0.55% | 0.15 | 0.37 |
| high | 39% | 0.44% | 0.23 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TRNE@2019-05-03 | DM | 0.750% | 66.5% | 226 |
| SEND@2017-11-15 |  | 0.476% | 42.2% | 80 |
| CWEI@2004-01-02 |  | -0.443% | -39.3% | 1340 |
| VRM@2020-06-09 | VRM | 0.386% | 34.2% | 149 |
| SIEN@2014-10-29 | SIEN | 0.381% | 33.7% | 292 |
| IPOA@2017-09-29 | SPCE | 0.332% | 29.4% | 543 |
| FLGT@2016-09-29 | FLGT | -0.300% | -26.6% | 442 |
| BLI@2004-01-02 | BIG | 0.228% | 20.2% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.209% | -18.6% | 981 |
| VVI@2004-01-02 | VVI | 0.191% | 16.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.18644 | 35.5% | 6.6264% | 58.8% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.02200 | 76.6% | 1.6849% | 15.0% |  |
| 2018-11-19 | SEND@2017-11-15 | SEND | 0.10734 | -13.9% | -1.4973% | -13.3% |  |
| 2018-11-12 | SEND@2017-11-15 | SEND | 0.14668 | -9.4% | -1.3752% | -12.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00788 | 168.1% | 1.3251% | 11.8% |  |
| 2021-02-18 | TRNE@2019-05-03 | DM | -0.12834 | -9.9% | 1.2688% | 11.3% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.02203 | 57.1% | 1.2586% | 11.2% |  |
| 2021-08-12 | VRM@2020-06-09 | VRM | -0.05981 | -20.0% | 1.1944% | 10.6% |  |
| 2019-03-13 | SIEN@2014-10-29 | SIEN | -0.04135 | -28.6% | 1.1847% | 10.5% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | 0.01743 | 65.4% | 1.1402% | 10.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.25

- Top 1% of name-days: 44% of the gross P&L (56% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -1.97% against -2.55%).
- Against the market: long side -2.88% a year (Sharpe -0.33), short side 0.34% (Sharpe 0.05; positive = its names lagged the market); long share 114%. Raw: long 2.26%, short -4.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | -0.04% | -0.01 | 0.25 |
| mid | 47% | -1.21% | -0.18 | 0.26 |
| high | 51% | -1.31% | -0.19 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | 1.140% | -44.7% | 1906 |
| NCLH@2013-01-18 | NCLH | -0.806% | 31.6% | 1533 |
| ARIA@2004-01-02 |  | -0.787% | 30.9% | 966 |
| DRIV@2004-01-02 |  | -0.616% | 24.2% | 605 |
| TERP@2014-07-18 | TERP | 0.601% | -23.6% | 990 |
| CUTR@2004-03-31 | CUTR | -0.592% | 23.2% | 734 |
| LXU@2004-01-02 | LXU | -0.575% | 22.6% | 1239 |
| CWEI@2004-01-02 |  | -0.538% | 21.1% | 1035 |
| ABMD@2004-01-02 | ABMD | 0.508% | -19.9% | 1905 |
| MW@2004-01-02 | TLRD | 0.497% | -19.5% | 1506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.23966 | -44.4% | -10.6515% | 41.8% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | -0.26173 | 37.4% | -9.7995% | 38.5% |  |
| 2020-02-20 | PDX@2004-01-02 | MD | -0.35214 | -21.2% | 7.4561% | -29.3% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | -0.26864 | -27.5% | 7.3853% | -29.0% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.34505 | -20.1% | -6.9243% | 27.2% |  |
| 2020-06-11 | BNFT@2013-09-18 | BNFT | -0.29357 | -19.4% | 5.6906% | -22.3% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.22741 | -21.7% | -4.9402% | 19.4% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | -0.28646 | 15.3% | -4.3773% | 17.2% |  |
| 2020-06-16 | BNFT@2013-09-18 | BNFT | -0.28376 | 15.2% | -4.3098% | 16.9% |  |
| 2020-03-17 | WPXw@2011-12-12 | WPX | -0.28938 | -14.7% | 4.2430% | -16.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.13 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **53,720**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
