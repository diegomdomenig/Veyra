# r2_al23_rec_event_surge__flag1_m3

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c over the trailing 3 months; x = -1 where SURGE >= 1, else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.67 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.73 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 21% / 22% |
| rank IC (1 session ahead), mean | 0.0119 |
| IC information ratio, annualised | 1.46 |
| IC t-stat (Newey-West, 10 lags) | 4.57 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0119 / 4.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 2.13% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.53% / 1.19% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.64 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.12 | 0.05 |
| residual Sharpe after momentum and reversal | 0.67 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.50 |
| rank IC x 100 | 1.19 | 0.28 |
| IC t-stat | 4.57 | 1.50 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.18 |
| Sharpe, gross, best-net half-life | 0.73 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.53 |
| best-net half-life | 40 | 40 |
| style R² | 0.05 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.73 | **0.67** | 0.14 | 0.01 | 0.03 |
| unsmoothed (h0) | 0.12 | 0.10 | 0.07 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | 0.07 | 0.01 | 0.00 | -0.04 | 0.17 | -0.01 | 0.09 | -0.01 | -0.09 | -0.11 | -0.04 | -0.11 | 0.02 | 0.05 | 0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.07 | 0.12 | -0.32% | 0.63% | 5.0% |
| 2 | 0.04 | 0.22 | 0.18% | 0.56% | 4.4% |
| 5 | 0.20 | 0.37 | 0.86% | 0.51% | 4.1% |
| 10 | 0.37 | 0.53 | 1.60% | 0.47% | 3.7% |
| 20 | 0.53 | 0.69 | 2.17% | 0.41% | 3.3% |
| 40 | 0.57 | 0.73 | 2.13% | 0.36% | 2.9% |
| 60 | 0.51 | 0.67 | 1.83% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.19 | 1.16 | 1.16 | 1.11 | 1.10 | 1.02 | 1.06 | 1.06 | 1.10 | 1.11 | 1.10 | 1.08 | 1.03 | 1.02 | 0.98 | 0.95 | 0.93 | 0.92 | 0.91 | 0.86 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.80 | -0.07 | -0.20 | -0.06 | -0.20 | -0.07 | -0.20 |
| 2013 | 1.52 | 0.94 | 0.73 | 1.90 | 1.60 | 0.94 | 0.73 |
| 2014 | 1.69 | 0.60 | 0.39 | -0.40 | -0.67 | 0.60 | 0.39 |
| 2015 | 0.67 | 1.69 | 1.52 | 1.12 | 0.88 | 1.69 | 1.52 |
| 2016 | 1.06 | 0.84 | 0.66 | -0.74 | -0.99 | 0.84 | 0.66 |
| 2017 | 0.19 | -1.67 | -1.86 | -1.59 | -1.79 | -1.67 | -1.86 |
| 2018 | 1.23 | 1.60 | 1.40 | 0.22 | -0.02 | 1.60 | 1.40 |
| 2019 | 1.09 | 0.99 | 0.87 | 0.32 | 0.18 | 0.99 | 0.87 |
| 2020 | 1.27 | 1.34 | 1.19 | 0.97 | 0.78 | 1.34 | 1.19 |
| 2021 | 1.85 | 0.60 | 0.46 | 0.09 | -0.10 | 0.60 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.73

- Top 1% of name-days: 3% of the gross P&L (21% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.59% against 2.73%).
- Against the market: long side 1.53% a year (Sharpe 0.36), short side 1.19% (Sharpe 0.23; positive = its names lagged the market); long share 56%. Raw: long 8.69%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.03% | 0.48 | 0.18 |
| mid | 40% | 1.08% | 0.48 | 0.22 |
| high | 23% | 0.62% | 0.26 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AKN@2004-11-24 | AKRX | 0.323% | 11.8% | 1572 |
| ABT@2004-01-02 | ABT | -0.277% | -10.2% | 2328 |
| HTWR@2009-02-25 |  | 0.250% | 9.2% | 820 |
| VRAY@2016-03-31 | VRAY | 0.246% | 9.0% | 273 |
| VRX@2004-01-02 | BHC | 0.234% | 8.6% | 2328 |
| SYK@2004-01-02 | SYK | -0.213% | -7.8% | 2328 |
| SPPI@2004-01-02 | SPPI | 0.206% | 7.6% | 1403 |
| RDYN@2006-06-28 | CSII | 0.195% | 7.1% | 1616 |
| ICUI@2004-01-02 | ICUI | -0.185% | -6.8% | 2328 |
| ZMH@2004-01-02 | ZBH | -0.178% | -6.5% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.04311 | -54.0% | 2.3283% | 8.6% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03696 | -60.0% | 2.2178% | 8.1% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.03721 | 46.8% | -1.7411% | -6.4% |  |
| 2020-03-19 | ITEK@2015-02-18 | RCKT | -0.04687 | 32.9% | -1.5400% | -5.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.02454 | -51.5% | 1.2628% | 4.6% |  |
| 2020-03-16 | ITEK@2015-02-18 | RCKT | -0.04759 | -22.0% | 1.0452% | 3.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00522 | 199.7% | -1.0428% | -3.8% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.04371 | -23.8% | 1.0409% | 3.8% |  |
| 2017-03-27 | IPXL@2004-01-02 | IPXL | -0.02756 | 37.3% | -1.0281% | -3.8% |  |
| 2021-02-10 | THS@2005-06-28 | THS | -0.05204 | 19.4% | -1.0087% | -3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -476% of the gross P&L (26% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.43% against 0.55%).
- Against the market: long side 1.58% a year (Sharpe 0.35), short side -1.05% (Sharpe -0.18; positive = its names lagged the market); long share 297%. Raw: long 8.74%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 189% | 1.04% | 0.43 | 0.17 |
| mid | 15% | 0.08% | 0.03 | 0.22 |
| high | -104% | -0.57% | -0.18 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.349% | 63.8% | 1302 |
| MDT@2004-01-02 | MDT | -0.307% | -56.1% | 2328 |
| SPPI@2004-01-02 | SPPI | 0.297% | 54.4% | 1403 |
| ABT@2004-01-02 | ABT | -0.272% | -49.7% | 2328 |
| RDYN@2006-06-28 | CSII | 0.250% | 45.7% | 1616 |
| TFX@2004-01-02 | TFX | -0.234% | -42.8% | 2328 |
| ABMD@2004-01-02 | ABMD | 0.232% | 42.5% | 2328 |
| VRAY@2016-03-31 | VRAY | 0.209% | 38.2% | 273 |
| BDX@2004-01-02 | BDX | -0.207% | -37.9% | 2328 |
| DF@2004-01-02 | DF | -0.207% | -37.9% | 1530 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.04941 | -60.0% | 2.9646% | 54.3% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.07863 | -35.2% | 2.7644% | 50.6% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.04600 | -54.0% | 2.4845% | 45.5% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.04908 | 46.8% | -2.2964% | -42.0% |  |
| 2014-12-08 | CBST@2004-01-02 | CBST | -0.04010 | 35.3% | -1.4149% | -25.9% |  |
| 2021-02-10 | THS@2005-06-28 | THS | -0.07036 | 19.4% | -1.3639% | -25.0% |  |
| 2017-03-27 | IPXL@2004-01-02 | IPXL | -0.03594 | 37.3% | -1.3405% | -24.5% |  |
| 2020-11-09 | QDEL@2004-01-02 | QDEL | -0.04757 | -28.1% | 1.3389% | 24.5% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.05232 | -23.8% | 1.2461% | 22.8% |  |
| 2019-07-24 | IART@2004-01-02 | IART | -0.08875 | 14.0% | -1.2382% | -22.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.06 | 0.97 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **26,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
