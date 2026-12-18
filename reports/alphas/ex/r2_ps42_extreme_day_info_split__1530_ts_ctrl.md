# r2_ps42_extreme_day_info_split__1530_ts_ctrl

Control for __1530_ts: every big move followed at age 0 and faded at ages 1 .. 5, whatever its info.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.10 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.40 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 21% / -1% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.38 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.53 |
| Sharpe, net of the cost model ($100M) | -1.41 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 9.5% |
| cost-model cost a year | 3.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.42% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.31 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 0.21 | 0.28 |
| residual Sharpe after momentum and reversal | 0.10 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.33 |
| rank IC x 100 | 0.10 | 0.08 |
| IC t-stat | 1.38 | 0.90 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.72 |
| Sharpe, gross, best-net half-life | 0.27 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.01 |
| best-net half-life | 20 | 60 |
| style R² | 0.36 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.30 | **0.10** | -0.14 | 0.26 | 0.22 |
| unsmoothed (h0) | 0.21 | -0.02 | -0.08 | 0.52 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.32 | -0.02 | -0.10 | 0.01 | 0.24 | -0.31 | -0.30 | -0.03 | -0.23 | 0.16 | 0.24 | 0.19 | 0.20 | -0.03 | 0.36 | -1.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.82 | 0.21 | -10.73% | 11.73% | 93.1% |
| 2 | -1.29 | 0.24 | -5.12% | 5.82% | 46.2% |
| 5 | -0.93 | 0.22 | -2.85% | 3.27% | 25.9% |
| 10 | -0.58 | 0.30 | -1.45% | 1.95% | 15.5% |
| 20 | -0.36 | 0.27 | -0.82% | 1.20% | 9.5% |
| 40 | -0.38 | 0.09 | -0.86% | 0.82% | 6.5% |
| 60 | -0.41 | 0.01 | -0.93% | 0.70% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.02 | -0.02 | 0.06 | 0.02 | 0.05 | 0.07 | 0.07 | 0.00 | -0.07 | 0.02 | -0.02 | -0.07 | -0.08 | 0.05 | 0.13 | 0.11 | 0.15 | 0.07 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 0.78 | -0.42 | 1.80 | -1.03 | 0.65 | -0.23 |
| 2013 | -0.02 | -1.20 | -2.68 | 0.30 | -3.07 | -1.08 | -2.15 |
| 2014 | -0.20 | -0.25 | -1.37 | -0.88 | -3.37 | -0.41 | -1.20 |
| 2015 | 0.00 | -1.32 | -2.50 | 0.52 | -2.03 | -0.87 | -1.65 |
| 2016 | 0.20 | 0.15 | -0.89 | -0.39 | -2.30 | 0.83 | 0.01 |
| 2017 | 0.16 | -0.52 | -1.73 | 0.03 | -2.29 | -0.72 | -1.53 |
| 2018 | 0.13 | 0.02 | -1.14 | 0.56 | -1.91 | -0.37 | -1.20 |
| 2019 | -0.12 | 0.30 | -0.70 | 0.82 | -1.40 | 0.46 | -0.26 |
| 2020 | 0.33 | 1.56 | 1.13 | -0.16 | -1.37 | 1.55 | 1.23 |
| 2021 | 0.09 | 0.98 | 0.23 | 0.28 | -1.30 | 0.51 | -0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.30

- Top 1% of name-days: 51% of the gross P&L (21% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.97% against 0.75%).
- Against the market: long side 0.13% a year (Sharpe 0.07), short side 0.62% (Sharpe 0.36; positive = its names lagged the market); long share 18%. Raw: long 8.00%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.03% | 0.02 | 0.34 |
| mid | 33% | 0.24% | 0.19 | 0.34 |
| high | 64% | 0.48% | 0.37 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.119% | -15.9% | 2186 |
| CARA@2014-01-31 | CARA | 0.077% | 10.2% | 1241 |
| AVII@2004-01-02 | SRPT | 0.070% | 9.3% | 2326 |
| MNTA@2004-06-22 |  | 0.067% | 8.9% | 2224 |
| CCXI@2012-02-08 | CCXI | 0.064% | 8.5% | 454 |
| AERI@2013-10-25 | AERI | 0.063% | 8.4% | 1685 |
| CWEI@2004-01-02 |  | -0.059% | -7.8% | 1340 |
| CVT@2013-08-09 |  | -0.058% | -7.7% | 165 |
| ACAD@2004-05-27 | ACAD | -0.058% | -7.7% | 2212 |
| WVE@2015-11-11 | WVE | -0.057% | -7.5% | 604 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00967 | 85.8% | 0.8303% | 11.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00501 | 134.8% | -0.6750% | -9.0% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.00869 | 65.4% | -0.5686% | -7.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00609 | 92.7% | -0.5644% | -7.5% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.00771 | -63.6% | -0.4902% | -6.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00231 | 193.5% | -0.4478% | -6.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00724 | -60.0% | 0.4343% | 5.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00437 | 96.0% | 0.4195% | 5.6% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00674 | -62.2% | -0.4189% | -5.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00588 | 67.9% | -0.3992% | -5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: -116% of the gross P&L (17% of the absolute contributions); top 10 names: -71%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 1.39% against 1.25%).
- Against the market: long side -1.11% a year (Sharpe -0.25), short side 2.37% (Sharpe 0.51; positive = its names lagged the market); long share -89%. Raw: long 7.11%, short -5.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.13% | 0.04 | 0.34 |
| mid | 80% | 1.00% | 0.28 | 0.34 |
| high | 10% | 0.12% | 0.04 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.297% | -23.8% | 69 |
| CYRX@2015-07-24 | CYRX | -0.258% | -20.7% | 60 |
| IPOC@2020-06-12 | CLOV | 0.248% | 19.9% | 8 |
| AVII@2004-01-02 | SRPT | -0.215% | -17.2% | 244 |
| CVT@2013-08-09 | CVT | -0.197% | -15.8% | 22 |
| CCXI@2012-02-08 | CCXI | 0.190% | 15.2% | 35 |
| ESPR@2013-06-26 | ESPR | -0.180% | -14.4% | 211 |
| BE@2018-07-25 | BE | -0.179% | -14.4% | 42 |
| PRVB@2018-07-24 | PRVB | 0.179% | 14.4% | 48 |
| DPII@2004-01-02 | INFI | -0.177% | -14.2% | 105 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.03047 | 85.8% | 2.6151% | 21.0% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03030 | 73.9% | -2.2381% | -18.0% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | -0.07182 | -28.7% | 2.0646% | 16.6% |  |
| 2017-12-29 | WATT@2014-03-28 | WATT | -0.05148 | -38.4% | 1.9763% | 15.9% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | -0.02992 | 65.4% | -1.9566% | -15.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.01798 | 99.8% | 1.7938% | 14.4% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.02912 | 57.0% | -1.6597% | -13.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01682 | 92.7% | -1.5590% | -12.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.01728 | 85.3% | -1.4746% | -11.8% |  |
| 2020-08-26 | CYRX@2015-07-24 | CYRX | -0.04848 | 27.9% | -1.3547% | -10.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.03 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **38,740**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
