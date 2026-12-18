# r2_xs11_unfiled_news_move__large

As (ii), large half only (market-cap rank <= 1,000).

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.52** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.48 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.51 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 38% / 63% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.53 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 0.91 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.46 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.92% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 1.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.67 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.14 | 0.22 |
| residual Sharpe after momentum and reversal | 0.48 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.65 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 1.53 | 1.16 |
| P&L t-stat, gross, unsmoothed | -0.46 | 0.71 |
| Sharpe, gross, best-net half-life | 0.51 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.47 |
| best-net half-life | 40 | 40 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.52 | **0.48** | -0.10 | 0.13 | 0.02 |
| unsmoothed (h0) | -0.14 | -0.19 | -0.05 | 0.14 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.06 | 0.06 | -0.02 | 0.03 | 0.00 | -0.12 | -0.05 | -0.06 | -0.05 | 0.01 | 0.06 | 0.01 | 0.07 | 0.00 | 0.03 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | -0.14 | -6.45% | 5.19% | 41.2% |
| 2 | -0.29 | 0.17 | -1.97% | 2.91% | 23.1% |
| 5 | 0.00 | 0.36 | 0.03% | 1.92% | 15.3% |
| 10 | 0.21 | 0.52 | 1.01% | 1.28% | 10.2% |
| 20 | 0.23 | 0.50 | 0.91% | 0.81% | 6.4% |
| 40 | 0.27 | 0.51 | 0.92% | 0.59% | 4.7% |
| 60 | 0.12 | 0.35 | 0.36% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.09 | 0.04 | 0.01 | 0.03 | 0.09 | 0.02 | 0.00 | 0.07 | 0.06 | 0.02 | -0.02 | 0.04 | 0.05 | 0.05 | 0.02 | -0.01 | -0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 0.26 | -0.12 | -0.88 | -1.79 | 0.07 | -0.22 |
| 2013 | -0.06 | -0.20 | -0.63 | -0.62 | -1.70 | 1.91 | 1.59 |
| 2014 | 0.14 | 0.20 | -0.25 | 0.37 | -0.53 | 0.29 | -0.06 |
| 2015 | 0.35 | 0.66 | 0.31 | 1.12 | 0.34 | 0.21 | -0.08 |
| 2016 | 0.35 | 2.64 | 2.32 | 2.10 | 1.38 | 1.79 | 1.51 |
| 2017 | -0.22 | -1.06 | -1.48 | -2.23 | -3.11 | -0.57 | -0.93 |
| 2018 | 0.16 | 1.54 | 1.28 | -0.84 | -1.30 | 1.40 | 1.21 |
| 2019 | -0.05 | 1.60 | 1.34 | 1.24 | 0.45 | 0.78 | 0.55 |
| 2020 | 0.03 | 0.65 | 0.46 | 0.34 | -0.10 | 0.22 | 0.04 |
| 2021 | -0.10 | -1.62 | -1.92 | -1.37 | -2.09 | -0.68 | -0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.52

- Top 1% of name-days: 85% of the gross P&L (38% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 2.39% against 2.53%).
- Against the market: long side 0.46% a year (Sharpe 0.11), short side 2.09% (Sharpe 0.49; positive = its names lagged the market); long share 18%. Raw: long 7.31%, short -4.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.40% | 0.89 | 0.06 |
| mid | -21% | -0.53% | -0.18 | 0.20 |
| high | 66% | 1.66% | 0.43 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DISH@2004-01-02 | DISH | 0.445% | 17.6% | 1981 |
| TXT@2004-01-02 | TXT | 0.442% | 17.5% | 1089 |
| EROS@2013-11-13 | EROS | 0.415% | 16.4% | 730 |
| GERN@2004-01-02 | GERN | 0.357% | 14.1% | 17 |
| ACB@2018-10-23 | ACB | -0.328% | -13.0% | 43 |
| VRX@2004-01-02 | BHC | 0.282% | 11.1% | 1786 |
| TSLA@2010-06-29 | TSLA | -0.278% | -11.0% | 2179 |
| MA@2006-05-25 | MA | 0.275% | 10.9% | 1992 |
| RIMM@2004-01-02 | BB | -0.266% | -10.5% | 1987 |
| ONXX@2004-01-02 |  | 0.256% | 10.1% | 462 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-23 | ACB@2018-10-23 | ACB | 0.11412 | -29.4% | -3.3518% | -13.3% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.03891 | -62.9% | 2.4480% | 9.7% |  |
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.05165 | -41.8% | -2.1598% | -8.5% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.04773 | 43.1% | 2.0555% | 8.1% |  |
| 2020-09-22 | ACB@2018-10-23 | ACB | 0.12538 | 15.8% | 1.9839% | 7.9% |  |
| 2019-10-22 | BIIB@2004-01-02 | BIIB | -0.06945 | 26.1% | -1.8133% | -7.2% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | 0.03150 | 51.9% | 1.6340% | 6.5% |  |
| 2021-01-07 | SSYS@2004-01-02 | SSYS | -0.03102 | 39.0% | -1.2088% | -4.8% |  |
| 2016-10-31 | TMH@2009-12-16 | TMH | -0.07016 | 16.4% | -1.1534% | -4.6% |  |
| 2019-08-26 | CREE@2004-01-02 | CREE | -0.13691 | -8.3% | 1.1395% | 4.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 217% of the gross P&L (13% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.85% against -1.09%).
- Against the market: long side -0.28% a year (Sharpe -0.04), short side -0.88% (Sharpe -0.17; positive = its names lagged the market); long share 24%. Raw: long 3.95%, short -5.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | 0.06% | 0.02 | 0.05 |
| mid | 162% | -1.77% | -0.49 | 0.15 |
| high | -56% | 0.62% | 0.09 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NKTR@2004-01-02 | NKTR | -0.749% | 68.5% | 9 |
| MRNA@2018-12-07 | MRNA | -0.525% | 48.0% | 107 |
| ALNY@2004-05-28 | ALNY | 0.399% | -36.5% | 193 |
| RIMM@2004-01-02 | BB | -0.382% | 35.0% | 242 |
| AGIO@2013-07-24 | AGIO | 0.338% | -30.9% | 20 |
| NEOG@2004-01-02 | NEOG | -0.327% | 29.9% | 9 |
| ISIS@2004-01-02 | IONS | 0.322% | -29.5% | 104 |
| STM@2004-01-02 | STM | -0.305% | 27.9% | 77 |
| ONXX@2004-01-02 | ONXX | 0.297% | -27.2% | 20 |
| IPXL@2004-01-02 | IPXL | 0.292% | -26.7% | 19 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-06-04 | NKTR@2004-01-02 | NKTR | 0.25102 | -41.8% | -10.4965% | 96.2% |  |
| 2016-08-04 | INOV@2015-02-12 | INOV | 0.13517 | -27.2% | -3.6757% | 33.7% |  |
| 2012-06-21 | ONXX@2004-01-02 | ONXX | 0.06852 | 43.1% | 2.9511% | -27.0% |  |
| 2018-09-25 | NEOG@2004-01-02 | NEOG | 0.16663 | -15.8% | -2.6287% | 24.1% |  |
| 2020-09-23 | ACB@2018-10-23 | ACB | 0.08439 | -29.4% | -2.4787% | 22.7% |  |
| 2015-10-30 | ABBVw@2012-12-10 | ABBV | 0.23962 | 10.1% | 2.4140% | -22.1% |  |
| 2018-06-01 | NKTR@2004-01-02 | NKTR | 0.19181 | 12.6% | 2.4087% | -22.1% |  |
| 2012-07-09 | AGP@2004-01-02 | AGP | -0.05461 | 38.0% | -2.0753% | 19.0% |  |
| 2015-03-03 | LEAF@2013-10-16 | LEAF | -0.06340 | 32.0% | -2.0317% | 18.6% |  |
| 2018-08-07 | THC@2004-01-02 | THC | 0.12703 | -15.9% | -2.0233% | 18.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.00 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **16,704**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
