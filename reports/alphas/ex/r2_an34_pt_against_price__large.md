# r2_an34_pt_against_price__large

As main, ranks 1-1,000 only (market cap at t-1).

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.16 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.12 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 81% / 35% / 97% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 5.4% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.18 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.07 | -0.00 |
| residual Sharpe after momentum and reversal | 0.16 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.11 |
| rank IC x 100 | -0.01 | 0.04 |
| IC t-stat | -0.15 | 0.66 |
| P&L t-stat, gross, unsmoothed | 0.23 | -0.01 |
| Sharpe, gross, best-net half-life | 0.22 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.05 |
| best-net half-life | 5 | 5 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.22 | **0.16** | 0.14 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.07 | 0.02 | 0.09 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | 0.09 | -0.05 | 0.03 | 0.01 | 0.13 | 0.01 | 0.05 | -0.03 | -0.07 | -0.05 | -0.05 | -0.09 | 0.08 | 0.03 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.07 | -1.14% | 1.43% | 11.4% |
| 2 | -0.06 | 0.14 | -0.31% | 0.91% | 7.3% |
| 5 | 0.05 | 0.22 | 0.22% | 0.68% | 5.4% |
| 10 | -0.02 | 0.13 | -0.08% | 0.55% | 4.4% |
| 20 | -0.06 | 0.07 | -0.28% | 0.44% | 3.5% |
| 40 | -0.05 | 0.07 | -0.22% | 0.40% | 3.2% |
| 60 | -0.06 | 0.05 | -0.31% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.05 | -0.01 | -0.00 | -0.07 | -0.07 | -0.06 | -0.05 | 0.01 | 0.01 | 0.00 | -0.03 | -0.02 | 0.03 | -0.03 | -0.01 | -0.05 | 0.02 | -0.00 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | 0.34 | 0.21 | -0.17 | -0.39 | 0.34 | 0.21 |
| 2013 | -0.17 | -0.87 | -1.07 | -1.22 | -1.65 | -0.87 | -1.07 |
| 2014 | 0.19 | 0.49 | 0.33 | -0.87 | -1.15 | 0.49 | 0.33 |
| 2015 | -0.66 | 1.68 | 1.63 | n/a | n/a | 1.68 | 1.63 |
| 2016 | -0.52 | -0.03 | -0.12 | -1.66 | -1.83 | -0.03 | -0.12 |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.17 | 0.08 | -0.06 | -1.60 | -1.75 | 0.08 | -0.06 |
| 2019 | 0.03 | 0.02 | -0.23 | 0.93 | 0.49 | 0.02 | -0.23 |
| 2020 | 0.13 | 1.14 | 0.88 | 1.85 | 1.37 | 1.14 | 0.88 |
| 2021 | 0.01 | 0.65 | 0.41 | 0.73 | 0.43 | 0.65 | 0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.22

- Top 1% of name-days: 81% of the gross P&L (35% of the absolute contributions); top 10 names: 97%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.56% against 1.03%).
- Against the market: long side 0.88% a year (Sharpe 0.19), short side 0.16% (Sharpe 0.04; positive = its names lagged the market); long share 85%. Raw: long 5.82%, short -4.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.31% | 0.36 | 0.01 |
| mid | 86% | 0.89% | 0.34 | 0.08 |
| high | -16% | -0.16% | -0.04 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | 0.920% | 89.1% | 871 |
| FB@2012-05-18 | FB | 0.645% | 62.4% | 1044 |
| TRGP@2010-12-07 | TRGP | 0.371% | 35.9% | 727 |
| BBY@2004-01-02 | BBY | -0.342% | -33.1% | 547 |
| COMM@2013-10-25 | COMM | -0.342% | -33.1% | 694 |
| AMAT@2004-01-02 | AMAT | -0.321% | -31.0% | 785 |
| FANG@2012-10-12 | FANG | 0.312% | 30.2% | 770 |
| FFIV@2004-01-02 | FFIV | 0.263% | 25.5% | 663 |
| DLPH@2011-11-17 | APTV | -0.254% | -24.6% | 824 |
| APC@2004-01-02 | APC | -0.250% | -24.2% | 49 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-11-28 | CLR@2007-05-15 | CLR | -0.18641 | -19.9% | 3.7121% | 36.0% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.05978 | 61.9% | 3.7007% | 35.9% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.09243 | 29.6% | 2.7368% | 26.5% |  |
| 2014-01-16 | BBY@2004-01-02 | BBY | 0.07951 | -28.6% | -2.2728% | -22.0% |  |
| 2014-12-08 | CLR@2007-05-15 | CLR | -0.19031 | -11.7% | 2.2351% | 21.7% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.02988 | 74.3% | 2.2203% | 21.5% |  |
| 2019-05-09 | COMM@2013-10-25 | COMM | 0.09631 | -18.2% | -1.7542% | -17.0% |  |
| 2014-11-28 | APC@2004-01-02 | APC | 0.15974 | -10.5% | -1.6812% | -16.3% |  |
| 2019-03-21 | BIIB@2004-01-02 | BIIB | -0.05293 | -29.2% | 1.5471% | 15.0% |  |
| 2019-01-24 | AMAT@2004-01-02 | AMAT | -0.15061 | 10.2% | -1.5408% | -14.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 26% of the gross P&L (13% of the absolute contributions); top 10 names: 162%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.05% against 0.40%).
- Against the market: long side 0.95% a year (Sharpe 0.19), short side -0.55% (Sharpe -0.12; positive = its names lagged the market); long share 236%. Raw: long 6.18%, short -5.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.28% | 0.35 | 0.01 |
| mid | 167% | 0.67% | 0.19 | 0.08 |
| high | -136% | -0.55% | -0.12 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SINA@2004-01-02 | SINA | -0.364% | -90.2% | 73 |
| FB@2012-05-18 | FB | 0.341% | 84.6% | 214 |
| TRGP@2010-12-07 | TRGP | 0.335% | 83.0% | 83 |
| RHAT@2004-01-02 | RHT | -0.313% | -77.7% | 267 |
| FANG@2012-10-12 | FANG | 0.303% | 75.2% | 282 |
| VIR@2019-10-11 | VIR | 0.300% | 74.3% | 103 |
| WAGE@2012-05-10 | WAGE | 0.297% | 73.8% | 7 |
| COTY@2013-06-13 | COTY | 0.289% | 71.6% | 143 |
| KOG@2006-06-21 | KOG | -0.276% | -68.4% | 35 |
| OLLI@2015-07-16 | OLLI | -0.260% | -64.4% | 61 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.08729 | 74.3% | 6.4873% | 161.1% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.09105 | 45.4% | -4.1319% | -102.6% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.05303 | 61.9% | 3.2832% | 81.5% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.08745 | 30.5% | 2.6699% | 66.3% |  |
| 2021-01-28 | VIR@2019-10-11 | VIR | 0.08667 | -29.3% | -2.5395% | -63.1% |  |
| 2019-03-04 | FMC@2004-01-02 | FMC | -0.19705 | -12.7% | 2.5012% | 62.1% |  |
| 2013-10-24 | CDN@2004-01-02 | CDNS | 0.19993 | -10.3% | -2.0668% | -51.3% |  |
| 2019-03-21 | BIIB@2004-01-02 | BIIB | -0.06308 | -29.2% | 1.8440% | 45.8% |  |
| 2014-02-07 | ATHN@2007-09-20 | ATHN | -0.07328 | 25.1% | -1.8363% | -45.6% |  |
| 2019-05-09 | COMM@2013-10-25 | COMM | 0.08160 | -18.2% | -1.4862% | -36.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.03 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **92,059**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
