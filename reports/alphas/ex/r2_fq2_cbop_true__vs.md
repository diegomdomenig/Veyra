# r2_fq2_cbop_true__vs

The main score sized by inverse volatility.

Family FU-Q, catalogue idea FQ2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.11 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 11% / 19% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 2.35 |
| IC t-stat (Newey-West, 10 lags) | 6.95 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 6.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.73 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.57 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.29 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.96 | 0.27 |
| residual Sharpe after momentum and reversal | 0.97 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.38 |
| rank IC x 100 | 0.67 | 0.91 |
| IC t-stat | 6.95 | 5.50 |
| P&L t-stat, gross, unsmoothed | 2.73 | 0.77 |
| Sharpe, gross, best-net half-life | 0.95 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.97** | 0.06 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.96 | 0.97 | 0.06 | -0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | -0.22 | 0.11 | 0.01 | -0.15 | 0.12 | 0.13 | 0.10 | 0.13 | -0.04 | -0.18 | 0.29 | -0.16 | -0.04 | 0.26 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.57 | 0.96 | 0.92% | 0.39% | 3.1% |
| 2 | 0.52 | 0.89 | 0.84% | 0.36% | 2.8% |
| 5 | 0.48 | 0.85 | 0.77% | 0.35% | 2.7% |
| 10 | 0.44 | 0.81 | 0.71% | 0.34% | 2.7% |
| 20 | 0.44 | 0.80 | 0.69% | 0.33% | 2.6% |
| 40 | 0.52 | 0.89 | 0.80% | 0.32% | 2.6% |
| 60 | 0.58 | 0.95 | 0.89% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.65 | 0.63 | 0.62 | 0.61 | 0.61 | 0.60 | 0.60 | 0.59 | 0.58 | 0.58 | 0.57 | 0.57 | 0.56 | 0.56 | 0.57 | 0.57 | 0.56 | 0.56 | 0.56 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | -0.76 | -1.21 | -0.76 | -1.21 | -1.17 | -1.58 |
| 2013 | -0.01 | -0.73 | -1.28 | -0.73 | -1.28 | -0.51 | -0.99 |
| 2014 | 0.91 | 0.54 | 0.04 | 0.54 | 0.04 | 0.12 | -0.31 |
| 2015 | 0.74 | 1.88 | 1.40 | 1.88 | 1.40 | 1.95 | 1.51 |
| 2016 | 0.45 | 1.28 | 0.81 | 1.28 | 0.81 | 0.91 | 0.48 |
| 2017 | 0.86 | 1.05 | 0.53 | 1.05 | 0.53 | 0.90 | 0.41 |
| 2018 | 1.11 | 2.88 | 2.44 | 2.88 | 2.44 | 2.88 | 2.48 |
| 2019 | 0.10 | -0.81 | -1.27 | -0.81 | -1.27 | -1.06 | -1.48 |
| 2020 | 0.29 | 0.13 | -0.17 | 0.13 | -0.17 | 0.86 | 0.56 |
| 2021 | 1.83 | 3.29 | 3.01 | 3.29 | 3.01 | 3.25 | 3.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: -23% of the gross P&L (11% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.76% against 1.57%).
- Against the market: long side 1.17% a year (Sharpe 0.66), short side 0.36% (Sharpe 0.22; positive = its names lagged the market); long share 77%. Raw: long 9.04%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.56% | 0.66 | 0.30 |
| mid | 36% | 0.57% | 0.66 | 0.33 |
| high | 28% | 0.43% | 0.49 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DPZ@2004-07-13 | DPZ | 0.066% | 4.2% | 2477 |
| MED@2004-01-02 | MED | 0.058% | 3.7% | 2465 |
| ALNY@2004-05-28 | ALNY | -0.057% | -3.7% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.049% | 3.2% | 2517 |
| CORE@2005-12-02 |  | 0.047% | 3.0% | 2407 |
| SRV@2004-01-02 | SCI | -0.047% | -3.0% | 2517 |
| STMP@2004-01-02 |  | 0.047% | 3.0% | 2424 |
| RRR@2004-01-02 | CHE | 0.046% | 2.9% | 2517 |
| RSG@2004-01-02 | RSG | 0.046% | 2.9% | 2517 |
| MANH@2004-01-02 | MANH | 0.045% | 2.9% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1985% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 130.4% | 0.1567% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00156 | 99.8% | 0.1560% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00043 | 295.4% | -0.1269% | -0.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00075 | 168.1% | -0.1267% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00064 | 193.5% | -0.1232% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00082 | 146.0% | 0.1192% | 0.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00131 | -89.9% | 0.1174% | 0.8% | yes |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00144 | 80.4% | -0.1155% | -0.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00095 | 114.4% | -0.1085% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.74 | 0.56 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **54,742**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
