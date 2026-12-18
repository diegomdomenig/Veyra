# r2_al23_rec_event_surge__rec

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; eligible set: companies with a mapped recall in the trailing 1,008 sessions only.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.70** |
| Sharpe, gross, unsmoothed | 0.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.74 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 132% / 12% / 102% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.53% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 0.77% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.70 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.70 | 0.70 |
| residual Sharpe after momentum and reversal | 0.74 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.67 |
| rank IC x 100 | 0.15 | 0.19 |
| IC t-stat | 0.80 | 0.96 |
| P&L t-stat, gross, unsmoothed | 2.30 | 2.32 |
| Sharpe, gross, best-net half-life | 0.70 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.53 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.70 | **0.74** | -0.08 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.70 | 0.74 | -0.08 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.05 | 0.02 | 0.00 | -0.06 | -0.11 | -0.00 | -0.04 | -0.04 | 0.04 | 0.02 | 0.02 | 0.00 | -0.09 | 0.02 | 0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.48 | 0.70 | 1.53% | 0.46% | 3.7% |
| 2 | 0.46 | 0.67 | 1.47% | 0.42% | 3.3% |
| 5 | 0.44 | 0.63 | 1.39% | 0.39% | 3.1% |
| 10 | 0.45 | 0.64 | 1.42% | 0.36% | 2.9% |
| 20 | 0.43 | 0.60 | 1.34% | 0.33% | 2.6% |
| 40 | 0.29 | 0.46 | 0.89% | 0.31% | 2.5% |
| 60 | 0.17 | 0.34 | 0.54% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.11 | 0.11 | 0.09 | 0.06 | 0.03 | 0.08 | 0.08 | 0.10 | 0.11 | 0.11 | 0.11 | 0.09 | 0.08 | 0.09 | 0.13 | 0.14 | 0.16 | 0.18 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.25 | 0.12 | -0.17 | 0.12 | -0.17 | 0.12 | -0.17 |
| 2014 | 0.94 | 0.76 | 0.50 | 0.76 | 0.50 | 0.76 | 0.50 |
| 2015 | 0.54 | 2.02 | 1.77 | 2.02 | 1.77 | 2.02 | 1.77 |
| 2016 | -0.10 | -0.02 | -0.21 | -0.02 | -0.21 | -0.02 | -0.21 |
| 2017 | -0.23 | -0.31 | -0.55 | -0.31 | -0.55 | -0.31 | -0.55 |
| 2018 | 0.17 | 0.12 | -0.13 | 0.12 | -0.13 | 0.12 | -0.13 |
| 2019 | 0.15 | 1.52 | 1.29 | 1.52 | 1.29 | 1.52 | 1.29 |
| 2020 | 0.27 | 1.55 | 1.35 | 1.55 | 1.35 | 1.55 | 1.35 |
| 2021 | -0.12 | 0.70 | 0.50 | 0.70 | 0.50 | 0.70 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.70

- Top 1% of name-days: 132% of the gross P&L (12% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.05% against 2.22%).
- Against the market: long side 1.45% a year (Sharpe 0.30), short side 0.77% (Sharpe 0.15; positive = its names lagged the market); long share 65%. Raw: long 8.35%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 1.07% | 0.66 | 0.15 |
| mid | 32% | 0.72% | 0.39 | 0.19 |
| high | 20% | 0.44% | 0.20 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.430% | 19.3% | 1616 |
| LCI@2004-01-02 | LCI | 0.269% | 12.1% | 484 |
| MYL@2004-01-02 |  | 0.245% | 11.0% | 1993 |
| VRX@2004-01-02 | BHC | 0.242% | 10.9% | 2266 |
| COO@2004-01-02 | COO | 0.209% | 9.4% | 2266 |
| IART@2004-01-02 | IART | 0.188% | 8.5% | 2266 |
| CYBX@2004-01-02 | LIVN | 0.178% | 8.0% | 1762 |
| MNK@2013-07-01 | MNK | 0.171% | 7.7% | 1050 |
| MMSI@2004-01-02 | MMSI | 0.170% | 7.7% | 2266 |
| AKN@2004-11-24 | AKRX | 0.169% | 7.6% | 1047 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02472 | -44.4% | 1.0985% | 4.9% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01634 | -60.0% | 0.9806% | 4.4% |  |
| 2018-02-27 | AKN@2004-11-24 | AKRX | 0.02322 | -38.4% | -0.8920% | -4.0% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01695 | -51.5% | 0.8722% | 3.9% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01581 | 52.6% | -0.8316% | -3.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01524 | -54.0% | 0.8228% | 3.7% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01270 | -58.7% | 0.7453% | 3.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.01262 | -57.8% | -0.7290% | -3.3% |  |
| 2016-01-12 | HTWR@2009-02-25 | HTWR | 0.01976 | -35.1% | -0.6939% | -3.1% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02064 | -33.3% | 0.6864% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | -0.13 |

## Trials

Trials in this window, every evaluation counted: **25,216**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
