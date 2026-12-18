# r2_xs19_ea_drift_short_response__base

Control: the plain surprise drift, S from a+3 decayed over 30 sessions (no short-volume conditioning).

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / -0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.57 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -91% / 15% / 10% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.45 |
| IC t-stat (Newey-West, 10 lags) | 4.22 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 3.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.48% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | 0.07 |
| residual Sharpe after momentum and reversal | 0.27 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.37 |
| rank IC x 100 | 0.32 | 0.37 |
| IC t-stat | 4.22 | 4.17 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.21 |
| Sharpe, gross, best-net half-life | 0.50 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.50 | **0.27** | 0.51 | 0.04 | 0.61 |
| unsmoothed (h0) | 0.16 | -0.14 | 0.47 | 0.04 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.17 | 0.18 | 0.04 | -0.04 | 0.06 | 0.70 | -0.07 | 0.47 | 0.11 | -0.42 | -0.41 | -0.23 | -0.30 | 0.53 | 0.73 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.16 | -2.53% | 2.82% | 22.4% |
| 2 | -0.35 | 0.29 | -1.11% | 1.78% | 14.1% |
| 5 | -0.11 | 0.37 | -0.32% | 1.18% | 9.4% |
| 10 | 0.07 | 0.43 | 0.21% | 0.76% | 6.1% |
| 20 | 0.20 | 0.47 | 0.56% | 0.52% | 4.2% |
| 40 | 0.27 | 0.49 | 0.78% | 0.40% | 3.2% |
| 60 | 0.30 | 0.50 | 0.87% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.31 | 0.33 | 0.35 | 0.38 | 0.37 | 0.33 | 0.34 | 0.34 | 0.35 | 0.33 | 0.30 | 0.31 | 0.28 | 0.31 | 0.29 | 0.26 | 0.26 | 0.29 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.53 | 0.22 | 0.41 | -0.95 | 0.53 | 0.22 |
| 2013 | -0.05 | -1.11 | -1.54 | -1.59 | -3.23 | -1.11 | -1.54 |
| 2014 | 0.22 | 1.74 | 1.29 | -0.06 | -1.67 | 1.74 | 1.29 |
| 2015 | 0.65 | 1.67 | 1.44 | 1.06 | 0.04 | 1.67 | 1.44 |
| 2016 | 0.17 | -1.44 | -1.65 | -1.83 | -2.95 | -1.44 | -1.65 |
| 2017 | 0.68 | 1.33 | 1.06 | 1.73 | 0.67 | 1.33 | 1.06 |
| 2018 | 0.44 | 1.56 | 1.29 | 1.11 | -0.28 | 1.56 | 1.29 |
| 2019 | 0.41 | -0.48 | -0.71 | -0.49 | -1.54 | -0.48 | -0.71 |
| 2020 | 0.11 | 0.84 | 0.72 | 0.27 | -0.22 | 0.84 | 0.72 |
| 2021 | 0.55 | 0.79 | 0.61 | 0.36 | -0.39 | 0.79 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.50

- Top 1% of name-days: -91% of the gross P&L (15% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.65% against 1.48%).
- Against the market: long side 1.48% a year (Sharpe 0.72), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 9.34%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.36% | 0.36 | 0.30 |
| mid | 53% | 0.79% | 0.58 | 0.34 |
| high | 22% | 0.33% | 0.21 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.102% | -6.9% | 2256 |
| DXCM@2005-04-14 | DXCM | 0.062% | 4.2% | 2429 |
| NVAX@2004-01-02 | NVAX | -0.061% | -4.1% | 916 |
| DVAX@2004-02-19 | DVAX | 0.051% | 3.5% | 982 |
| EPAM@2012-02-08 | EPAM | 0.051% | 3.4% | 2047 |
| STRP@2013-08-01 |  | -0.049% | -3.4% | 555 |
| VEEV@2013-10-16 | VEEV | 0.049% | 3.3% | 1783 |
| FTNT@2009-11-18 | FTNT | 0.048% | 3.2% | 2371 |
| SQ@2015-11-19 | SQ | 0.047% | 3.2% | 1171 |
| HUBS@2014-10-09 | HUBS | 0.047% | 3.2% | 1546 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00231 | 134.8% | -0.3120% | -2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00161 | 151.2% | -0.2427% | -1.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00322 | 68.6% | -0.2206% | -1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00232 | 92.7% | -0.2152% | -1.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00193 | 108.0% | -0.2087% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00211 | 98.0% | 0.2064% | 1.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00238 | -84.5% | 0.2012% | 1.4% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00183 | 103.9% | -0.1901% | -1.3% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00274 | -69.4% | -0.1898% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1745% | -1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -136% of the gross P&L (22% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.73% against 0.54%).
- Against the market: long side 0.99% a year (Sharpe 0.35), short side -0.49% (Sharpe -0.20; positive = its names lagged the market); long share 199%. Raw: long 8.87%, short -8.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.43% | 0.28 | 0.30 |
| mid | -14% | -0.07% | -0.04 | 0.33 |
| high | 34% | 0.18% | 0.09 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.204% | -38.1% | 976 |
| STRP@2013-08-01 | STRP | -0.178% | -33.2% | 200 |
| ADBE@2004-01-02 | ADBE | 0.116% | 21.7% | 1201 |
| ZS@2018-03-16 | ZS | -0.101% | -18.8% | 318 |
| RHAT@2004-01-02 |  | 0.092% | 17.2% | 921 |
| SPWH@2014-04-17 | SPWH | 0.091% | 17.1% | 222 |
| JOYG@2004-01-02 |  | 0.089% | 16.5% | 652 |
| MU@2004-01-02 | MU | -0.084% | -15.8% | 1202 |
| AXSM@2015-11-19 | AXSM | -0.081% | -15.2% | 330 |
| LULU@2007-07-30 | LULU | 0.078% | 14.5% | 1188 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00786 | 151.2% | -1.1887% | -22.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01081 | 72.5% | -0.7838% | -14.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00684 | 92.7% | -0.6338% | -11.8% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02742 | 22.9% | 0.6287% | 11.8% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04255 | 14.1% | -0.5982% | -11.2% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.02723 | 20.1% | 0.5461% | 10.2% |  |
| 2012-04-24 | BLI@2004-01-02 | BIG | -0.02106 | -24.1% | 0.5069% | 9.5% |  |
| 2015-01-07 | AMBA@2012-10-10 | AMBA | 0.03379 | 13.5% | 0.4550% | 8.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00461 | 98.0% | 0.4521% | 8.5% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.02130 | 21.2% | -0.4520% | -8.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.29 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **33,910**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
