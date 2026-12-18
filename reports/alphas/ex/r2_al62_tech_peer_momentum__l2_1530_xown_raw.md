# r2_al62_tech_peer_momentum__l2_1530_xown_raw

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day), all peers, the peers' returns minus the market (their industry moves kept), residual on own.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.00** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.04 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.87 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.94 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 13.3% |
| cost-model cost a year | 5.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.12% / -0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 1.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 1.12 |
| residual Sharpe after momentum and reversal | 1.04 | 1.16 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 1.06 |
| rank IC x 100 | 0.24 | 0.26 |
| IC t-stat | 1.87 | 1.85 |
| P&L t-stat, gross, unsmoothed | 3.31 | 3.76 |
| Sharpe, gross, best-net half-life | 0.90 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.00 | **1.04** | -0.01 | -0.03 | 0.00 |
| unsmoothed (h0) | 1.00 | 1.04 | -0.01 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | 0.10 | -0.02 | 0.05 | 0.01 | 0.24 | 0.04 | 0.16 | -0.01 | -0.18 | -0.16 | -0.19 | -0.19 | 0.14 | 0.11 | 0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.94 | 1.00 | -9.97% | 12.26% | 97.3% |
| 2 | -1.96 | 0.88 | -5.13% | 7.17% | 56.9% |
| 5 | -1.29 | 0.69 | -3.37% | 4.92% | 39.0% |
| 10 | -0.79 | 0.68 | -2.07% | 3.61% | 28.6% |
| 20 | -0.28 | 0.77 | -0.78% | 2.64% | 20.9% |
| 40 | 0.14 | 0.88 | 0.43% | 1.96% | 15.6% |
| 60 | 0.28 | 0.90 | 0.89% | 1.67% | 13.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.04 | -0.02 | 0.18 | 0.08 | -0.12 | -0.02 | -0.00 | 0.09 | 0.08 | -0.03 | -0.08 | -0.11 | -0.12 | -0.01 | -0.04 | 0.10 | 0.10 | -0.02 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.12 | 2.14 | -3.35 | 2.14 | -3.35 | 0.41 | -0.15 |
| 2013 | 0.45 | 2.48 | -4.17 | 2.48 | -4.17 | 2.14 | 1.25 |
| 2014 | 0.43 | 2.10 | -2.96 | 2.10 | -2.96 | 1.64 | 1.13 |
| 2015 | -0.84 | -0.69 | -5.88 | -0.69 | -5.88 | 0.77 | 0.26 |
| 2016 | -0.07 | 0.44 | -4.28 | 0.44 | -4.28 | -0.35 | -1.11 |
| 2017 | 0.90 | 2.24 | -3.34 | 2.24 | -3.34 | -0.04 | -0.85 |
| 2018 | -0.03 | 0.21 | -5.22 | 0.21 | -5.22 | 1.31 | 0.69 |
| 2019 | 0.67 | 1.92 | -2.94 | 1.92 | -2.94 | 1.30 | 0.57 |
| 2020 | 0.05 | 0.55 | -3.04 | 0.55 | -3.04 | 0.88 | 0.41 |
| 2021 | -0.24 | -0.38 | -5.02 | -0.38 | -5.02 | 1.19 | 0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.00

- Top 1% of name-days: 44% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 2.33% against 2.54%).
- Against the market: long side 2.60% a year (Sharpe 1.00), short side -0.06% (Sharpe -0.02; positive = its names lagged the market); long share 102%. Raw: long 10.48%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.39% | 1.16 | 0.25 |
| mid | 22% | 0.56% | 0.41 | 0.30 |
| high | 23% | 0.59% | 0.46 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.114% | 4.5% | 1911 |
| OSTK@2004-01-02 | OSTK | -0.098% | -3.8% | 1804 |
| FARO@2004-01-02 | FARO | 0.094% | 3.7% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.085% | -3.3% | 2517 |
| BE@2018-07-25 | BE | 0.081% | 3.2% | 547 |
| PAMT@2012-03-22 | HEAR | 0.077% | 3.0% | 567 |
| WDC@2004-01-02 | WDC | 0.069% | 2.7% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.068% | -2.7% | 695 |
| SGMO@2004-01-02 | SGMO | 0.065% | 2.6% | 1890 |
| RIMM@2004-01-02 | BB | -0.064% | -2.5% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00354 | 295.4% | 1.0448% | 4.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00147 | 281.1% | 0.4142% | 1.6% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | -0.00596 | 61.6% | -0.3670% | -1.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00367 | 91.1% | 0.3343% | 1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00258 | 121.7% | 0.3141% | 1.2% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.00417 | 73.9% | -0.3082% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00181 | 168.1% | -0.3039% | -1.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00286 | 103.9% | 0.2968% | 1.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00336 | 84.2% | -0.2826% | -1.1% |  |
| 2017-11-09 | SAGE@2014-07-18 | SAGE | 0.00518 | 54.2% | 0.2810% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.30 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **57,570**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
