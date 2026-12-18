# r2_al23_rec_event_surge__neg

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; surges only, x = min(-SURGE, 0).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.79 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.83 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 16% / 40% |
| rank IC (1 session ahead), mean | 0.0095 |
| IC information ratio, annualised | 1.48 |
| IC t-stat (Newey-West, 10 lags) | 4.74 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0095 / 4.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.79 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.65 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | 0.44 |
| annual return, net of 5 bps | 1.94% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / 0.89% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.67 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.67 |
| residual Sharpe after momentum and reversal | 0.79 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.55 |
| rank IC x 100 | 0.95 | 0.33 |
| IC t-stat | 4.74 | 2.41 |
| P&L t-stat, gross, unsmoothed | 2.79 | 2.26 |
| Sharpe, gross, best-net half-life | 0.83 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 | 0.53 |
| best-net half-life | 10 | 0 |
| style R² | 0.05 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.85 | **0.79** | 0.08 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.83 | 0.77 | 0.08 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.07 | 0.07 | 0.03 | -0.02 | -0.03 | 0.13 | -0.04 | 0.11 | -0.02 | -0.07 | -0.11 | -0.08 | -0.12 | 0.04 | 0.05 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.62 | 0.83 | 1.84% | 0.41% | 3.3% |
| 2 | 0.65 | 0.85 | 1.92% | 0.37% | 2.9% |
| 5 | 0.64 | 0.83 | 1.92% | 0.35% | 2.8% |
| 10 | 0.65 | 0.83 | 1.94% | 0.33% | 2.6% |
| 20 | 0.62 | 0.80 | 1.85% | 0.31% | 2.5% |
| 40 | 0.50 | 0.68 | 1.49% | 0.29% | 2.3% |
| 60 | 0.40 | 0.57 | 1.17% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.95 | 0.95 | 0.96 | 0.95 | 0.93 | 0.92 | 0.95 | 0.93 | 0.91 | 0.92 | 0.89 | 0.88 | 0.84 | 0.84 | 0.82 | 0.83 | 0.82 | 0.81 | 0.82 | 0.80 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.38 | 0.21 | -0.06 | 0.31 | 0.03 | -0.06 | -0.31 |
| 2014 | 1.31 | 0.74 | 0.46 | 0.62 | 0.33 | 1.10 | 0.84 |
| 2015 | 0.96 | 2.48 | 2.27 | 2.48 | 2.25 | 2.32 | 2.13 |
| 2016 | 0.99 | 0.41 | 0.18 | 0.08 | -0.14 | 0.62 | 0.41 |
| 2017 | 0.22 | -1.20 | -1.39 | -1.13 | -1.33 | -1.23 | -1.41 |
| 2018 | 1.09 | 0.81 | 0.57 | 0.87 | 0.62 | 0.65 | 0.42 |
| 2019 | 0.84 | 2.07 | 1.91 | 2.09 | 1.91 | 2.23 | 2.08 |
| 2020 | 1.09 | 1.97 | 1.76 | 2.05 | 1.83 | 1.63 | 1.44 |
| 2021 | 1.71 | 0.23 | 0.04 | 0.20 | -0.01 | 0.25 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.85

- Top 1% of name-days: 20% of the gross P&L (16% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.39% against 2.52%).
- Against the market: long side 1.44% a year (Sharpe 0.33), short side 1.08% (Sharpe 0.22; positive = its names lagged the market); long share 57%. Raw: long 8.33%, short -5.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.70% | 0.42 | 0.19 |
| mid | 54% | 1.37% | 0.73 | 0.22 |
| high | 18% | 0.46% | 0.24 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.464% | 18.4% | 1302 |
| RDYN@2006-06-28 | CSII | 0.284% | 11.3% | 1616 |
| WPI@2004-01-02 |  | -0.207% | -8.2% | 1865 |
| AKN@2004-11-24 | AKRX | 0.197% | 7.8% | 1510 |
| ABT@2004-01-02 | ABT | -0.170% | -6.8% | 2266 |
| HTWR@2009-02-25 |  | 0.150% | 6.0% | 820 |
| MYL@2004-01-02 |  | 0.148% | 5.9% | 1993 |
| ENDP@2004-01-02 | ENDP | 0.147% | 5.8% | 1697 |
| GB@2004-01-02 | ITGR | -0.141% | -5.6% | 2186 |
| ALGN@2004-01-02 | ALGN | 0.139% | 5.5% | 1953 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02178 | -60.0% | 1.3068% | 5.2% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01892 | -54.0% | 1.0218% | 4.1% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01781 | -51.5% | 0.9166% | 3.6% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01547 | -58.7% | 0.9084% | 3.6% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01550 | 46.8% | -0.7255% | -2.9% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01819 | 38.3% | -0.6976% | -2.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01509 | -44.4% | 0.6704% | 2.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01816 | -35.5% | 0.6446% | 2.6% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01389 | 44.0% | -0.6107% | -2.4% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.01833 | -33.3% | 0.6095% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: 24% of the gross P&L (16% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.37% against 2.48%).
- Against the market: long side 1.42% a year (Sharpe 0.33), short side 1.07% (Sharpe 0.22; positive = its names lagged the market); long share 57%. Raw: long 8.31%, short -5.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.67% | 0.40 | 0.19 |
| mid | 54% | 1.33% | 0.71 | 0.22 |
| high | 19% | 0.48% | 0.25 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.443% | 17.9% | 1302 |
| RDYN@2006-06-28 | CSII | 0.284% | 11.4% | 1616 |
| AKN@2004-11-24 | AKRX | 0.227% | 9.1% | 1510 |
| WPI@2004-01-02 |  | -0.200% | -8.0% | 1865 |
| ABT@2004-01-02 | ABT | -0.179% | -7.2% | 2266 |
| ENDP@2004-01-02 | ENDP | 0.154% | 6.2% | 1697 |
| MYL@2004-01-02 |  | 0.151% | 6.1% | 1993 |
| ABMD@2004-01-02 | ABMD | 0.146% | 5.9% | 2266 |
| SPNC@2004-01-02 |  | -0.144% | -5.8% | 842 |
| ALGN@2004-01-02 | ALGN | 0.140% | 5.6% | 1953 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02173 | -60.0% | 1.3041% | 5.3% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01853 | -54.0% | 1.0009% | 4.0% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01770 | -51.5% | 0.9107% | 3.7% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01539 | -58.7% | 0.9035% | 3.6% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01480 | 52.6% | -0.7787% | -3.1% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01514 | 46.8% | -0.7087% | -2.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01511 | -44.4% | 0.6712% | 2.7% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01749 | 38.3% | -0.6707% | -2.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01849 | -35.5% | 0.6564% | 2.6% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.01801 | -35.2% | 0.6331% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.18 | 1.10 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **25,188**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
