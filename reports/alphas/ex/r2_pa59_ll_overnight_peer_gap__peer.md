# r2_pa59_ll_overnight_peer_gap__peer

PA59's peer leg alone: b x the peers' overnight residual into t / sd (catch-up with the peers).

Family PX-A, catalogue idea PA59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.33 |
| Sharpe, net, traded one session later | -0.97 |
| Sharpe, net of the cost model ($100M) | -2.13 |
| annual return, net of 5 bps | -2.18% |
| daily turnover | 14.7% |
| cost-model cost a year | 4.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.35% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.38 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.38 |
| residual Sharpe after momentum and reversal | 0.49 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.36 |
| rank IC x 100 | 0.03 | -0.02 |
| IC t-stat | 0.32 | -0.17 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.27 |
| Sharpe, gross, best-net half-life | -0.03 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.91 | -0.82 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.49** | 0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.51 | 0.49 | 0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.19 | 0.14 | 0.01 | -0.03 | -0.01 | 0.61 | 0.14 | 0.26 | 0.15 | -0.30 | -0.31 | -0.21 | -0.21 | 0.25 | 0.45 | -1.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.33 | 0.51 | -15.02% | 15.58% | 123.7% |
| 2 | -5.65 | 0.14 | -9.83% | 9.83% | 78.0% |
| 5 | -3.86 | -0.12 | -7.04% | 6.57% | 52.2% |
| 10 | -2.74 | -0.22 | -5.34% | 4.65% | 36.9% |
| 20 | -1.80 | -0.17 | -3.85% | 3.23% | 25.6% |
| 40 | -1.17 | -0.09 | -2.70% | 2.25% | 17.9% |
| 60 | -0.91 | -0.03 | -2.18% | 1.85% | 14.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.01 | -0.14 | -0.02 | 0.07 | 0.05 | 0.08 | 0.04 | -0.02 | -0.06 | -0.09 | 0.08 | -0.02 | -0.23 | 0.17 | -0.01 | 0.08 | -0.05 | -0.10 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.71 | -14.69 | 0.71 | -14.69 | 0.27 | -1.43 |
| 2013 | 0.29 | 2.03 | -14.24 | 2.03 | -14.24 | 1.16 | -0.57 |
| 2014 | -0.06 | 0.33 | -12.88 | 0.33 | -12.88 | -1.38 | -2.87 |
| 2015 | -0.30 | -0.68 | -11.54 | -0.68 | -11.54 | 1.04 | 0.22 |
| 2016 | -0.34 | -0.04 | -10.25 | -0.04 | -10.25 | -2.20 | -3.32 |
| 2017 | 0.09 | 1.25 | -12.06 | 1.25 | -12.06 | 0.89 | -0.53 |
| 2018 | 0.10 | 0.88 | -11.83 | 0.88 | -11.83 | -1.07 | -2.55 |
| 2019 | 0.51 | 1.86 | -10.55 | 1.86 | -10.55 | -0.17 | -1.26 |
| 2020 | -0.00 | 0.34 | -5.11 | 0.34 | -5.11 | 0.60 | 0.19 |
| 2021 | 0.00 | 0.08 | -7.41 | 0.08 | -7.41 | -0.30 | -1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: 88% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.79% against 0.81%).
- Against the market: long side 0.25% a year (Sharpe 0.24), short side 0.57% (Sharpe 0.55; positive = its names lagged the market); long share 31%. Raw: long 8.13%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.43% | 0.64 | 0.28 |
| mid | 23% | 0.19% | 0.24 | 0.32 |
| high | 24% | 0.20% | 0.19 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.035% | -4.3% | 2430 |
| FD@2004-01-02 | M | 0.034% | 4.2% | 2492 |
| VRX@2004-01-02 | BHC | 0.034% | 4.1% | 2517 |
| ECA@2004-01-02 | ECA | 0.031% | 3.8% | 1862 |
| BWS@2004-01-02 | CAL | 0.029% | 3.5% | 2517 |
| WATT@2014-03-28 | WATT | 0.027% | 3.3% | 542 |
| COUP@2016-10-06 | COUP | -0.026% | -3.2% | 942 |
| MEOH@2004-01-02 | MEOH | -0.026% | -3.2% | 2517 |
| WDC@2004-01-02 | WDC | -0.025% | -3.1% | 2517 |
| PAAS@2004-01-02 | PAAS | -0.025% | -3.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2290% | -2.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00110 | 146.0% | -0.1605% | -2.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00114 | 119.6% | 0.1365% | 1.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00099 | 121.7% | -0.1203% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00064 | 172.2% | 0.1111% | 1.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00083 | 124.5% | 0.1037% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00080 | 130.0% | -0.1037% | -1.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00088 | 114.4% | 0.1006% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00059 | 168.1% | 0.0994% | 1.2% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.00176 | -53.9% | -0.0946% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.01 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **87,383**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
