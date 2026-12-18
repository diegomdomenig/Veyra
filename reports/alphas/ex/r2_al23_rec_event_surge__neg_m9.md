# r2_al23_rec_event_surge__neg_m9

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c over the trailing 9 months (189 sessions); surges only, x = min(-SURGE, 0).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 16% / 53% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.11 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 4.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.72 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 0.99% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.23% / 0.28% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.46 |
| residual Sharpe after momentum and reversal | 0.43 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.36 |
| rank IC x 100 | 0.74 | 0.16 |
| IC t-stat | 4.11 | 1.17 |
| P&L t-stat, gross, unsmoothed | 1.72 | 1.49 |
| Sharpe, gross, best-net half-life | 0.51 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.33 |
| best-net half-life | 10 | 0 |
| style R² | 0.04 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.43** | 0.08 | 0.05 | 0.02 |
| unsmoothed (h0) | 0.52 | 0.43 | 0.08 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.08 | 0.07 | -0.02 | -0.00 | -0.01 | 0.10 | -0.08 | 0.10 | -0.01 | -0.06 | -0.09 | -0.07 | -0.09 | 0.04 | 0.04 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 0.52 | 0.95% | 0.36% | 2.8% |
| 2 | 0.33 | 0.52 | 0.97% | 0.32% | 2.6% |
| 5 | 0.32 | 0.50 | 0.95% | 0.31% | 2.4% |
| 10 | 0.33 | 0.51 | 0.99% | 0.29% | 2.3% |
| 20 | 0.33 | 0.50 | 0.98% | 0.28% | 2.3% |
| 40 | 0.23 | 0.40 | 0.69% | 0.28% | 2.2% |
| 60 | 0.15 | 0.31 | 0.43% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.72 | 0.72 | 0.72 | 0.71 | 0.71 | 0.71 | 0.68 | 0.68 | 0.68 | 0.66 | 0.66 | 0.64 | 0.63 | 0.62 | 0.62 | 0.62 | 0.62 | 0.62 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.09 | -0.03 | -0.29 | -0.03 | -0.29 | -0.31 | -0.53 |
| 2014 | 1.20 | 1.13 | 0.84 | 1.13 | 0.84 | 1.44 | 1.18 |
| 2015 | 0.93 | 1.31 | 1.10 | 1.31 | 1.10 | 1.25 | 1.06 |
| 2016 | 0.90 | 1.15 | 0.93 | 1.15 | 0.93 | 1.60 | 1.41 |
| 2017 | -0.20 | -1.65 | -1.85 | -1.65 | -1.85 | -1.90 | -2.08 |
| 2018 | 0.76 | 0.82 | 0.58 | 0.82 | 0.58 | 0.81 | 0.61 |
| 2019 | 0.81 | 1.60 | 1.43 | 1.60 | 1.43 | 1.15 | 1.00 |
| 2020 | 0.77 | 0.71 | 0.52 | 0.71 | 0.52 | 0.63 | 0.46 |
| 2021 | 1.39 | -0.13 | -0.32 | -0.13 | -0.32 | 0.04 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 29% of the gross P&L (16% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.50% against 1.53%).
- Against the market: long side 1.04% a year (Sharpe 0.24), short side 0.50% (Sharpe 0.10; positive = its names lagged the market); long share 67%. Raw: long 7.56%, short -6.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.40% | 0.24 | 0.19 |
| mid | 44% | 0.67% | 0.37 | 0.22 |
| high | 30% | 0.46% | 0.25 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.412% | 27.0% | 1302 |
| RDYN@2006-06-28 | CSII | 0.302% | 19.8% | 1616 |
| AKN@2004-11-24 | AKRX | 0.255% | 16.7% | 1450 |
| ENDP@2004-01-02 | ENDP | 0.209% | 13.7% | 1637 |
| WPI@2004-01-02 |  | -0.184% | -12.1% | 1805 |
| MMSI@2004-01-02 | MMSI | -0.167% | -10.9% | 2206 |
| HSP@2004-05-03 |  | -0.160% | -10.5% | 632 |
| NABI@2004-01-02 | VXRT | -0.156% | -10.2% | 316 |
| ILMN@2004-01-02 | ILMN | 0.148% | 9.7% | 2206 |
| HTWR@2009-02-25 |  | 0.145% | 9.5% | 820 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.01849 | -60.0% | 1.1093% | 7.3% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01530 | -58.7% | 0.8981% | 5.9% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01535 | -54.0% | 0.8289% | 5.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.01426 | -57.8% | 0.8239% | 5.4% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.01959 | 40.8% | -0.7993% | -5.2% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01550 | -51.5% | 0.7976% | 5.2% |  |
| 2021-02-02 | NABI@2004-01-02 | VXRT | -0.01430 | 49.8% | -0.7127% | -4.7% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01462 | 46.8% | -0.6839% | -4.5% |  |
| 2021-04-27 | NABI@2004-01-02 | VXRT | -0.01714 | 37.5% | -0.6421% | -4.2% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01441 | -44.4% | 0.6403% | 4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.04 | 0.79 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **25,860**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
