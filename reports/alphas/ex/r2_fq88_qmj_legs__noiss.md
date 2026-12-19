# r2_fq88_qmj_legs__noiss

PROF + SAFE + PAY with PAY built without the issuance component.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -35% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 1.82 |
| IC t-stat (Newey-West, 10 lags) | 5.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 5.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.69 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.79% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.34% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.57.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.08 |
| residual Sharpe after momentum and reversal | 0.87 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.19 |
| rank IC x 100 | 0.62 | 1.00 |
| IC t-stat | 5.05 | 4.55 |
| P&L t-stat, gross, unsmoothed | 1.69 | 0.22 |
| Sharpe, gross, best-net half-life | 0.64 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | -0.05 |
| best-net half-life | 0 | 0 |
| style R² | 0.51 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.87** | -0.16 | -0.05 | 0.10 |
| unsmoothed (h0) | 0.64 | 0.87 | -0.16 | -0.05 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | -0.41 | 0.03 | 0.08 | -0.28 | -0.31 | 0.10 | -0.25 | 0.14 | 0.32 | 0.15 | 0.55 | 0.02 | -0.30 | 0.51 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 0.64 | 0.79% | 0.41% | 3.3% |
| 2 | 0.31 | 0.56 | 0.70% | 0.32% | 2.5% |
| 5 | 0.27 | 0.50 | 0.61% | 0.30% | 2.3% |
| 10 | 0.24 | 0.48 | 0.56% | 0.28% | 2.2% |
| 20 | 0.23 | 0.46 | 0.51% | 0.27% | 2.2% |
| 40 | 0.22 | 0.45 | 0.48% | 0.27% | 2.1% |
| 60 | 0.22 | 0.45 | 0.48% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.59 | 0.57 | 0.56 | 0.55 | 0.55 | 0.55 | 0.54 | 0.53 | 0.52 | 0.52 | 0.52 | 0.51 | 0.51 | 0.51 | 0.51 | 0.51 | 0.52 | 0.51 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | -0.90 | -1.33 | -0.90 | -1.33 | -0.90 | -1.33 |
| 2013 | 0.07 | -1.64 | -2.10 | -1.64 | -2.10 | -1.64 | -2.10 |
| 2014 | 0.96 | 0.88 | 0.50 | 0.88 | 0.50 | 0.88 | 0.50 |
| 2015 | 0.59 | 1.04 | 0.72 | 1.04 | 0.72 | 1.04 | 0.72 |
| 2016 | 1.00 | 2.95 | 2.65 | 2.95 | 2.65 | 2.95 | 2.65 |
| 2017 | 0.60 | -0.24 | -0.62 | -0.24 | -0.62 | -0.24 | -0.62 |
| 2018 | 1.07 | 2.07 | 1.74 | 2.07 | 1.74 | 2.07 | 1.74 |
| 2019 | -0.21 | -0.86 | -1.21 | -0.86 | -1.21 | -0.86 | -1.21 |
| 2020 | -0.28 | -0.67 | -0.87 | -0.67 | -0.87 | -0.67 | -0.87 |
| 2021 | 1.78 | 2.88 | 2.65 | 2.88 | 2.65 | 2.88 | 2.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -35% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.62% against 1.45%).
- Against the market: long side 1.10% a year (Sharpe 0.86), short side 0.34% (Sharpe 0.20; positive = its names lagged the market); long share 76%. Raw: long 8.98%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 1.27% | 1.25 | 0.31 |
| mid | 4% | 0.06% | 0.05 | 0.34 |
| high | 8% | 0.12% | 0.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.094% | -6.5% | 2478 |
| MED@2004-01-02 | MED | 0.067% | 4.6% | 2465 |
| TWP@2004-01-02 | TREX | 0.057% | 3.9% | 2471 |
| MANH@2004-01-02 | MANH | 0.053% | 3.6% | 2480 |
| AMBA@2012-10-10 | AMBA | 0.052% | 3.6% | 2078 |
| USNA@2004-01-02 | USNA | 0.051% | 3.5% | 2466 |
| HEES@2006-01-31 | HEES | 0.050% | 3.5% | 2307 |
| NFLX@2004-01-02 | NFLX | -0.050% | -3.5% | 2517 |
| ALGN@2004-01-02 | ALGN | 0.048% | 3.3% | 2517 |
| PODD@2007-05-15 | PODD | -0.046% | -3.1% | 2477 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00101 | 199.7% | -0.2013% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00113 | 168.1% | -0.1897% | -1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00063 | 281.1% | -0.1759% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00149 | 114.4% | -0.1699% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00092 | 171.6% | -0.1578% | -1.1% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00197 | 76.6% | 0.1510% | 1.0% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00193 | 71.9% | 0.1391% | 1.0% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00164 | 73.1% | 0.1197% | 0.8% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00188 | -62.3% | 0.1172% | 0.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00120 | 97.6% | -0.1171% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.85 | 0.49 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **87,075**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
