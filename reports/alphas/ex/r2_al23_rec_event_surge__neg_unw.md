# r2_al23_rec_event_surge__neg_unw

AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate where under 12 months of base); ranked within E_fda (approval, trial, device decision or recall in the trailing 1,008 sessions), recomputed monthly; unweighted events in the trailing 6 months; surges only, x = min(-SURGE, 0).

Family AL, catalogue idea AL23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.88 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.94 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 16% / 31% |
| rank IC (1 session ahead), mean | 0.0097 |
| IC information ratio, annualised | 1.56 |
| IC t-stat (Newey-West, 10 lags) | 5.08 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0097 / 5.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.09 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.74 |
| Sharpe, net, traded one session later | 0.72 |
| Sharpe, net of the cost model ($100M) | 0.49 |
| annual return, net of 5 bps | 2.23% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / 1.25% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.74 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.74 |
| residual Sharpe after momentum and reversal | 0.88 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.63 |
| rank IC x 100 | 0.97 | 0.32 |
| IC t-stat | 5.08 | 2.17 |
| P&L t-stat, gross, unsmoothed | 3.09 | 2.47 |
| Sharpe, gross, best-net half-life | 0.94 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 | 0.60 |
| best-net half-life | 2 | 2 |
| style R² | 0.04 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.94 | **0.88** | 0.07 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.93 | 0.87 | 0.07 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.07 | 0.05 | 0.03 | -0.03 | -0.02 | 0.10 | -0.04 | 0.10 | -0.02 | -0.06 | -0.09 | -0.08 | -0.10 | 0.03 | 0.04 | 0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.72 | 0.93 | 2.18% | 0.41% | 3.2% |
| 2 | 0.74 | 0.94 | 2.23% | 0.37% | 2.9% |
| 5 | 0.71 | 0.90 | 2.15% | 0.35% | 2.7% |
| 10 | 0.69 | 0.87 | 2.08% | 0.33% | 2.6% |
| 20 | 0.65 | 0.83 | 1.97% | 0.31% | 2.5% |
| 40 | 0.56 | 0.73 | 1.69% | 0.29% | 2.3% |
| 60 | 0.49 | 0.66 | 1.46% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.97 | 0.96 | 0.97 | 0.96 | 0.93 | 0.93 | 0.93 | 0.90 | 0.87 | 0.87 | 0.85 | 0.83 | 0.80 | 0.79 | 0.77 | 0.80 | 0.78 | 0.77 | 0.78 | 0.74 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.58 | 0.85 | 0.60 | 1.03 | 0.76 | 0.85 | 0.60 |
| 2014 | 1.31 | 1.17 | 0.89 | 1.02 | 0.72 | 1.17 | 0.89 |
| 2015 | 0.98 | 2.46 | 2.25 | 2.45 | 2.22 | 2.46 | 2.25 |
| 2016 | 0.99 | 0.33 | 0.11 | 0.06 | -0.16 | 0.33 | 0.11 |
| 2017 | 0.22 | -0.75 | -0.94 | -0.74 | -0.94 | -0.75 | -0.94 |
| 2018 | 1.18 | 1.05 | 0.83 | 1.22 | 0.99 | 1.05 | 0.83 |
| 2019 | 0.78 | 1.34 | 1.19 | 1.35 | 1.18 | 1.34 | 1.19 |
| 2020 | 1.12 | 1.77 | 1.56 | 1.81 | 1.59 | 1.77 | 1.56 |
| 2021 | 1.59 | 0.73 | 0.53 | 0.67 | 0.45 | 0.73 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.94

- Top 1% of name-days: 29% of the gross P&L (16% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.71% against 2.83%).
- Against the market: long side 1.59% a year (Sharpe 0.37), short side 1.25% (Sharpe 0.25; positive = its names lagged the market); long share 56%. Raw: long 8.48%, short -5.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.55% | 0.31 | 0.19 |
| mid | 51% | 1.44% | 0.77 | 0.22 |
| high | 30% | 0.84% | 0.45 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.448% | 15.8% | 1302 |
| WPI@2004-01-02 |  | -0.275% | -9.7% | 1865 |
| RDYN@2006-06-28 | CSII | 0.214% | 7.6% | 1616 |
| AKN@2004-11-24 | AKRX | 0.188% | 6.6% | 1510 |
| MYL@2004-01-02 |  | 0.167% | 5.9% | 1993 |
| ABT@2004-01-02 | ABT | -0.157% | -5.5% | 2266 |
| ABMD@2004-01-02 | ABMD | 0.149% | 5.3% | 2266 |
| ALGN@2004-01-02 | ALGN | 0.145% | 5.1% | 1953 |
| SPNC@2004-01-02 |  | -0.133% | -4.7% | 842 |
| ENDP@2004-01-02 | ENDP | 0.132% | 4.7% | 1697 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02205 | -60.0% | 1.3231% | 4.7% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01756 | -58.7% | 1.0308% | 3.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01800 | -54.0% | 0.9720% | 3.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01675 | -51.5% | 0.8618% | 3.1% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.02010 | 40.8% | -0.8203% | -2.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01670 | -44.4% | 0.7418% | 2.6% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01548 | 46.8% | -0.7245% | -2.6% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01639 | 44.0% | -0.7207% | -2.6% |  |
| 2016-03-22 | AKN@2004-11-24 | AKRX | -0.01691 | 40.6% | -0.6866% | -2.4% |  |
| 2019-08-28 | LCI@2004-01-02 | LCI | -0.01903 | 34.3% | -0.6532% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.93

- Top 1% of name-days: 26% of the gross P&L (16% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.71% against 2.81%).
- Against the market: long side 1.58% a year (Sharpe 0.36), short side 1.25% (Sharpe 0.25; positive = its names lagged the market); long share 56%. Raw: long 8.47%, short -5.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.55% | 0.32 | 0.19 |
| mid | 51% | 1.45% | 0.77 | 0.22 |
| high | 29% | 0.81% | 0.43 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | 0.430% | 15.3% | 1302 |
| WPI@2004-01-02 |  | -0.271% | -9.6% | 1865 |
| AKN@2004-11-24 | AKRX | 0.224% | 8.0% | 1510 |
| RDYN@2006-06-28 | CSII | 0.215% | 7.6% | 1616 |
| MYL@2004-01-02 |  | 0.170% | 6.0% | 1993 |
| ABT@2004-01-02 | ABT | -0.166% | -5.9% | 2266 |
| ABMD@2004-01-02 | ABMD | 0.159% | 5.6% | 2266 |
| ALGN@2004-01-02 | ALGN | 0.147% | 5.2% | 1953 |
| DHR@2004-01-02 | DHR | -0.145% | -5.2% | 2266 |
| SPNC@2004-01-02 |  | -0.140% | -5.0% | 842 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-26 | SPPI@2004-01-02 | SPPI | -0.02202 | -60.0% | 1.3212% | 4.7% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | -0.01745 | -58.7% | 1.0242% | 3.6% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | -0.01750 | -54.0% | 0.9451% | 3.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01665 | -51.5% | 0.8569% | 3.1% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | -0.02009 | 40.8% | -0.8196% | -2.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.01672 | -44.4% | 0.7427% | 2.6% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.01513 | 46.8% | -0.7080% | -2.5% |  |
| 2016-09-06 | CPHD@2004-01-02 | CPHD | -0.01324 | 52.6% | -0.6969% | -2.5% |  |
| 2016-03-22 | AKN@2004-11-24 | AKRX | -0.01688 | 40.6% | -0.6855% | -2.4% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01525 | 44.0% | -0.6708% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.23 | 1.12 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **78,017**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
