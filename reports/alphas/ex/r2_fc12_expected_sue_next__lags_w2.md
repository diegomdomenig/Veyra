# r2_fc12_expected_sue_next__lags_w2

The lag terms only, 0.20 sue[1] + 0.10 sue[2] - 0.25 sue[3], on the main's book: in the pre-release window: from w sessions before the expected next release (t_R of the same fiscal quarter a year earlier + 364 days) until the release, at most 10 sessions after the expected date; sessions with at least 50 such names, w = 2.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.26 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.31 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 27% / -22% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 2.50 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 1.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.74 |
| Sharpe, net of the cost model ($100M) | -2.58 |
| annual return, net of 5 bps | -1.34% |
| daily turnover | 16.7% |
| cost-model cost a year | 8.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.15 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.27 | 0.13 |
| residual Sharpe after momentum and reversal | 0.26 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.15 |
| rank IC x 100 | 0.18 | 0.13 |
| IC t-stat | 2.50 | 1.58 |
| P&L t-stat, gross, unsmoothed | 0.99 | 0.49 |
| Sharpe, gross, best-net half-life | 0.30 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.61 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.30 | **0.26** | 0.07 | 0.00 | 0.01 |
| unsmoothed (h0) | 0.27 | 0.23 | 0.06 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | -0.04 | 0.02 | -0.02 | -0.03 | 0.10 | -0.00 | 0.00 | 0.09 | 0.00 | -0.03 | 0.01 | -0.01 | 0.03 | 0.02 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.27 | -2.84% | 3.90% | 31.0% |
| 2 | -0.47 | 0.30 | -1.34% | 2.11% | 16.7% |
| 5 | -0.50 | 0.30 | -1.10% | 1.63% | 13.0% |
| 10 | -0.57 | 0.21 | -1.22% | 1.52% | 12.0% |
| 20 | -0.67 | 0.01 | -1.34% | 1.12% | 8.9% |
| 40 | -0.88 | -0.45 | -1.47% | 0.46% | 3.7% |
| 60 | -0.75 | -0.36 | -1.31% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.09 | 0.09 | 0.08 | 0.04 | -0.02 | 0.01 | 0.05 | 0.01 | 0.02 | -0.04 | 0.02 | -0.01 | 0.06 | 0.08 | 0.06 | -0.03 | -0.00 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 1.38 | 0.67 | 1.69 | 0.67 | 1.38 | 0.67 |
| 2013 | 0.12 | 1.06 | 0.33 | 0.21 | -0.65 | 1.06 | 0.33 |
| 2014 | 0.10 | 1.24 | 0.26 | 0.84 | -0.54 | 1.24 | 0.26 |
| 2015 | 0.23 | 0.34 | -0.48 | 0.14 | -0.70 | 0.34 | -0.48 |
| 2016 | -0.11 | 0.68 | -0.22 | 0.58 | -0.46 | 0.68 | -0.22 |
| 2017 | 0.73 | 1.15 | 0.18 | 0.56 | -0.43 | 1.15 | 0.18 |
| 2018 | -0.02 | -0.10 | -0.79 | 0.12 | -1.08 | -0.10 | -0.79 |
| 2019 | -0.01 | 0.68 | -0.14 | -0.11 | -0.86 | 0.68 | -0.14 |
| 2020 | 0.06 | -1.37 | -1.97 | -0.03 | -0.79 | -1.37 | -1.97 |
| 2021 | 0.29 | -0.85 | -1.77 | -0.28 | -1.27 | -0.85 | -1.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.30

- Top 1% of name-days: 11% of the gross P&L (27% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.88% against 0.87%).
- Against the market: long side 0.46% a year (Sharpe 0.18), short side 0.41% (Sharpe 0.17; positive = its names lagged the market); long share 53%. Raw: long 4.03%, short -3.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 112% | 0.97% | 0.55 | 0.13 |
| mid | 26% | 0.22% | 0.14 | 0.13 |
| high | -38% | -0.33% | -0.18 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.224% | 25.8% | 22 |
| LTD@2004-01-02 | LB | -0.188% | -21.7% | 109 |
| ARO@2004-01-02 | ARO | 0.187% | 21.6% | 12 |
| ANF@2004-01-02 | ANF | -0.185% | -21.3% | 70 |
| ASPS@2009-08-10 | ASPS | -0.179% | -20.7% | 486 |
| UVV@2004-01-02 | UVV | 0.162% | 18.6% | 353 |
| HIBB@2004-01-02 | HIBB | 0.128% | 14.7% | 47 |
| DKS@2004-01-02 | DKS | -0.125% | -14.4% | 58 |
| FL@2004-01-02 | FL | -0.112% | -13.0% | 101 |
| RRC@2004-01-02 | RRC | -0.105% | -12.1% | 448 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-21 | LTD@2004-01-02 | LB | -0.08523 | 18.2% | -1.5553% | -18.0% |  |
| 2018-05-24 | UVV@2004-01-02 | UVV | 0.04436 | 29.7% | 1.3184% | 15.2% |  |
| 2018-05-31 | GES@2004-01-02 | GES | -0.06414 | -19.4% | 1.2469% | 14.4% |  |
| 2013-08-22 | ANF@2004-01-02 | ANF | 0.06216 | -17.7% | -1.0984% | -12.7% |  |
| 2013-08-23 | ARO@2004-01-02 | ARO | -0.04861 | -20.2% | 0.9828% | 11.4% |  |
| 2020-05-26 | LTD@2004-01-02 | LB | -0.08447 | 10.6% | -0.8962% | -10.4% |  |
| 2020-08-26 | DKS@2004-01-02 | DKS | -0.05337 | 15.7% | -0.8370% | -9.7% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.01286 | -64.0% | -0.8229% | -9.5% |  |
| 2020-09-02 | GES@2004-01-02 | GES | 0.06067 | 11.6% | 0.7022% | 8.1% |  |
| 2020-05-27 | JWN@2004-01-02 | JWN | 0.04025 | 16.8% | 0.6776% | 7.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -113% of the gross P&L (18% of the absolute contributions); top 10 names: -87%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.31% against 1.15%).
- Against the market: long side 0.24% a year (Sharpe 0.07), short side 0.92% (Sharpe 0.27; positive = its names lagged the market); long share 20%. Raw: long 3.62%, short -2.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 103% | 1.19% | 0.40 | 0.11 |
| mid | -40% | -0.46% | -0.19 | 0.11 |
| high | 37% | 0.42% | 0.18 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.366% | -31.9% | 98 |
| ASPS@2009-08-10 | ASPS | -0.283% | -24.6% | 123 |
| NVAX@2004-01-02 | NVAX | -0.213% | -18.6% | 36 |
| DXPE@2004-01-02 | DXPE | 0.195% | 16.9% | 85 |
| OMER@2009-10-08 | OMER | 0.177% | 15.4% | 63 |
| DKS@2004-01-02 | DKS | -0.173% | -15.0% | 15 |
| PBYI@2012-10-19 | PBYI | -0.172% | -15.0% | 75 |
| TDSC@2004-01-02 | DDD | -0.168% | -14.6% | 125 |
| ZLTQ@2011-10-19 | ZLTQ | 0.166% | 14.5% | 59 |
| MYGN@2004-01-02 | MYGN | -0.166% | -14.4% | 108 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.05631 | -64.0% | -3.6047% | -31.4% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.02903 | 62.5% | -1.8150% | -15.8% |  |
| 2020-05-21 | LTD@2004-01-02 | LB | -0.07940 | 18.2% | -1.4490% | -12.6% |  |
| 2018-05-24 | UVV@2004-01-02 | UVV | 0.04436 | 29.7% | 1.3184% | 11.5% |  |
| 2016-03-01 | ASPS@2009-08-10 | ASPS | 0.04565 | -28.4% | -1.2965% | -11.3% |  |
| 2016-08-10 | DXPE@2004-01-02 | DXPE | 0.02111 | 58.3% | 1.2298% | 10.7% |  |
| 2015-08-11 | ICUI@2004-01-02 | ICUI | -0.06416 | 18.2% | -1.1700% | -10.2% |  |
| 2019-03-01 | PBYI@2012-10-19 | PBYI | -0.02595 | 40.0% | -1.0375% | -9.0% |  |
| 2019-08-09 | NKTR@2004-01-02 | NKTR | -0.03519 | -29.3% | 1.0294% | 9.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01164 | 87.7% | -1.0213% | -8.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.01 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **62,218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
