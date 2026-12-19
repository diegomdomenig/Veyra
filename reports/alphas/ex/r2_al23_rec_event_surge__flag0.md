# r2_al23_rec_event_surge__flag0

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; x = -1 where SURGE >= 0 (c above the own rate), else 0.

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.69 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.75 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 16% / 28% |
| rank IC (1 session ahead), mean | 0.0091 |
| IC information ratio, annualised | 1.44 |
| IC t-stat (Newey-West, 10 lags) | 4.68 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0091 / 4.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.47 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 1.68% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 0.60% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.59 |
| best-gross half-life | 10 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.59 |
| residual Sharpe after momentum and reversal | 0.69 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.48 |
| rank IC x 100 | 0.91 | 0.25 |
| IC t-stat | 4.68 | 1.83 |
| P&L t-stat, gross, unsmoothed | 2.47 | 1.98 |
| Sharpe, gross, best-net half-life | 0.75 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.57 | 0.46 |
| best-net half-life | 20 | 0 |
| style R² | 0.04 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.76 | **0.69** | 0.08 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.74 | 0.69 | 0.07 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | 0.07 | 0.02 | -0.02 | -0.02 | 0.11 | -0.06 | 0.11 | -0.00 | -0.08 | -0.11 | -0.08 | -0.10 | 0.05 | 0.04 | 0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.52 | 0.74 | 1.54% | 0.41% | 3.2% |
| 2 | 0.55 | 0.75 | 1.60% | 0.37% | 2.9% |
| 5 | 0.55 | 0.74 | 1.60% | 0.34% | 2.7% |
| 10 | 0.57 | 0.76 | 1.67% | 0.33% | 2.6% |
| 20 | 0.57 | 0.75 | 1.68% | 0.31% | 2.4% |
| 40 | 0.48 | 0.65 | 1.40% | 0.29% | 2.3% |
| 60 | 0.40 | 0.58 | 1.17% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.91 | 0.90 | 0.91 | 0.91 | 0.88 | 0.89 | 0.90 | 0.89 | 0.87 | 0.88 | 0.85 | 0.83 | 0.82 | 0.80 | 0.79 | 0.80 | 0.78 | 0.77 | 0.79 | 0.76 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.46 | -0.00 | -0.25 | 0.20 | -0.08 | -0.05 | -0.29 |
| 2014 | 1.26 | 0.99 | 0.73 | 0.45 | 0.15 | 1.25 | 0.98 |
| 2015 | 0.86 | 2.36 | 2.16 | 2.54 | 2.30 | 2.13 | 1.94 |
| 2016 | 1.09 | 0.67 | 0.47 | 0.23 | 0.01 | 0.80 | 0.60 |
| 2017 | 0.12 | -1.06 | -1.24 | -1.07 | -1.27 | -1.06 | -1.24 |
| 2018 | 1.10 | 0.97 | 0.75 | 1.16 | 0.90 | 0.95 | 0.74 |
| 2019 | 0.61 | 1.31 | 1.15 | 1.20 | 1.03 | 1.30 | 1.15 |
| 2020 | 1.05 | 1.40 | 1.20 | 1.77 | 1.53 | 1.30 | 1.11 |
| 2021 | 1.65 | 0.44 | 0.26 | 0.45 | 0.23 | 0.41 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.76

- Top 1% of name-days: 31% of the gross P&L (16% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 2.11% against 2.23%).
- Against the market: long side 1.65% a year (Sharpe 0.38), short side 0.58% (Sharpe 0.12; positive = its names lagged the market); long share 74%. Raw: long 8.55%, short -6.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.49% | 0.29 | 0.20 |
| mid | 55% | 1.22% | 0.68 | 0.23 |
| high | 23% | 0.51% | 0.28 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.433% | 19.4% | 1302 |
| RDYN@2006-06-28 | CSII | 0.267% | 12.0% | 1616 |
| WPI@2004-01-02 |  | -0.232% | -10.4% | 1865 |
| CNMD@2004-01-02 | CNMD | -0.173% | -7.8% | 2266 |
| HTWR@2009-02-25 |  | 0.171% | 7.7% | 820 |
| AKN@2004-11-24 | AKRX | 0.161% | 7.2% | 1510 |
| GB@2004-01-02 | ITGR | -0.152% | -6.8% | 2202 |
| ABT@2004-01-02 | ABT | -0.151% | -6.8% | 2266 |
| ALGN@2004-01-02 | ALGN | 0.151% | 6.8% | 1953 |
| ENDP@2004-01-02 | ENDP | 0.150% | 6.7% | 1697 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02125 | -60.0% | 1.2749% | 5.7% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01858 | -51.5% | 0.9561% | 4.3% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01728 | -54.0% | 0.9333% | 4.2% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.02073 | 40.8% | -0.8457% | -3.8% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01265 | -58.7% | 0.7425% | 3.3% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01537 | 46.8% | -0.7191% | -3.2% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01835 | 38.3% | -0.7036% | -3.2% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.01249 | 55.3% | -0.6905% | -3.1% |  |
| 2019-08-28 | LCI@2004-01-02 | LCI | -0.01988 | 34.3% | -0.6824% | -3.1% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01482 | 44.0% | -0.6516% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 30% of the gross P&L (16% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.07% against 2.17%).
- Against the market: long side 1.44% a year (Sharpe 0.33), short side 0.74% (Sharpe 0.15; positive = its names lagged the market); long share 66%. Raw: long 8.33%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.60% | 0.35 | 0.19 |
| mid | 59% | 1.28% | 0.71 | 0.22 |
| high | 14% | 0.30% | 0.16 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.423% | 19.5% | 1302 |
| RDYN@2006-06-28 | CSII | 0.253% | 11.6% | 1616 |
| AKN@2004-11-24 | AKRX | 0.215% | 9.9% | 1510 |
| CNMD@2004-01-02 | CNMD | -0.174% | -8.0% | 2266 |
| WPI@2004-01-02 |  | -0.168% | -7.7% | 1865 |
| ABMD@2004-01-02 | ABMD | 0.162% | 7.5% | 2266 |
| ABT@2004-01-02 | ABT | -0.162% | -7.5% | 2266 |
| STJ@2004-01-02 |  | -0.152% | -7.0% | 1028 |
| ALGN@2004-01-02 | ALGN | 0.149% | 6.8% | 1953 |
| SPNC@2004-01-02 |  | -0.142% | -6.5% | 842 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02011 | -60.0% | 1.2063% | 5.6% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01630 | -58.7% | 0.9570% | 4.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01803 | -51.5% | 0.9277% | 4.3% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01707 | -54.0% | 0.9216% | 4.2% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.01986 | 40.8% | -0.8103% | -3.7% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01424 | 52.6% | -0.7491% | -3.5% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01469 | 46.8% | -0.6876% | -3.2% |  |
| 2019-08-28 | LCI@2004-01-02 | LCI | -0.01938 | 34.3% | -0.6654% | -3.1% |  |
| 2014-12-17 | VOLC@2006-06-15 | VOLC | -0.01194 | 55.3% | -0.6601% | -3.0% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01664 | 38.3% | -0.6379% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.19 | 1.02 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **76,554**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
