# r2_fq66_value_remeasured_composite__ctrl_ibe

Control (FQ66 component, FQ46a): within-industry rank of intangible-adjusted book / market cap; ex-financials.

Family FU-Q, catalogue idea FQ66; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 125% / 12% / -56% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -1.03 |
| IC t-stat (Newey-West, 10 lags) | -3.05 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0035 / -3.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.26 |
| residual Sharpe after momentum and reversal | 0.70 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.21 |
| rank IC x 100 | -0.35 | -0.59 |
| IC t-stat | -3.05 | -3.51 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.78 |
| Sharpe, gross, best-net half-life | 0.24 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.04 |
| best-net half-life | 2 | 0 |
| style R² | 0.60 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.70** | -0.30 | 0.02 | 0.42 |
| unsmoothed (h0) | 0.31 | 0.70 | -0.30 | 0.02 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.12 | -0.16 | -0.03 | 0.12 | -0.12 | -0.62 | 0.02 | -0.42 | -0.09 | 0.32 | 0.48 | 0.26 | 0.12 | -0.29 | 0.60 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.31 | -0.09% | 0.50% | 4.0% |
| 2 | -0.03 | 0.24 | -0.07% | 0.32% | 2.6% |
| 5 | -0.07 | 0.18 | -0.14% | 0.28% | 2.2% |
| 10 | -0.10 | 0.14 | -0.21% | 0.27% | 2.1% |
| 20 | -0.12 | 0.12 | -0.26% | 0.26% | 2.0% |
| 40 | -0.13 | 0.11 | -0.27% | 0.25% | 2.0% |
| 60 | -0.13 | 0.11 | -0.27% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.35 | -0.36 | -0.37 | -0.37 | -0.37 | -0.37 | -0.38 | -0.38 | -0.38 | -0.38 | -0.38 | -0.39 | -0.39 | -0.39 | -0.40 | -0.40 | -0.40 | -0.41 | -0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.42 | 0.22 | -0.17 | 0.22 | -0.17 | 0.20 | -0.08 |
| 2013 | -0.34 | 0.11 | -0.36 | 0.11 | -0.36 | 0.07 | -0.28 |
| 2014 | -0.06 | 0.17 | -0.25 | 0.17 | -0.25 | 0.23 | -0.09 |
| 2015 | -1.04 | -0.84 | -1.14 | -0.84 | -1.14 | -0.89 | -1.12 |
| 2016 | 0.41 | 1.64 | 1.25 | 1.64 | 1.25 | 1.62 | 1.33 |
| 2017 | -0.59 | -1.22 | -1.68 | -1.22 | -1.68 | -1.29 | -1.64 |
| 2018 | -0.14 | 0.44 | 0.01 | 0.44 | 0.01 | 0.29 | -0.04 |
| 2019 | -0.84 | -0.45 | -0.78 | -0.45 | -0.78 | -0.48 | -0.74 |
| 2020 | -0.54 | 0.58 | 0.31 | 0.58 | 0.31 | 0.33 | 0.12 |
| 2021 | 0.07 | 2.00 | 1.67 | 2.00 | 1.67 | 1.90 | 1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: 125% of the gross P&L (12% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.69% against 0.66%).
- Against the market: long side 0.61% a year (Sharpe 0.46), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 93%. Raw: long 8.50%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 208% | 1.38% | 1.05 | 0.32 |
| mid | -97% | -0.64% | -0.44 | 0.34 |
| high | -11% | -0.07% | -0.07 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.075% | -11.4% | 2517 |
| MU@2004-01-02 | MU | 0.052% | 7.9% | 2517 |
| STRP@2013-08-01 |  | -0.047% | -7.1% | 565 |
| UBNT@2011-10-14 | UI | -0.045% | -6.8% | 2307 |
| LNG@2004-01-02 | LNG | -0.045% | -6.8% | 2517 |
| NAV@2004-01-02 |  | -0.043% | -6.5% | 2391 |
| PODD@2007-05-15 | PODD | -0.043% | -6.4% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.043% | -6.4% | 2517 |
| IMMU@2004-01-02 |  | -0.043% | -6.4% | 921 |
| GNRC@2010-02-11 | GNRC | -0.040% | -6.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00124 | 281.1% | -0.3479% | -5.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 230.9% | 0.2130% | 3.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00145 | 140.1% | -0.2029% | -3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00129 | 151.2% | -0.1944% | -2.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00063 | 295.4% | -0.1865% | -2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00127 | 145.0% | -0.1847% | -2.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00158 | 114.4% | -0.1803% | -2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00091 | 193.5% | 0.1752% | 2.6% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00210 | 71.6% | -0.1503% | -2.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00135 | 108.0% | -0.1459% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.26 | -0.52 |

## Trials

Trials in this window, every evaluation counted: **76,260**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
