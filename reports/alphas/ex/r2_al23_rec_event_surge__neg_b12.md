# r2_al23_rec_event_surge__neg_b12

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; surges only, x = min(-SURGE, 0); own rate from the 12 months (252 sessions) before the window instead of 24.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.68 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 16% / 28% |
| rank IC (1 session ahead), mean | 0.0098 |
| IC information ratio, annualised | 1.48 |
| IC t-stat (Newey-West, 10 lags) | 4.74 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0098 / 4.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 1.69% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / 0.92% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.57 |
| residual Sharpe after momentum and reversal | 0.68 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.46 |
| rank IC x 100 | 0.98 | 0.26 |
| IC t-stat | 4.74 | 1.90 |
| P&L t-stat, gross, unsmoothed | 2.46 | 1.86 |
| Sharpe, gross, best-net half-life | 0.75 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.43 |
| best-net half-life | 2 | 0 |
| style R² | 0.05 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.68** | 0.08 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.76 | 0.68 | 0.08 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | 0.07 | 0.03 | -0.04 | -0.01 | 0.11 | -0.07 | 0.10 | -0.01 | -0.07 | -0.10 | -0.06 | -0.12 | 0.04 | 0.05 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.55 | 0.76 | 1.69% | 0.43% | 3.4% |
| 2 | 0.55 | 0.75 | 1.69% | 0.39% | 3.1% |
| 5 | 0.54 | 0.74 | 1.66% | 0.36% | 2.9% |
| 10 | 0.52 | 0.70 | 1.58% | 0.34% | 2.7% |
| 20 | 0.47 | 0.65 | 1.42% | 0.32% | 2.6% |
| 40 | 0.36 | 0.53 | 1.08% | 0.30% | 2.4% |
| 60 | 0.28 | 0.45 | 0.83% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.98 | 0.96 | 0.96 | 0.95 | 0.95 | 0.94 | 0.95 | 0.93 | 0.92 | 0.94 | 0.91 | 0.90 | 0.86 | 0.84 | 0.82 | 0.82 | 0.81 | 0.81 | 0.81 | 0.78 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.65 | 0.93 | 0.61 | 0.93 | 0.61 | 0.78 | 0.48 |
| 2014 | 1.34 | 0.92 | 0.63 | 0.92 | 0.63 | 1.01 | 0.74 |
| 2015 | 1.04 | 2.08 | 1.85 | 2.08 | 1.85 | 2.13 | 1.90 |
| 2016 | 0.98 | -0.16 | -0.39 | -0.16 | -0.39 | 0.25 | 0.02 |
| 2017 | 0.14 | -0.98 | -1.17 | -0.98 | -1.17 | -1.09 | -1.28 |
| 2018 | 1.36 | 1.41 | 1.17 | 1.41 | 1.17 | 1.31 | 1.08 |
| 2019 | 0.62 | 1.82 | 1.64 | 1.82 | 1.64 | 1.72 | 1.56 |
| 2020 | 1.04 | 1.08 | 0.87 | 1.08 | 0.87 | 0.97 | 0.77 |
| 2021 | 1.66 | 0.26 | 0.04 | 0.26 | 0.04 | 0.19 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 17% of the gross P&L (16% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.24% against 2.34%).
- Against the market: long side 1.40% a year (Sharpe 0.32), short side 0.95% (Sharpe 0.19; positive = its names lagged the market); long share 59%. Raw: long 8.29%, short -5.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.86% | 0.50 | 0.19 |
| mid | 58% | 1.37% | 0.73 | 0.22 |
| high | 5% | 0.12% | 0.06 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.484% | 20.6% | 1302 |
| AKN@2004-11-24 | AKRX | 0.222% | 9.5% | 1510 |
| RDYN@2006-06-28 | CSII | 0.213% | 9.1% | 1616 |
| ABT@2004-01-02 | ABT | -0.199% | -8.5% | 2266 |
| DHR@2004-01-02 | DHR | -0.193% | -8.2% | 2266 |
| EW@2004-01-02 | EW | -0.183% | -7.8% | 2266 |
| ENDP@2004-01-02 | ENDP | 0.160% | 6.8% | 1697 |
| ABMD@2004-01-02 | ABMD | 0.154% | 6.6% | 2266 |
| ALGN@2004-01-02 | ALGN | 0.151% | 6.4% | 1953 |
| SPNC@2004-01-02 |  | -0.146% | -6.2% | 842 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02448 | -60.0% | 1.4689% | 6.3% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.02100 | -54.0% | 1.1340% | 4.8% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01595 | -58.7% | 0.9365% | 4.0% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01729 | -51.5% | 0.8897% | 3.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01794 | 46.8% | -0.8394% | -3.6% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01511 | 52.6% | -0.7950% | -3.4% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02054 | -33.3% | 0.6831% | 2.9% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01779 | 38.3% | -0.6821% | -2.9% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01918 | -35.5% | 0.6810% | 2.9% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.01831 | -35.2% | 0.6437% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.11 | 1.13 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **25,986**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
