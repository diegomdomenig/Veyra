# r2_sh3_svr_band_decomposition__fast_looffx

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; fast band, traded among names with a below-median off-exchange share only (mirror).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / 20% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.68 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.54 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -2.16 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.32% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.64 |
| residual Sharpe after momentum and reversal | 0.54 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.70 |
| rank IC x 100 | 0.03 | 0.02 |
| IC t-stat | 0.68 | 0.52 |
| P&L t-stat, gross, unsmoothed | 1.97 | 2.02 |
| Sharpe, gross, best-net half-life | 0.40 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 | -0.76 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.54** | 0.01 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.65 | 0.54 | 0.01 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.11 | -0.03 | -0.03 | 0.05 | -0.02 | 0.05 | -0.21 | 0.01 | 0.11 | -0.02 | -0.01 | 0.01 | 0.01 | 0.03 | 0.09 | -1.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.54 | 0.65 | -5.91% | 6.36% | 50.5% |
| 2 | -3.10 | 0.25 | -3.40% | 3.43% | 27.2% |
| 5 | -2.21 | 0.29 | -2.41% | 2.48% | 19.7% |
| 10 | -1.69 | 0.34 | -1.81% | 1.93% | 15.3% |
| 20 | -1.29 | 0.36 | -1.37% | 1.50% | 11.9% |
| 40 | -0.97 | 0.39 | -1.02% | 1.19% | 9.4% |
| 60 | -0.80 | 0.40 | -0.87% | 1.05% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | -0.05 | -0.09 | -0.10 | -0.04 | -0.01 | -0.03 | -0.03 | 0.03 | 0.07 | 0.02 | 0.05 | -0.01 | -0.02 | -0.00 | -0.04 | -0.04 | -0.10 | -0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | 0.39 | -7.03 | 0.39 | -7.03 | -0.06 | -1.37 |
| 2013 | 0.02 | -0.37 | -8.95 | -0.37 | -8.95 | 0.13 | -1.41 |
| 2014 | 0.19 | 2.42 | -4.56 | 2.42 | -4.56 | 1.58 | 0.24 |
| 2015 | 0.19 | 0.72 | -5.57 | 0.72 | -5.57 | -1.16 | -2.54 |
| 2016 | -0.06 | 1.60 | -4.37 | 1.60 | -4.37 | -0.24 | -1.52 |
| 2017 | 0.20 | 1.65 | -5.82 | 1.65 | -5.82 | 1.59 | 0.10 |
| 2018 | -0.11 | -0.19 | -6.65 | -0.19 | -6.65 | 0.55 | -0.87 |
| 2019 | 0.04 | 0.00 | -6.65 | 0.00 | -6.65 | 0.93 | -0.23 |
| 2020 | -0.04 | 0.37 | -3.60 | 0.37 | -3.60 | 0.07 | -0.69 |
| 2021 | -0.14 | 0.13 | -5.73 | 0.13 | -5.73 | 1.00 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.74% against 0.70%).
- Against the market: long side 0.40% a year (Sharpe 0.24), short side 0.29% (Sharpe 0.17; positive = its names lagged the market); long share 58%. Raw: long 8.27%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.07% | 0.09 | 0.38 |
| mid | 36% | 0.25% | 0.34 | 0.33 |
| high | 53% | 0.37% | 0.72 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.055% | -7.9% | 837 |
| HP@2004-01-02 | HP | 0.052% | 7.5% | 2302 |
| BABY@2004-01-02 | NTUS | 0.037% | 5.3% | 1104 |
| CNQ@2004-01-02 | CNQ | 0.035% | 5.0% | 2480 |
| SPN@2004-01-02 | SPN | 0.034% | 4.9% | 1615 |
| MTRX@2004-01-02 | MTRX | 0.034% | 4.8% | 1720 |
| MEOH@2004-01-02 | MEOH | 0.031% | 4.4% | 1938 |
| HBHC@2004-01-02 | HWC | -0.030% | -4.4% | 2467 |
| OIS@2004-01-02 | OIS | 0.030% | 4.3% | 1891 |
| CLW@2008-12-17 | CLW | -0.029% | -4.1% | 1848 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00188 | 230.9% | -0.4344% | -6.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00138 | 120.1% | -0.1661% | -2.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00160 | 92.6% | -0.1486% | -2.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00137 | 108.0% | 0.1479% | 2.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00167 | -81.4% | -0.1355% | -2.0% | yes |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00185 | -71.8% | 0.1328% | 1.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00147 | 83.0% | 0.1223% | 1.8% |  |
| 2019-02-22 | DPLO@2014-10-10 | DPLO | 0.00212 | -56.4% | -0.1193% | -1.7% |  |
| 2015-07-27 | RJET@2004-05-27 | RJET | 0.00214 | -55.6% | -0.1193% | -1.7% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00150 | 72.7% | 0.1090% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.16 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **25,972**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
