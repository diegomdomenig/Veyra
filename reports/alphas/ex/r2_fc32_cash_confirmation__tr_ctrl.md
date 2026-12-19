# r2_fc32_cash_confirmation__tr_ctrl

Control for __tr: e = clip(eps_sue, +-3) / 3 held 60 sessions from the release, not scaled at the 10-Q (plain earnings drift).

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -187% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.28 |
| IC t-stat (Newey-West, 10 lags) | 6.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0064 / 7.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.32 |
| residual Sharpe after momentum and reversal | 0.21 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.35 |
| rank IC x 100 | 0.57 | 0.67 |
| IC t-stat | 6.85 | 6.60 |
| P&L t-stat, gross, unsmoothed | 1.35 | 0.98 |
| Sharpe, gross, best-net half-life | 0.14 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.21 |
| best-net half-life | 60 | 0 |
| style R² | 0.52 | 0.64 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.21** | 0.27 | -0.00 | 0.50 |
| unsmoothed (h0) | 0.41 | 0.21 | 0.27 | -0.00 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.20 | -0.02 | 0.02 | -0.01 | -0.06 | 0.61 | -0.01 | 0.21 | 0.21 | -0.23 | -0.27 | 0.03 | -0.13 | 0.32 | 0.52 | -0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.41 | -0.46% | 0.92% | 7.3% |
| 2 | -0.37 | 0.15 | -0.64% | 0.64% | 5.1% |
| 5 | -0.39 | 0.05 | -0.67% | 0.51% | 4.1% |
| 10 | -0.36 | 0.03 | -0.63% | 0.44% | 3.5% |
| 20 | -0.29 | 0.06 | -0.52% | 0.38% | 3.0% |
| 40 | -0.22 | 0.11 | -0.39% | 0.34% | 2.7% |
| 60 | -0.17 | 0.14 | -0.31% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.50 | 0.47 | 0.45 | 0.42 | 0.42 | 0.41 | 0.41 | 0.40 | 0.38 | 0.38 | 0.38 | 0.38 | 0.36 | 0.36 | 0.35 | 0.35 | 0.34 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 1.62 | 0.72 | 1.62 | 0.72 | 0.68 | 0.33 |
| 2013 | 0.56 | 0.30 | -0.81 | 0.30 | -0.81 | -1.02 | -1.50 |
| 2014 | 0.58 | 0.80 | -0.42 | 0.80 | -0.42 | 1.11 | 0.58 |
| 2015 | 1.30 | 1.97 | 1.25 | 1.97 | 1.25 | 1.40 | 1.08 |
| 2016 | 0.53 | -0.26 | -1.05 | -0.26 | -1.05 | -0.84 | -1.14 |
| 2017 | 1.18 | 2.59 | 1.70 | 2.59 | 1.70 | 0.39 | 0.04 |
| 2018 | 0.17 | -0.38 | -1.39 | -0.38 | -1.39 | -0.47 | -0.85 |
| 2019 | -0.25 | -1.36 | -2.16 | -1.36 | -2.16 | -1.34 | -1.71 |
| 2020 | 0.05 | -1.05 | -1.41 | -1.05 | -1.41 | -0.38 | -0.60 |
| 2021 | 0.83 | 2.15 | 1.51 | 2.15 | 1.51 | 1.86 | 1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: -187% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.71% against 0.71%).
- Against the market: long side 0.98% a year (Sharpe 0.89), short side -0.28% (Sharpe -0.28; positive = its names lagged the market); long share 140%. Raw: long 8.86%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.34% | 0.44 | 0.31 |
| mid | 14% | 0.10% | 0.12 | 0.33 |
| high | 38% | 0.27% | 0.29 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.063% | -8.9% | 882 |
| W@2014-10-02 | W | -0.039% | -5.5% | 1413 |
| AA@2016-11-01 | AA | 0.034% | 4.8% | 890 |
| WTW@2004-01-02 | WW | 0.032% | 4.6% | 2189 |
| AMC@2013-12-18 | AMC | 0.032% | 4.5% | 1304 |
| UNFI@2004-01-02 | UNFI | 0.030% | 4.2% | 1057 |
| MSTR@2004-01-02 | MSTR | -0.029% | -4.1% | 2321 |
| ATW@2004-01-02 |  | -0.029% | -4.1% | 1376 |
| GPRO@2014-06-26 | GPRO | -0.028% | -4.0% | 1157 |
| OSTK@2004-01-02 | OSTK | 0.028% | 4.0% | 1839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00138 | 199.7% | 0.2765% | 3.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00066 | 295.4% | -0.1936% | -2.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00095 | 193.5% | 0.1848% | 2.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00147 | 92.5% | 0.1364% | 1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00087 | 151.2% | -0.1319% | -1.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00137 | 95.2% | 0.1302% | 1.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00156 | 83.0% | -0.1295% | -1.8% |  |
| 2012-02-02 | GMCR@2004-01-02 | GMCR | 0.00532 | 23.8% | 0.1268% | 1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1226% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00043 | 281.1% | 0.1200% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.47 | 0.77 |

## Trials

Trials in this window, every evaluation counted: **78,913**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
