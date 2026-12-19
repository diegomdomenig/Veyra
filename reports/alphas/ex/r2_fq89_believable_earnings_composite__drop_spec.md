# r2_fq89_believable_earnings_composite__drop_spec

Drop-one (variant b): the composite without serial special items.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -417% / 12% / 19% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.10 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.59% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.01% / 0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | -0.07 |
| residual Sharpe after momentum and reversal | 0.21 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.04 |
| rank IC x 100 | 0.28 | 0.66 |
| IC t-stat | 2.33 | 3.41 |
| P&L t-stat, gross, unsmoothed | 0.10 | -0.21 |
| Sharpe, gross, best-net half-life | 0.03 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.21 |
| best-net half-life | 0 | 60 |
| style R² | 0.62 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.03 | **0.21** | -0.20 | -0.02 | 0.13 |
| unsmoothed (h0) | 0.03 | 0.21 | -0.20 | -0.02 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.02 | -0.49 | -0.02 | 0.07 | -0.26 | -0.35 | 0.05 | -0.38 | 0.15 | 0.37 | 0.29 | 0.60 | 0.36 | -0.36 | 0.62 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.03 | -0.59% | 0.42% | 3.4% |
| 2 | -0.26 | -0.03 | -0.64% | 0.33% | 2.6% |
| 5 | -0.28 | -0.05 | -0.68% | 0.30% | 2.4% |
| 10 | -0.30 | -0.08 | -0.73% | 0.29% | 2.3% |
| 20 | -0.32 | -0.10 | -0.76% | 0.28% | 2.2% |
| 40 | -0.29 | -0.07 | -0.69% | 0.27% | 2.2% |
| 60 | -0.27 | -0.05 | -0.64% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.26 | 0.25 | 0.25 | 0.24 | 0.24 | 0.25 | 0.25 | 0.24 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.16 | -0.36 | 0.16 | -0.36 | 0.16 | -0.36 |
| 2013 | 0.39 | -0.20 | -0.71 | -0.20 | -0.71 | -0.20 | -0.71 |
| 2014 | 0.50 | -0.25 | -0.68 | -0.25 | -0.68 | -0.25 | -0.68 |
| 2015 | 0.22 | -0.00 | -0.34 | -0.00 | -0.34 | -0.00 | -0.34 |
| 2016 | 0.55 | 1.87 | 1.57 | 1.87 | 1.57 | 1.87 | 1.57 |
| 2017 | 0.23 | -1.00 | -1.32 | -1.00 | -1.32 | -1.00 | -1.32 |
| 2018 | 0.33 | 0.15 | -0.17 | 0.15 | -0.17 | 0.15 | -0.17 |
| 2019 | -0.09 | -0.72 | -1.05 | -0.72 | -1.05 | -0.72 | -1.05 |
| 2020 | -0.95 | -1.77 | -1.96 | -1.77 | -1.96 | -1.77 | -1.96 |
| 2021 | 1.25 | 2.08 | 1.89 | 2.08 | 1.89 | 2.08 | 1.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.03

- Top 1% of name-days: -417% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.24% against 0.08%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side 0.05% (Sharpe 0.03; positive = its names lagged the market); long share 11%. Raw: long 7.88%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 955% | 0.77% | 0.76 | 0.32 |
| mid | -244% | -0.20% | -0.17 | 0.34 |
| high | -610% | -0.49% | -0.50 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.074% | -91.2% | 2456 |
| CD@2004-01-02 | CAR | 0.069% | 84.9% | 2505 |
| MED@2004-01-02 | MED | 0.054% | 66.8% | 2465 |
| SGMS@2004-01-02 | SGMS | 0.050% | 62.0% | 2358 |
| ALNY@2004-05-28 | ALNY | -0.050% | -61.7% | 2517 |
| MANH@2004-01-02 | MANH | 0.045% | 55.6% | 2480 |
| UBNT@2011-10-14 | UI | 0.044% | 54.8% | 2307 |
| AMZN@2004-01-02 | AMZN | -0.044% | -54.8% | 2517 |
| TUP@2004-01-02 | TUP | -0.039% | -48.9% | 2368 |
| MU@2004-01-02 | MU | -0.039% | -48.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00130 | 171.6% | -0.2236% | -27.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00140 | 146.0% | 0.2041% | 25.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00181 | 108.3% | 0.1960% | 24.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00090 | 172.2% | -0.1543% | -19.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00090 | 168.1% | -0.1513% | -18.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00130 | 110.5% | -0.1436% | -17.8% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00203 | -69.2% | -0.1404% | -17.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1385% | -17.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00195 | 70.5% | 0.1379% | 17.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00132 | 101.1% | -0.1337% | -16.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.25 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **88,993**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
