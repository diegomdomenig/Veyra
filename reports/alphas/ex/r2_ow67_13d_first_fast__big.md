# r2_ow67_13d_first_fast__big

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; more liquid half at K-1.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.29** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.22 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.28 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 52% / 76% |
| rank IC (1 session ahead), mean | 0.0071 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.38 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.53 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -3.43% |
| daily turnover | 8.8% |
| cost-model cost a year | 4.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.46% / -0.62% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.29 | -0.23 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | -0.41 | -0.42 |
| residual Sharpe after momentum and reversal | -0.22 | -0.27 |
| Sharpe, gross, returns clipped at ±30% | -0.28 | -0.27 |
| rank IC x 100 | 0.71 | 0.18 |
| IC t-stat | 2.15 | 0.80 |
| P&L t-stat, gross, unsmoothed | -1.38 | -1.42 |
| Sharpe, gross, best-net half-life | -0.31 | -0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.38 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.29 | **-0.22** | -0.14 | -0.10 | 0.01 |
| unsmoothed (h0) | -0.41 | -0.35 | -0.06 | -0.14 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.04 | 0.00 | 0.03 | 0.01 | -0.11 | -0.04 | -0.03 | 0.00 | 0.06 | 0.07 | 0.03 | 0.07 | -0.06 | 0.03 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | -0.41 | -6.59% | 3.12% | 24.7% |
| 2 | -0.61 | -0.30 | -5.04% | 2.38% | 18.9% |
| 5 | -0.53 | -0.29 | -4.04% | 1.62% | 12.8% |
| 10 | -0.52 | -0.31 | -3.43% | 1.11% | 8.8% |
| 20 | -0.63 | -0.45 | -3.42% | 0.71% | 5.6% |
| 40 | -0.84 | -0.68 | -3.99% | 0.54% | 4.3% |
| 60 | -0.87 | -0.71 | -3.96% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.71 | 0.44 | 0.33 | 0.44 | 0.17 | -0.02 | -0.06 | -0.06 | -0.16 | 0.31 | 0.48 | 0.23 | 0.26 | 0.33 | -0.24 | -0.27 | -0.09 | -0.28 | -0.45 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.62 | 0.26 | -1.88 | -2.41 | 0.90 | 0.59 |
| 2013 | 1.50 | 0.19 | -0.16 | -0.44 | -0.71 | -0.37 | -0.64 |
| 2014 | -0.46 | -0.48 | -0.87 | 0.20 | -0.50 | -0.92 | -1.24 |
| 2015 | 1.33 | 1.40 | 1.07 | 0.95 | 0.49 | 0.45 | 0.19 |
| 2016 | 0.27 | 0.69 | 0.43 | -0.27 | -0.69 | 0.57 | 0.34 |
| 2017 | -0.73 | -2.78 | -3.04 | -1.07 | -1.55 | -2.25 | -2.48 |
| 2018 | 0.55 | 0.67 | 0.46 | -0.60 | -0.94 | 0.66 | 0.49 |
| 2019 | 0.49 | -0.22 | -0.44 | -0.76 | -1.20 | -0.37 | -0.56 |
| 2020 | 2.76 | -0.79 | -0.97 | -0.45 | -0.74 | -0.64 | -0.78 |
| 2021 | 2.16 | -1.32 | -1.48 | -0.12 | -0.56 | -1.23 | -1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.29

- Top 1% of name-days: 37% of the gross P&L (52% of the absolute contributions); top 10 names: 76%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -2.12% against -2.21%).
- Against the market: long side -2.30% a year (Sharpe -0.28), short side 0.16% (Sharpe 0.05; positive = its names lagged the market); long share 107%. Raw: long 3.63%, short -5.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | 0.44% | 0.17 | 0.17 |
| mid | 150% | -3.31% | -0.50 | 0.31 |
| high | -30% | 0.67% | 0.12 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OLN@2004-01-02 | OLN | -1.636% | 74.2% | 2200 |
| VRM@2020-06-09 | VRM | -1.213% | 55.0% | 120 |
| FLGT@2016-09-29 | FLGT | 0.828% | -37.5% | 361 |
| RDC@2004-01-02 |  | -0.455% | 20.6% | 1635 |
| SEND@2017-11-15 |  | 0.407% | -18.5% | 63 |
| FD@2004-01-02 | M | 0.394% | -17.8% | 2180 |
| CBPO@2009-12-02 | CBPO | -0.381% | 17.3% | 1283 |
| CSTR@2004-01-02 |  | 0.379% | -17.2% | 1063 |
| AVZ@2004-01-02 | IVZ | 0.368% | -16.7% | 2200 |
| TRNE@2019-05-03 | DM | -0.367% | 16.6% | 170 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-12 | VRM@2020-06-09 | VRM | 0.36551 | -20.0% | -7.2986% | 33.1% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.20324 | 35.5% | 7.2233% | -32.8% |  |
| 2020-04-29 | CAKE@2004-01-02 | CAKE | 0.36671 | 14.2% | 5.2093% | -23.6% |  |
| 2019-09-12 | MW@2004-01-02 | TLRD | 0.15774 | -29.8% | -4.7079% | 21.4% |  |
| 2020-03-09 | OLN@2004-01-02 | OLN | 0.26697 | -15.1% | -4.0232% | 18.3% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.17726 | -21.7% | -3.8508% | 17.5% |  |
| 2020-03-16 | BLI@2004-01-02 | BIG | 0.15255 | -24.6% | -3.7515% | 17.0% |  |
| 2020-05-01 | CAKE@2004-01-02 | CAKE | 0.37466 | -9.7% | -3.6307% | 16.5% |  |
| 2020-03-05 | OLN@2004-01-02 | OLN | 0.34767 | -10.4% | -3.6258% | 16.5% |  |
| 2020-05-08 | CAKE@2004-01-02 | CAKE | 0.37494 | 8.9% | 3.3490% | -15.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: 81% of the gross P&L (55% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -3.07% against -3.35%).
- Against the market: long side -4.09% a year (Sharpe -0.47), short side 0.71% (Sharpe 0.20; positive = its names lagged the market); long share 121%. Raw: long 1.22%, short -4.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | -0.03% | -0.01 | 0.11 |
| mid | 119% | -3.99% | -0.67 | 0.18 |
| high | -20% | 0.67% | 0.10 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NCLH@2013-01-18 | NCLH | 0.806% | -24.0% | 1005 |
| ARIA@2004-01-02 |  | -0.789% | 23.5% | 679 |
| BLI@2004-01-02 | BIG | -0.530% | 15.8% | 1272 |
| BWLD@2004-01-02 |  | 0.454% | -13.5% | 833 |
| TERP@2014-07-18 | TERP | 0.442% | -13.2% | 617 |
| OCN@2004-01-02 | OCN | 0.432% | -12.9% | 630 |
| MW@2004-01-02 | TLRD | 0.422% | -12.6% | 1026 |
| OLN@2004-01-02 | OLN | -0.398% | 11.9% | 1272 |
| PLUG@2004-01-02 | PLUG | 0.397% | -11.9% | 197 |
| ABMD@2004-01-02 | ABMD | -0.387% | 11.5% | 1271 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-31 | ARIA@2004-01-02 | ARIA | 0.23966 | -44.4% | -10.6515% | 31.8% |  |
| 2018-11-07 | SEND@2017-11-15 | SEND | 0.15665 | 35.5% | 5.5677% | -16.6% |  |
| 2020-03-19 | WPXw@2011-12-12 | WPX | 0.14808 | 37.4% | 5.5443% | -16.6% |  |
| 2020-04-29 | CAKE@2004-01-02 | CAKE | 0.36671 | 14.2% | 5.2093% | -15.6% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.22741 | -21.7% | -4.9402% | 14.8% |  |
| 2015-12-09 | TERP@2014-07-18 | TERP | 0.19860 | 24.0% | 4.7700% | -14.3% |  |
| 2018-08-24 | CBPO@2009-12-02 | CBPO | 0.28518 | -15.8% | -4.5193% | 13.5% |  |
| 2020-03-18 | WPXw@2011-12-12 | WPX | 0.14779 | -27.5% | -4.0630% | 12.1% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | 0.24503 | -15.7% | -3.8490% | 11.5% |  |
| 2016-07-27 | BWLD@2004-01-02 | BWLD | 0.37137 | 10.0% | 3.7188% | -11.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.57 | 0.81 |

## Trials

Trials in this window, every evaluation counted: **53,370**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
