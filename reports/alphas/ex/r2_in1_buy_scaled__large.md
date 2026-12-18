# r2_in1_buy_scaled__large

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; size LB, decayed over 40 sessions, traded in the more liquid half of the universe only (63-session dollar volume through t-1).

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.12 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 652% / 20% / 148% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.76 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.43 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 4.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.25% / 0.25% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.33 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.09 | 0.29 |
| residual Sharpe after momentum and reversal | 0.11 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.35 |
| rank IC x 100 | -0.10 | -0.20 |
| IC t-stat | -0.76 | -1.30 |
| P&L t-stat, gross, unsmoothed | 0.28 | 0.95 |
| Sharpe, gross, best-net half-life | 0.01 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | 0.03 |
| best-net half-life | 10 | 10 |
| style R² | 0.27 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **0.11** | -0.16 | 0.08 | 0.13 |
| unsmoothed (h0) | 0.09 | 0.11 | -0.16 | 0.08 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.17 | -0.14 | -0.09 | 0.05 | 0.03 | -0.39 | -0.14 | -0.25 | -0.08 | 0.24 | 0.24 | 0.26 | 0.28 | -0.16 | 0.27 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.60 | 0.09 | -1.26% | 1.19% | 9.5% |
| 2 | -0.47 | 0.06 | -0.96% | 0.83% | 6.6% |
| 5 | -0.39 | 0.06 | -0.81% | 0.68% | 5.4% |
| 10 | -0.39 | 0.01 | -0.78% | 0.56% | 4.5% |
| 20 | -0.43 | -0.08 | -0.87% | 0.45% | 3.6% |
| 40 | -0.47 | -0.16 | -0.94% | 0.37% | 2.9% |
| 60 | -0.47 | -0.18 | -0.94% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.10 | -0.09 | -0.09 | -0.09 | -0.10 | -0.07 | -0.09 | -0.09 | -0.08 | -0.11 | -0.11 | -0.09 | -0.10 | -0.10 | -0.12 | -0.15 | -0.16 | -0.19 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | -0.58 | -1.26 | -0.58 | -1.26 | -1.02 | -1.49 |
| 2013 | 0.52 | 1.31 | 0.52 | 1.31 | 0.52 | 0.75 | 0.29 |
| 2014 | -0.47 | -0.45 | -1.27 | -0.45 | -1.27 | 0.08 | -0.39 |
| 2015 | 0.01 | -1.14 | -1.84 | -1.14 | -1.84 | -0.77 | -1.19 |
| 2016 | 0.48 | 2.34 | 1.62 | 2.34 | 1.62 | 2.34 | 1.89 |
| 2017 | -0.44 | 0.20 | -0.55 | 0.20 | -0.55 | 0.68 | 0.23 |
| 2018 | 0.11 | 0.15 | -0.64 | 0.15 | -0.64 | -0.78 | -1.21 |
| 2019 | -0.33 | -0.47 | -1.17 | -0.47 | -1.17 | -0.33 | -0.72 |
| 2020 | -0.64 | -0.93 | -1.43 | -0.93 | -1.43 | -0.75 | -1.05 |
| 2021 | -0.25 | 1.01 | 0.36 | 1.01 | 0.36 | 0.47 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: 652% of the gross P&L (20% of the absolute contributions); top 10 names: 148%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.24% against 0.19%).
- Against the market: long side -0.50% a year (Sharpe -0.18), short side 0.66% (Sharpe 0.34; positive = its names lagged the market); long share -300%. Raw: long 7.39%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 299% | 0.56% | 0.39 | 0.32 |
| high | -199% | -0.37% | -0.23 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.177% | 94.9% | 2517 |
| MNK@2013-07-01 | MNK | -0.110% | -59.1% | 1284 |
| NVAX@2004-01-02 | NVAX | 0.102% | 55.1% | 906 |
| MELI@2007-08-10 | MELI | 0.094% | 50.8% | 2517 |
| CLR@2007-05-15 | CLR | 0.093% | 50.1% | 2517 |
| AMC@2013-12-18 | AMC | -0.088% | -47.2% | 559 |
| PAH@2014-01-23 | ESI | -0.086% | -46.2% | 553 |
| FAST@2004-01-02 | FAST | 0.085% | 45.6% | 2517 |
| ADS@2004-01-02 | ADS | 0.083% | 44.8% | 2517 |
| SM@2004-01-02 | SM | -0.077% | -41.2% | 2281 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00596 | 199.7% | 1.1900% | 64.0% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00820 | -64.0% | -0.5246% | -28.2% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00790 | 62.1% | 0.4905% | 26.4% |  |
| 2021-10-28 | LC@2014-12-11 | LC | 0.01399 | 33.0% | 0.4625% | 24.9% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00678 | -55.8% | -0.3780% | -20.3% |  |
| 2020-11-09 | CCL@2004-01-02 | CCL | 0.00898 | 39.3% | 0.3529% | 19.0% |  |
| 2021-05-04 | MAXR@2017-10-10 | MAXR | 0.01289 | -25.9% | -0.3334% | -17.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00104 | 295.4% | -0.3068% | -16.5% |  |
| 2020-11-06 | MAXR@2017-10-10 | MAXR | 0.01192 | -24.5% | -0.2924% | -15.7% |  |
| 2014-11-07 | KMRT@2004-01-02 | SHLD | 0.00913 | 31.0% | 0.2834% | 15.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.12 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **13,624**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
