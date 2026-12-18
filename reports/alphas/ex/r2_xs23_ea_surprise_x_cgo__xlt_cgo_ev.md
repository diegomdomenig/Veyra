# r2_xs23_ea_surprise_x_cgo__xlt_cgo_ev

Control: OW38's main score at the release alone, on the release names; decayed over 60 sessions from a+1, truncated at a+50 (decision 12).

Family XS, catalogue idea XS23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.05** |
| Sharpe, gross, unsmoothed | 1.01 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.04 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.06 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 18% / 35% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.96 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.76% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.76 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 1.01 | 0.76 |
| residual Sharpe after momentum and reversal | 1.04 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.74 |
| rank IC x 100 | 0.09 | 0.23 |
| IC t-stat | 1.49 | 2.99 |
| P&L t-stat, gross, unsmoothed | 2.96 | 2.26 |
| Sharpe, gross, best-net half-life | 1.04 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.47 |
| best-net half-life | 40 | 20 |
| style R² | 0.09 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.05 | **1.04** | 0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 1.01 | 0.97 | 0.04 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.04 | -0.10 | 0.05 | -0.03 | -0.19 | 0.08 | 0.03 | 0.00 | 0.10 | -0.17 | -0.07 | 0.03 | -0.01 | -0.02 | 0.09 | 0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 1.01 | 0.11% | 1.54% | 12.2% |
| 2 | 0.18 | 0.89 | 0.32% | 0.99% | 7.9% |
| 5 | 0.30 | 0.87 | 0.50% | 0.70% | 5.5% |
| 10 | 0.50 | 0.96 | 0.82% | 0.51% | 4.0% |
| 20 | 0.66 | 1.05 | 1.06% | 0.39% | 3.1% |
| 40 | 0.68 | 1.04 | 1.06% | 0.34% | 2.7% |
| 60 | 0.64 | 1.00 | 1.00% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.08 | 0.09 | 0.06 | 0.07 | 0.08 | 0.08 | 0.11 | 0.12 | 0.11 | 0.12 | 0.12 | 0.10 | 0.11 | 0.12 | 0.11 | 0.12 | 0.10 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 1.28 | 0.99 | 0.85 | 0.25 | 1.34 | 1.06 |
| 2013 | -0.05 | 0.43 | -0.05 | 0.16 | -1.15 | 0.57 | 0.15 |
| 2014 | 0.02 | 2.29 | 1.80 | 1.83 | 0.50 | 1.84 | 1.41 |
| 2015 | 0.28 | 1.45 | 0.98 | 1.38 | 0.21 | 1.37 | 0.95 |
| 2016 | -0.03 | 1.41 | 1.02 | 1.71 | 0.66 | 1.47 | 1.11 |
| 2017 | -0.04 | 0.71 | 0.28 | 0.16 | -0.89 | 0.59 | 0.20 |
| 2018 | 0.16 | 0.09 | -0.37 | 0.64 | -0.57 | -0.11 | -0.54 |
| 2019 | 0.12 | 1.12 | 0.72 | 0.16 | -0.90 | 1.30 | 0.92 |
| 2020 | 0.07 | 0.02 | -0.35 | 0.51 | -0.33 | -0.08 | -0.43 |
| 2021 | 0.38 | 1.93 | 1.61 | 2.33 | 1.66 | 2.12 | 1.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.05

- Top 1% of name-days: 28% of the gross P&L (18% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.63% against 1.69%).
- Against the market: long side 0.99% a year (Sharpe 0.68), short side 0.71% (Sharpe 0.41; positive = its names lagged the market); long share 58%. Raw: long 8.63%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.60% | 0.53 | 0.33 |
| mid | 32% | 0.54% | 0.51 | 0.32 |
| high | 32% | 0.55% | 0.58 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.088% | 5.2% | 1196 |
| GME@2004-01-02 | GME | 0.085% | 5.0% | 2048 |
| CLVS@2011-11-16 | CLVS | 0.083% | 4.9% | 1390 |
| SM@2004-01-02 | SM | 0.077% | 4.6% | 2145 |
| APOL@2004-01-02 |  | 0.070% | 4.1% | 1175 |
| KMX@2004-01-02 | KMX | 0.067% | 4.0% | 2397 |
| SGMS@2004-01-02 | SGMS | 0.062% | 3.6% | 2365 |
| ENPH@2012-03-30 | ENPH | -0.061% | -3.6% | 776 |
| NVAX@2004-01-02 | NVAX | 0.060% | 3.6% | 925 |
| CPS@2013-10-17 | CPS | 0.060% | 3.5% | 1236 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-11 | MOV@2004-01-02 | MOV | -0.10684 | -5.4% | 0.5766% | 3.4% |  |
| 2012-06-29 | BKS@2004-01-02 | BKS | 0.04763 | 7.9% | 0.3779% | 2.2% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00316 | 108.0% | 0.3417% | 2.0% |  |
| 2012-06-13 | MOV@2004-01-02 | MOV | -0.10604 | -3.2% | 0.3381% | 2.0% |  |
| 2012-06-19 | MOV@2004-01-02 | MOV | -0.08030 | 4.1% | -0.3305% | -2.0% |  |
| 2012-06-15 | MOV@2004-01-02 | MOV | -0.08997 | 3.6% | -0.3245% | -1.9% |  |
| 2012-06-21 | MOV@2004-01-02 | MOV | -0.07447 | -4.1% | 0.3080% | 1.8% |  |
| 2012-06-19 | PEGA@2004-01-02 | PEGA | -0.04838 | 6.3% | -0.3040% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00181 | 168.1% | -0.3040% | -1.8% |  |
| 2012-07-11 | CIEN@2004-01-02 | CIEN | 0.03852 | -7.9% | -0.3035% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.01

- Top 1% of name-days: 51% of the gross P&L (18% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.66% against 1.89%).
- Against the market: long side 1.43% a year (Sharpe 0.75), short side 0.46% (Sharpe 0.22; positive = its names lagged the market); long share 75%. Raw: long 9.07%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.57% | 0.46 | 0.32 |
| mid | 31% | 0.58% | 0.48 | 0.32 |
| high | 39% | 0.74% | 0.66 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.232% | 12.3% | 1577 |
| SM@2004-01-02 | SM | 0.131% | 6.9% | 1654 |
| NAV@2004-01-02 |  | 0.103% | 5.4% | 1835 |
| CLVS@2011-11-16 | CLVS | 0.089% | 4.7% | 1131 |
| KMX@2004-01-02 | KMX | 0.084% | 4.5% | 1905 |
| CLB@2004-01-02 | CLB | 0.080% | 4.2% | 1793 |
| CIEN@2004-01-02 | CIEN | 0.075% | 4.0% | 1908 |
| APOL@2004-01-02 |  | 0.070% | 3.7% | 883 |
| BCEI@2011-12-15 |  | -0.068% | -3.6% | 808 |
| ATI@2004-01-02 | ATI | -0.065% | -3.4% | 1743 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00746 | 134.8% | 1.0063% | 5.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00669 | 92.7% | 0.6204% | 3.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00401 | 146.0% | 0.5857% | 3.1% |  |
| 2012-06-11 | MOV@2004-01-02 | MOV | -0.10684 | -5.4% | 0.5766% | 3.1% |  |
| 2012-06-29 | BKS@2004-01-02 | BKS | 0.06471 | 7.9% | 0.5134% | 2.7% |  |
| 2012-07-10 | XRTX@2004-06-24 | XRTX | -0.06398 | -7.7% | 0.4921% | 2.6% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00863 | 52.1% | 0.4501% | 2.4% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | -0.07055 | 5.7% | -0.4017% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00237 | 168.1% | -0.3981% | -2.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00508 | 67.9% | 0.3450% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.03 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **59,194**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
