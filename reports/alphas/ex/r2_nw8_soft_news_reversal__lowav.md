# r2_nw8_soft_news_reversal__lowav

As main on soft days with ordinary volume: dollar volume of k below 1.5x its 63-session mean (event study: heavy-volume soft days continue).

Family NW, catalogue idea NW8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.18 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.29 / -0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 15% / -839% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.58 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0035 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.13 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.92 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -1.31% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.14% / -0.66% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.18.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | 0.34 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.04 | 0.34 |
| residual Sharpe after momentum and reversal | -0.18 | 0.16 |
| Sharpe, gross, returns clipped at ±30% | -0.29 | 0.18 |
| rank IC x 100 | -0.03 | 0.06 |
| IC t-stat | -0.58 | 0.87 |
| P&L t-stat, gross, unsmoothed | -0.13 | 1.08 |
| Sharpe, gross, best-net half-life | -0.22 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.51 | -0.21 |
| best-net half-life | 40 | 2 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.04 | **-0.18** | 0.05 | 0.30 | 0.03 |
| unsmoothed (h0) | -0.04 | -0.18 | 0.05 | 0.30 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | 0.07 | -0.02 | -0.04 | 0.08 | -0.07 | -0.03 | -0.04 | -0.08 | 0.04 | 0.05 | -0.00 | 0.04 | 0.03 | 0.03 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.92 | -0.04 | -6.27% | 5.89% | 46.8% |
| 2 | -0.67 | -0.17 | -4.33% | 3.10% | 24.6% |
| 5 | -0.91 | -0.43 | -4.31% | 2.06% | 16.4% |
| 10 | -0.88 | -0.53 | -3.92% | 1.36% | 10.8% |
| 20 | -0.58 | -0.29 | -2.19% | 0.85% | 6.7% |
| 40 | -0.51 | -0.22 | -1.31% | 0.50% | 4.0% |
| 60 | -0.52 | -0.24 | -1.29% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.03 | -0.07 | 0.04 | 0.01 | 0.01 | 0.13 | 0.04 | 0.10 | 0.05 | 0.02 | -0.07 | -0.05 | 0.00 | 0.04 | -0.03 | 0.03 | 0.06 | -0.09 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | -0.66 | -2.00 | -0.66 | -2.00 | -0.41 | -0.74 |
| 2013 | 0.17 | -0.61 | -2.26 | -0.61 | -2.26 | -0.36 | -0.74 |
| 2014 | 0.11 | -1.30 | -3.26 | -1.30 | -3.26 | 0.05 | -0.56 |
| 2015 | -0.39 | 0.26 | -0.93 | 0.26 | -0.93 | -0.92 | -1.28 |
| 2016 | -0.16 | 0.77 | -0.04 | 0.77 | -0.04 | 0.17 | -0.16 |
| 2017 | -0.01 | 0.08 | -0.92 | 0.08 | -0.92 | 0.38 | 0.09 |
| 2018 | 0.17 | 0.07 | -0.95 | 0.07 | -0.95 | -1.78 | -2.04 |
| 2019 | 0.02 | 0.38 | -0.46 | 0.38 | -0.46 | -0.62 | -0.77 |
| 2020 | 0.11 | 0.62 | 0.19 | 0.62 | 0.19 | 0.54 | 0.25 |
| 2021 | -0.07 | -1.19 | -2.50 | -1.19 | -2.50 | 0.57 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.04

- Top 1% of name-days: -48% of the gross P&L (15% of the absolute contributions); top 10 names: -839%.
- Returns clipped at ±30%: gross Sharpe -0.29 (return a year -1.56% against -0.26%).
- Against the market: long side 2.82% a year (Sharpe 0.44), short side -3.10% (Sharpe -0.72; positive = its names lagged the market); long share -1028%. Raw: long 9.89%, short -10.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -374% | 0.96% | 0.38 | 0.06 |
| mid | 58% | -0.15% | -0.03 | 0.10 |
| high | 416% | -1.07% | -0.26 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | 1.244% | -485.2% | 12 |
| VRX@2004-01-02 | BHC | 0.410% | -159.8% | 79 |
| GMCR@2004-01-02 | GMCR | 0.397% | -154.9% | 25 |
| BIIB@2004-01-02 | BIIB | -0.365% | 142.6% | 113 |
| MAT@2004-01-02 | MAT | -0.337% | 131.6% | 21 |
| WYNN@2004-01-02 | WYNN | 0.279% | -108.8% | 125 |
| SRNE@2013-10-25 | SRNE | -0.274% | 107.1% | 21 |
| CGEN@2004-01-02 | CGEN | 0.273% | -106.5% | 14 |
| PLUG@2004-01-02 | PLUG | 0.263% | -102.7% | 35 |
| P@2011-06-15 | P | 0.263% | -102.5% | 82 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.07401 | 171.6% | 12.6992% | -496.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.05131 | 71.9% | 3.6912% | -144.2% |  |
| 2017-11-13 | MAT@2004-01-02 | MAT | -0.14164 | 20.7% | -2.9258% | 114.3% |  |
| 2016-11-01 | VRX@2004-01-02 | VRX | 0.06119 | 33.7% | 2.0648% | -80.6% |  |
| 2017-11-07 | VRX@2004-01-02 | VRX | 0.11570 | 17.1% | 1.9796% | -77.3% |  |
| 2020-05-29 | CGEN@2004-01-02 | CGEN | 0.08097 | 24.3% | 1.9687% | -76.9% |  |
| 2020-11-09 | BIIB@2004-01-02 | BIIB | 0.06711 | -28.2% | -1.8904% | 73.8% |  |
| 2021-05-19 | LBIO@2015-02-26 | IOVA | 0.04760 | -39.5% | -1.8778% | 73.3% |  |
| 2020-03-18 | WEN@2004-01-02 | WEN | 0.06211 | -28.9% | -1.7923% | 70.0% |  |
| 2017-07-05 | DBD@2004-01-02 | DBD | -0.07546 | -22.9% | 1.7249% | -67.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.13 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **66,635**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
