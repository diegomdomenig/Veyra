# r2_ow67_13d_first_fast__sd_h1

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; same-day filings, H = 1.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.11 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.15 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 98% / 55% / 136% |
| rank IC (1 session ahead), mean | 0.0130 |
| IC information ratio, annualised | 1.95 |
| IC t-stat (Newey-West, 10 lags) | 2.03 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.48 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.82 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -3.44 |
| annual return, net of 5 bps | -4.01% |
| daily turnover | 17.1% |
| cost-model cost a year | 28.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.12% / -0.61% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 10% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | -0.29 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | -0.15 | -0.32 |
| residual Sharpe after momentum and reversal | -0.11 | -0.31 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | -0.28 |
| rank IC x 100 | 1.30 | -0.36 |
| IC t-stat | 2.03 | -0.86 |
| P&L t-stat, gross, unsmoothed | -0.48 | -1.04 |
| Sharpe, gross, best-net half-life | -0.25 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.48 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.15 | **-0.11** | -0.05 | -0.03 | 0.00 |
| unsmoothed (h0) | -0.15 | -0.11 | -0.05 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | 0.01 | -0.00 | 0.03 | 0.02 | -0.01 | 0.05 | 0.01 | -0.01 | -0.00 | 0.01 | -0.05 | -0.00 | 0.02 | 0.01 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.82 | -0.15 | -3.17% | 2.55% | 20.2% |
| 2 | -0.57 | -0.25 | -4.01% | 2.15% | 17.1% |
| 5 | -0.71 | -0.48 | -5.48% | 1.59% | 12.6% |
| 10 | -0.75 | -0.57 | -5.27% | 1.04% | 8.3% |
| 20 | -0.65 | -0.49 | -3.17% | 0.54% | 4.3% |
| 40 | -0.63 | -0.47 | -2.76% | 0.46% | 3.7% |
| 60 | -0.60 | -0.44 | -2.60% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.30 | -0.25 | -0.15 | 0.93 | -0.35 | 0.51 | 0.60 | -0.13 | 0.44 | 0.13 | 0.29 | -0.64 | 0.38 | 0.29 | 0.78 | 0.05 | 0.90 | 0.05 | -1.21 | 1.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 2.05 | -1.85 | -2.52 | -1.85 | -2.52 | -1.79 | -2.06 |
| 2013 | 0.02 | 0.11 | -0.90 | 0.11 | -0.90 | 0.81 | 0.29 |
| 2014 | -0.72 | 1.55 | 0.81 | 1.55 | 0.81 | -0.79 | -1.20 |
| 2015 | 2.65 | -0.49 | -1.26 | -0.49 | -1.26 | 0.90 | 0.58 |
| 2016 | 3.02 | 0.56 | -0.04 | 0.56 | -0.04 | 0.95 | 0.63 |
| 2017 | -1.58 | 0.31 | -0.44 | 0.31 | -0.44 | -1.50 | -1.87 |
| 2018 | 2.10 | -0.81 | -1.53 | -0.81 | -1.53 | 1.08 | 0.73 |
| 2019 | 1.48 | -0.84 | -1.57 | -0.84 | -1.57 | -1.80 | -2.16 |
| 2020 | 6.92 | -0.23 | -0.52 | -0.23 | -0.52 | -0.47 | -0.64 |
| 2021 | 0.60 | 0.72 | -0.00 | 0.72 | -0.00 | 0.47 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.15

- Top 1% of name-days: 98% of the gross P&L (55% of the absolute contributions); top 10 names: 136%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.58% against -0.60%).
- Against the market: long side -0.50% a year (Sharpe -0.12), short side -0.10% (Sharpe -0.07; positive = its names lagged the market); long share 83%. Raw: long -0.04%, short -0.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -145% | 0.87% | 0.32 | 0.03 |
| mid | 129% | -0.77% | -0.28 | 0.04 |
| high | 116% | -0.70% | -0.39 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BNFT@2013-09-18 | BNFT | -0.573% | 96.0% | 139 |
| OXY@2004-01-02 | OXY | 0.518% | -86.8% | 259 |
| GTT@2013-06-17 | GTT | 0.438% | -73.4% | 89 |
| CRZO@2004-01-02 |  | -0.306% | 51.3% | 224 |
| CSTR@2004-01-02 |  | -0.274% | 46.0% | 127 |
| CATM@2007-12-11 |  | 0.231% | -38.8% | 250 |
| OLN@2004-01-02 | OLN | -0.229% | 38.3% | 259 |
| RDC@2004-01-02 |  | -0.219% | 36.7% | 207 |
| SNCR@2006-06-15 | SNCR | -0.201% | 33.7% | 185 |
| ATW@2004-01-02 | ATW | -0.198% | 33.1% | 162 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | 95.5% |  |
| 2020-03-13 | OXY@2004-01-02 | OXY | 0.25980 | 19.9% | 5.1785% | -86.9% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | -73.4% |  |
| 2016-02-09 | CSTR@2004-01-02 | OUTR | 0.27604 | -10.0% | -2.7595% | 46.3% |  |
| 2018-02-01 | CATM@2007-12-11 | CATM | 0.29450 | 7.8% | 2.2876% | -38.4% |  |
| 2020-02-25 | OLN@2004-01-02 | OLN | 0.36089 | -6.3% | -2.2805% | 38.3% |  |
| 2018-11-08 | RDC@2004-01-02 | RDC | 0.42154 | -5.3% | -2.2531% | 37.8% |  |
| 2017-05-08 | SNCR@2006-06-15 | SNCR | 0.21613 | -9.2% | -1.9943% | 33.5% |  |
| 2019-05-07 | CRZO@2004-01-02 | CRZO | 0.32043 | -6.2% | -1.9723% | 33.1% |  |
| 2021-03-09 | PLUG@2004-01-02 | PLUG | 0.16999 | 11.0% | 1.8779% | -31.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.95 | 0.77 | 1.17 |

## Trials

Trials in this window, every evaluation counted: **53,552**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
