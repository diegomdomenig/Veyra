# r2_al23_rec_event_surge__flag1_rec

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; x = -1 where SURGE >= 1, else 0; eligible set: companies with a mapped recall in the trailing 1,008 sessions only.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 16% / 52% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.25 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.99 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.81 |
| Sharpe, net, traded one session later | 0.74 |
| Sharpe, net of the cost model ($100M) | 0.43 |
| annual return, net of 5 bps | 3.12% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.38% / 2.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 5% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.98 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.98 |
| residual Sharpe after momentum and reversal | 0.98 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.93 |
| rank IC x 100 | 0.52 | 0.56 |
| IC t-stat | 2.15 | 2.36 |
| P&L t-stat, gross, unsmoothed | 3.25 | 3.24 |
| Sharpe, gross, best-net half-life | 0.99 | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.81 | 0.84 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.98** | 0.03 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.99 | 0.98 | 0.03 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | 0.01 | 0.02 | -0.01 | -0.09 | 0.04 | -0.00 | 0.01 | -0.02 | -0.02 | -0.03 | 0.02 | -0.04 | -0.03 | 0.02 | 0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.81 | 0.99 | 3.12% | 0.49% | 3.9% |
| 2 | 0.77 | 0.94 | 2.99% | 0.44% | 3.5% |
| 5 | 0.72 | 0.88 | 2.81% | 0.41% | 3.2% |
| 10 | 0.66 | 0.81 | 2.56% | 0.38% | 3.0% |
| 20 | 0.55 | 0.70 | 2.10% | 0.36% | 2.8% |
| 40 | 0.36 | 0.51 | 1.32% | 0.33% | 2.6% |
| 60 | 0.22 | 0.37 | 0.80% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.50 | 0.52 | 0.52 | 0.55 | 0.52 | 0.50 | 0.50 | 0.49 | 0.51 | 0.48 | 0.48 | 0.41 | 0.35 | 0.35 | 0.32 | 0.34 | 0.32 | 0.34 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.17 | 0.83 | 0.58 | 0.83 | 0.58 | 0.83 | 0.58 |
| 2014 | 1.61 | 1.27 | 1.02 | 1.27 | 1.02 | 1.27 | 1.02 |
| 2015 | 0.94 | 1.06 | 0.87 | 1.06 | 0.87 | 1.06 | 0.87 |
| 2016 | 0.55 | 1.21 | 0.99 | 1.21 | 0.99 | 1.21 | 0.99 |
| 2017 | -0.93 | -0.72 | -0.94 | -0.72 | -0.94 | -0.72 | -0.94 |
| 2018 | 0.79 | 1.57 | 1.34 | 1.57 | 1.34 | 1.57 | 1.34 |
| 2019 | 0.11 | 0.71 | 0.55 | 0.71 | 0.55 | 0.71 | 0.55 |
| 2020 | 0.72 | 1.81 | 1.63 | 1.81 | 1.63 | 1.81 | 1.63 |
| 2021 | 1.05 | 1.53 | 1.37 | 1.53 | 1.37 | 1.53 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 90% of the gross P&L (16% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.49% against 3.83%).
- Against the market: long side 1.38% a year (Sharpe 0.29), short side 2.46% (Sharpe 0.44; positive = its names lagged the market); long share 36%. Raw: long 8.28%, short -4.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 1.44% | 0.69 | 0.16 |
| mid | 32% | 1.21% | 0.51 | 0.21 |
| high | 31% | 1.19% | 0.46 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDYN@2006-06-28 | CSII | 0.499% | 13.0% | 1616 |
| LCI@2004-01-02 | LCI | 0.283% | 7.4% | 484 |
| COO@2004-01-02 | COO | 0.246% | 6.4% | 2266 |
| ABT@2004-01-02 | ABT | -0.221% | -5.8% | 2266 |
| HAE@2004-01-02 | HAE | 0.215% | 5.6% | 2120 |
| QDEL@2004-01-02 | QDEL | 0.203% | 5.3% | 2203 |
| HTWR@2009-02-25 |  | 0.198% | 5.2% | 820 |
| NABI@2004-01-02 | VXRT | 0.189% | 4.9% | 316 |
| AKN@2004-11-24 | AKRX | 0.186% | 4.8% | 1047 |
| NUVA@2004-05-13 | NUVA | 0.184% | 4.8% | 1388 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.03101 | -60.0% | 1.8607% | 4.9% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.03257 | -54.0% | 1.7589% | 4.6% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.02921 | -44.4% | 1.2977% | 3.4% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.02708 | 46.8% | -1.2672% | -3.3% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.03162 | -35.2% | 1.1115% | 2.9% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.03128 | -33.3% | 1.0405% | 2.7% |  |
| 2021-07-13 | VIVO@2004-01-02 | VIVO | -0.04332 | -22.9% | 0.9916% | 2.6% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | 0.01642 | -57.8% | -0.9487% | -2.5% |  |
| 2019-05-07 | MYL@2004-01-02 | MYL | -0.03803 | -23.8% | 0.9057% | 2.4% |  |
| 2021-01-25 | NABI@2004-01-02 | VXRT | 0.02125 | 40.8% | 0.8663% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | 0.13 |

## Trials

Trials in this window, every evaluation counted: **77,254**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
