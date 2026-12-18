# r2_ow67_13d_first_fast__sd

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; only filings accepted before 15:30 (same-day, b).

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.28** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.20 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.27 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 54% / -13% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.90 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.75 |
| Sharpe, net of the cost model ($100M) | -3.83 |
| annual return, net of 5 bps | -4.82% |
| daily turnover | 20.1% |
| cost-model cost a year | 33.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.78% / -0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.17.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.28 | -0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.28 | -0.28 |
| residual Sharpe after momentum and reversal | -0.20 | -0.25 |
| Sharpe, gross, returns clipped at ±30% | -0.27 | -0.27 |
| rank IC x 100 | 0.51 | -0.26 |
| IC t-stat | 1.46 | -1.12 |
| P&L t-stat, gross, unsmoothed | -0.90 | -0.90 |
| Sharpe, gross, best-net half-life | -0.28 | -0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.62 | -0.47 |
| best-net half-life | 0 | 20 |
| style R² | 0.02 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.28 | **-0.20** | -0.07 | -0.17 | 0.01 |
| unsmoothed (h0) | -0.28 | -0.20 | -0.07 | -0.17 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | -0.00 | 0.03 | 0.01 | 0.03 | -0.02 | 0.09 | 0.00 | 0.01 | 0.00 | 0.01 | -0.04 | -0.01 | 0.01 | 0.02 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.28 | -4.82% | 2.53% | 20.1% |
| 2 | -1.05 | -0.79 | -8.65% | 2.04% | 16.2% |
| 5 | -0.87 | -0.66 | -6.86% | 1.50% | 11.9% |
| 10 | -0.79 | -0.60 | -5.24% | 1.03% | 8.2% |
| 20 | -0.67 | -0.50 | -3.73% | 0.68% | 5.4% |
| 40 | -0.67 | -0.51 | -3.18% | 0.51% | 4.1% |
| 60 | -0.66 | -0.50 | -2.99% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.25 | 0.44 | 0.57 | 0.25 | 0.40 | 0.46 | 0.16 | 0.20 | 0.09 | 0.28 | 0.29 | 0.46 | 0.49 | 0.04 | 0.15 | 0.45 | 0.20 | 0.27 | 0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.79 | -1.53 | -1.85 | -1.53 | -1.85 | -1.53 | -1.85 |
| 2013 | 0.50 | 1.00 | 0.41 | 1.00 | 0.41 | 1.00 | 0.41 |
| 2014 | 0.12 | -0.94 | -1.39 | -0.94 | -1.39 | -0.94 | -1.39 |
| 2015 | 0.17 | 0.77 | 0.45 | 0.77 | 0.45 | 0.77 | 0.45 |
| 2016 | 0.70 | 0.98 | 0.67 | 0.98 | 0.67 | 0.98 | 0.67 |
| 2017 | -1.25 | -1.42 | -1.80 | -1.42 | -1.80 | -1.42 | -1.80 |
| 2018 | 0.33 | 0.60 | 0.20 | 0.60 | 0.20 | 0.60 | 0.20 |
| 2019 | 1.12 | -1.59 | -1.95 | -1.59 | -1.95 | -1.59 | -1.95 |
| 2020 | 2.13 | -0.62 | -0.80 | -0.62 | -0.80 | -0.62 | -0.80 |
| 2021 | 1.91 | 0.69 | 0.33 | 0.69 | 0.33 | 0.69 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.28

- Top 1% of name-days: 47% of the gross P&L (54% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -2.06% against -2.18%).
- Against the market: long side -1.78% a year (Sharpe -0.23), short side -0.39% (Sharpe -0.14; positive = its names lagged the market); long share 82%. Raw: long -1.45%, short -0.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | -0.59% | -0.11 | 0.14 |
| mid | 87% | -1.90% | -0.36 | 0.15 |
| high | -14% | 0.31% | 0.08 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXU@2004-01-02 | LXU | 0.756% | -34.7% | 738 |
| TERP@2014-07-18 | TERP | 0.632% | -29.0% | 561 |
| DRIV@2004-01-02 |  | -0.619% | 28.4% | 361 |
| BLI@2004-01-02 | BIG | -0.533% | 24.4% | 1058 |
| TSEM@2004-01-02 | TSEM | 0.509% | -23.3% | 717 |
| RDC@2004-01-02 |  | -0.490% | 22.5% | 831 |
| BWLD@2004-01-02 |  | 0.444% | -20.3% | 711 |
| BNFT@2013-09-18 | BNFT | -0.430% | 19.7% | 562 |
| STAY@2013-11-13 |  | 0.406% | -18.6% | 701 |
| OLN@2004-01-02 | OLN | -0.392% | 18.0% | 1058 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.34505 | -20.1% | -6.9243% | 31.8% |  |
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | 26.1% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35796 | -15.5% | -5.5572% | 25.5% |  |
| 2020-03-12 | BLI@2004-01-02 | BIG | 0.22741 | -21.7% | -4.9402% | 22.7% |  |
| 2015-12-09 | TERP@2014-07-18 | TERP | 0.19860 | 24.0% | 4.7700% | -21.9% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | -20.1% |  |
| 2020-06-16 | BNFT@2013-09-18 | BNFT | 0.28425 | 15.2% | 4.3172% | -19.8% |  |
| 2015-12-18 | LXU@2004-01-02 | LXU | 0.25561 | 15.5% | 3.9515% | -18.1% |  |
| 2020-03-16 | OXY@2004-01-02 | OXY | 0.24503 | -15.7% | -3.8490% | 17.7% |  |
| 2015-12-16 | LXU@2004-01-02 | LXU | 0.25591 | 14.6% | 3.7292% | -17.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.16 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **52,992**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
