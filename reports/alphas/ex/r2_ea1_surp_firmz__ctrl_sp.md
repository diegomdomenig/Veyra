# r2_ea1_surp_firmz__ctrl_sp

EA1 control: the price-scaled consensus surprise (no firm scaling; old dx_ea_cons_surprise), clipped at +-10%, linear decay over 42 sessions.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2431% / 15% / 7% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 2.86 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.11 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | -0.67% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / -0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.03 | 0.35 |
| residual Sharpe after momentum and reversal | 0.01 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | 0.30 |
| rank IC x 100 | 0.20 | 0.21 |
| IC t-stat | 2.86 | 2.79 |
| P&L t-stat, gross, unsmoothed | 0.08 | 0.98 |
| Sharpe, gross, best-net half-life | -0.03 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.00 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.03 | **0.01** | 0.09 | -0.04 | 0.05 |
| unsmoothed (h0) | 0.03 | 0.01 | 0.09 | -0.04 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | -0.19 | 0.01 | 0.02 | -0.04 | 0.26 | 0.05 | -0.07 | 0.18 | -0.08 | -0.05 | 0.11 | 0.05 | 0.02 | 0.18 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | 0.03 | -2.05% | 1.86% | 14.8% |
| 2 | -1.11 | -0.26 | -1.90% | 1.23% | 9.7% |
| 5 | -1.07 | -0.38 | -1.69% | 0.85% | 6.7% |
| 10 | -0.90 | -0.36 | -1.40% | 0.61% | 4.8% |
| 20 | -0.69 | -0.25 | -1.11% | 0.47% | 3.8% |
| 40 | -0.48 | -0.10 | -0.81% | 0.40% | 3.2% |
| 60 | -0.39 | -0.03 | -0.67% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.15 | 0.16 | 0.13 | 0.12 | 0.13 | 0.14 | 0.13 | 0.14 | 0.15 | 0.17 | 0.16 | 0.13 | 0.11 | 0.12 | 0.12 | 0.11 | 0.09 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | -1.18 | -1.67 | -1.18 | -1.67 | -1.53 | -1.77 |
| 2013 | 0.32 | 3.00 | 1.24 | 3.00 | 1.24 | 0.80 | 0.23 |
| 2014 | 0.27 | 0.33 | -1.43 | 0.33 | -1.43 | 0.86 | 0.39 |
| 2015 | 0.67 | 2.23 | 0.92 | 2.23 | 0.92 | 1.12 | 0.72 |
| 2016 | 0.09 | -0.70 | -2.13 | -0.70 | -2.13 | -2.06 | -2.45 |
| 2017 | 0.26 | 0.17 | -1.41 | 0.17 | -1.41 | 0.51 | 0.08 |
| 2018 | 0.11 | -1.01 | -2.52 | -1.01 | -2.52 | -0.40 | -0.84 |
| 2019 | -0.42 | -2.92 | -4.34 | -2.92 | -4.34 | -2.34 | -2.80 |
| 2020 | -0.06 | -1.85 | -2.82 | -1.85 | -2.82 | -0.63 | -0.96 |
| 2021 | 0.84 | 2.68 | 1.82 | 2.68 | 1.82 | 2.54 | 2.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.03

- Top 1% of name-days: -2431% of the gross P&L (15% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.07% against 0.05%).
- Against the market: long side 0.99% a year (Sharpe 0.57), short side -0.95% (Sharpe -0.52; positive = its names lagged the market); long share 2461%. Raw: long 8.67%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -934% | -0.51% | -0.46 | 0.34 |
| mid | 163% | 0.09% | 0.08 | 0.32 |
| high | 871% | 0.47% | 0.41 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.242% | 444.2% | 1420 |
| NAV@2004-01-02 |  | -0.133% | -245.1% | 1550 |
| AVII@2004-01-02 | SRPT | 0.093% | 170.5% | 1513 |
| PEGA@2004-01-02 | PEGA | -0.067% | -123.9% | 1490 |
| ADM@2004-01-02 | ADM | -0.066% | -121.7% | 1529 |
| TITN@2007-12-06 | TITN | -0.058% | -107.4% | 646 |
| BBBY@2004-01-02 | BBBY | -0.058% | -106.9% | 1478 |
| AZZ@2004-01-02 | AZZ | -0.058% | -106.0% | 1434 |
| MOV@2004-01-02 | MOV | 0.056% | 101.9% | 1569 |
| RAD@2004-01-02 | RAD | 0.055% | 101.9% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09689 | 17.6% | -1.7079% | -314.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00520 | 199.7% | 1.0393% | 191.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00725 | 134.8% | 0.9772% | 179.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00806 | 92.7% | 0.7476% | 137.5% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13879 | -4.0% | -0.5592% | -102.8% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03500 | -15.2% | 0.5312% | 97.7% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05283 | 7.6% | -0.4024% | -74.0% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05487 | 7.3% | -0.4021% | -73.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00586 | 67.9% | 0.3976% | 73.1% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03614 | 11.0% | -0.3973% | -73.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.23 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **12,700**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
