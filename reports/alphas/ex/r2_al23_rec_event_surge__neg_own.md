# r2_al23_rec_event_surge__neg_own

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months; surges only, x = min(-SURGE, 0); own rate only: names without 12 months of base score 0 (no median fallback).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.79 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.83 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 16% / 47% |
| rank IC (1 session ahead), mean | 0.0103 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 4.90 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0103 / 4.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.80 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.47 |
| annual return, net of 5 bps | 1.94% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.51% / 0.94% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 11% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.66 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.66 |
| residual Sharpe after momentum and reversal | 0.79 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.54 |
| rank IC x 100 | 1.03 | 0.45 |
| IC t-stat | 4.90 | 3.22 |
| P&L t-stat, gross, unsmoothed | 2.80 | 2.24 |
| Sharpe, gross, best-net half-life | 0.84 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.53 |
| best-net half-life | 10 | 0 |
| style R² | 0.04 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.85 | **0.79** | 0.08 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.82 | 0.76 | 0.08 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.08 | 0.07 | 0.03 | -0.03 | -0.02 | 0.12 | -0.04 | 0.10 | -0.02 | -0.07 | -0.11 | -0.09 | -0.10 | 0.04 | 0.04 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.62 | 0.82 | 1.82% | 0.37% | 2.9% |
| 2 | 0.66 | 0.85 | 1.93% | 0.33% | 2.7% |
| 5 | 0.66 | 0.84 | 1.93% | 0.31% | 2.5% |
| 10 | 0.67 | 0.84 | 1.94% | 0.30% | 2.4% |
| 20 | 0.64 | 0.81 | 1.87% | 0.28% | 2.2% |
| 40 | 0.53 | 0.69 | 1.52% | 0.27% | 2.1% |
| 60 | 0.43 | 0.59 | 1.22% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.03 | 1.01 | 1.02 | 1.01 | 0.98 | 0.98 | 1.02 | 0.98 | 0.96 | 0.96 | 0.95 | 0.95 | 0.92 | 0.91 | 0.90 | 0.91 | 0.90 | 0.88 | 0.89 | 0.87 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 1.32 | 0.68 | 0.40 | 0.59 | 0.30 | 0.76 | 0.49 |
| 2015 | 0.96 | 2.51 | 2.30 | 2.51 | 2.28 | 2.34 | 2.15 |
| 2016 | 0.97 | 0.32 | 0.09 | 0.00 | -0.22 | 0.57 | 0.36 |
| 2017 | 0.29 | -1.14 | -1.33 | -1.07 | -1.27 | -1.18 | -1.36 |
| 2018 | 1.09 | 0.82 | 0.59 | 0.86 | 0.61 | 0.67 | 0.45 |
| 2019 | 0.84 | 2.07 | 1.91 | 2.09 | 1.91 | 2.23 | 2.08 |
| 2020 | 1.09 | 1.99 | 1.78 | 2.06 | 1.83 | 1.65 | 1.46 |
| 2021 | 1.69 | 0.23 | 0.05 | 0.21 | -0.00 | 0.25 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.85

- Top 1% of name-days: 24% of the gross P&L (16% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.31% against 2.46%).
- Against the market: long side 1.39% a year (Sharpe 0.33), short side 1.08% (Sharpe 0.23; positive = its names lagged the market); long share 56%. Raw: long 6.80%, short -4.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.65% | 0.40 | 0.17 |
| mid | 50% | 1.24% | 0.67 | 0.21 |
| high | 23% | 0.57% | 0.32 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.465% | 18.9% | 1302 |
| RDYN@2006-06-28 | CSII | 0.286% | 11.6% | 1616 |
| AKN@2004-11-24 | AKRX | 0.193% | 7.8% | 1258 |
| MYL@2004-01-02 |  | 0.192% | 7.8% | 1741 |
| HTWR@2009-02-25 |  | 0.149% | 6.0% | 672 |
| ALGN@2004-01-02 | ALGN | 0.139% | 5.6% | 1953 |
| SPNC@2004-01-02 |  | -0.138% | -5.6% | 842 |
| ABT@2004-01-02 | ABT | -0.129% | -5.2% | 2014 |
| LCI@2004-01-02 | LCI | 0.127% | 5.2% | 1639 |
| ABBVw@2012-12-10 | ABBV | -0.125% | -5.1% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02178 | -60.0% | 1.3068% | 5.3% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01892 | -54.0% | 1.0218% | 4.2% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01786 | -51.5% | 0.9192% | 3.7% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01547 | -58.7% | 0.9084% | 3.7% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01549 | 46.8% | -0.7247% | -2.9% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01819 | 38.3% | -0.6976% | -2.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01509 | -44.4% | 0.6704% | 2.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01867 | -35.5% | 0.6629% | 2.7% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01412 | 44.0% | -0.6209% | -2.5% |  |
| 2017-05-18 | ELGX@2004-01-02 | ELGX | -0.01679 | -36.7% | 0.6164% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: 22% of the gross P&L (16% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.27% against 2.39%).
- Against the market: long side 1.37% a year (Sharpe 0.32), short side 1.03% (Sharpe 0.22; positive = its names lagged the market); long share 57%. Raw: long 6.78%, short -4.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.61% | 0.38 | 0.17 |
| mid | 51% | 1.22% | 0.65 | 0.20 |
| high | 23% | 0.56% | 0.31 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.445% | 18.6% | 1302 |
| RDYN@2006-06-28 | CSII | 0.286% | 11.9% | 1616 |
| AKN@2004-11-24 | AKRX | 0.223% | 9.3% | 1258 |
| MYL@2004-01-02 |  | 0.191% | 8.0% | 1741 |
| SPNC@2004-01-02 |  | -0.146% | -6.1% | 842 |
| ALGN@2004-01-02 | ALGN | 0.140% | 5.9% | 1953 |
| ABT@2004-01-02 | ABT | -0.140% | -5.8% | 2014 |
| HTWR@2009-02-25 |  | 0.130% | 5.4% | 672 |
| ENDP@2004-01-02 | ENDP | 0.125% | 5.2% | 1445 |
| LCI@2004-01-02 | LCI | 0.124% | 5.2% | 1639 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02173 | -60.0% | 1.3041% | 5.5% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01853 | -54.0% | 1.0009% | 4.2% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01775 | -51.5% | 0.9134% | 3.8% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01539 | -58.7% | 0.9035% | 3.8% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01480 | 52.6% | -0.7787% | -3.3% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01514 | 46.8% | -0.7084% | -3.0% |  |
| 2017-11-02 | THS@2005-06-28 | THS | -0.01922 | -35.2% | 0.6758% | 2.8% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.01903 | -35.5% | 0.6756% | 2.8% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01511 | -44.4% | 0.6712% | 2.8% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | -0.01749 | 38.3% | -0.6707% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.26 | 1.05 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **26,028**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
