# r2_fq83_knn_peer_value_gap__big

The main score in the 1,000 largest names by previous-close market cap only.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.32** |
| Sharpe, gross, unsmoothed | -0.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.18 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.31 / -0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -36% / 11% / 70% |
| rank IC (1 session ahead), mean | -0.0029 |
| IC information ratio, annualised | -1.05 |
| IC t-stat (Newey-West, 10 lags) | -3.02 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0065 / -3.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.92 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -1.68% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -1.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.32 | -0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.32 | -0.22 |
| residual Sharpe after momentum and reversal | -0.18 | -0.25 |
| Sharpe, gross, returns clipped at ±30% | -0.31 | -0.21 |
| rank IC x 100 | -0.29 | -0.26 |
| IC t-stat | -3.02 | -2.65 |
| P&L t-stat, gross, unsmoothed | -0.92 | -0.67 |
| Sharpe, gross, best-net half-life | -0.38 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.42 |
| best-net half-life | 60 | 2 |
| style R² | 0.65 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.32 | **-0.18** | -0.51 | 0.07 | 0.49 |
| unsmoothed (h0) | -0.32 | -0.18 | -0.51 | 0.07 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.06 | -0.31 | -0.01 | 0.04 | -0.00 | -0.65 | 0.04 | -0.52 | -0.01 | 0.40 | 0.39 | 0.42 | 0.39 | -0.36 | 0.65 | -0.79 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | -0.32 | -2.08% | 0.78% | 6.2% |
| 2 | -0.57 | -0.36 | -1.88% | 0.43% | 3.4% |
| 5 | -0.58 | -0.40 | -1.90% | 0.34% | 2.7% |
| 10 | -0.59 | -0.42 | -1.91% | 0.30% | 2.4% |
| 20 | -0.58 | -0.42 | -1.87% | 0.27% | 2.1% |
| 40 | -0.56 | -0.40 | -1.77% | 0.25% | 2.0% |
| 60 | -0.54 | -0.38 | -1.68% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.29 | -0.29 | -0.30 | -0.31 | -0.31 | -0.29 | -0.31 | -0.32 | -0.32 | -0.31 | -0.31 | -0.33 | -0.34 | -0.33 | -0.33 | -0.33 | -0.32 | -0.33 | -0.33 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.23 | -0.63 | -0.23 | -0.63 | -0.51 | -0.70 |
| 2013 | 0.29 | 1.83 | 1.34 | 1.83 | 1.34 | 2.19 | 1.95 |
| 2014 | -0.03 | -0.70 | -1.12 | -0.70 | -1.12 | -0.77 | -0.99 |
| 2015 | -0.88 | -1.18 | -1.52 | -1.18 | -1.52 | -1.13 | -1.32 |
| 2016 | 0.18 | 1.78 | 1.38 | 1.78 | 1.38 | 1.55 | 1.37 |
| 2017 | -0.34 | -0.85 | -1.30 | -0.85 | -1.30 | -1.10 | -1.32 |
| 2018 | -0.58 | -1.62 | -1.97 | -1.62 | -1.97 | -1.83 | -2.02 |
| 2019 | -0.60 | -0.55 | -0.83 | -0.55 | -0.83 | -0.81 | -0.95 |
| 2020 | -0.74 | -1.49 | -1.70 | -1.49 | -1.70 | -1.48 | -1.60 |
| 2021 | -0.06 | 0.90 | 0.66 | 0.90 | 0.66 | 0.73 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.32

- Top 1% of name-days: -36% of the gross P&L (11% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe -0.31 (return a year -1.01% against -1.06%).
- Against the market: long side 0.36% a year (Sharpe 0.15), short side -1.41% (Sharpe -0.38; positive = its names lagged the market); long share -34%. Raw: long 8.24%, short -9.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | -0.13% | -0.35 | 0.04 |
| mid | 45% | -0.48% | -0.34 | 0.34 |
| high | 42% | -0.45% | -0.18 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.192% | 18.2% | 2477 |
| CVNA@2017-04-28 | CVNA | -0.119% | 11.3% | 883 |
| POOL@2004-01-02 | POOL | -0.115% | 10.9% | 2304 |
| LULU@2007-07-30 | LULU | -0.111% | 10.5% | 2517 |
| DPZ@2004-07-13 | DPZ | -0.110% | 10.4% | 2475 |
| UBNT@2011-10-14 | UI | -0.098% | 9.3% | 2015 |
| ERTS@2004-01-02 | EA | 0.094% | -8.9% | 2517 |
| IDXX@2004-01-02 | IDXX | -0.091% | 8.6% | 2517 |
| ADS@2004-01-02 | ADS | -0.091% | 8.6% | 2247 |
| TER@2004-01-02 | TER | 0.091% | -8.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00436 | 99.8% | -0.4354% | 4.1% |  |
| 2016-05-16 | ANAC@2010-11-24 | ANAC | -0.00453 | 57.2% | -0.2589% | 2.5% |  |
| 2020-03-24 | CVNA@2017-04-28 | CVNA | -0.00495 | 43.0% | -0.2130% | 2.0% |  |
| 2012-08-08 | DF@2004-01-02 | DF | 0.00517 | 40.6% | 0.2099% | -2.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00298 | 67.9% | -0.2020% | 1.9% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | 0.00471 | 42.1% | 0.1981% | -1.9% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | -0.00311 | 61.9% | -0.1927% | 1.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00300 | -60.0% | 0.1802% | -1.7% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | 0.00464 | 38.3% | 0.1776% | -1.7% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00361 | -48.7% | -0.1759% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | -0.31 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **80,740**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
