# r2_an1_rc_quiet_signed

QUIET rating changes (Benzinga analyst items, UP +1 / DN -1; no non-analyst article on k-2 .. k before the item, no earnings article, max |z| of k-1, k-2 < 2): x = sign of the summed a per company and known session k, DECAY(x, k, 21) from row k (traded at the close of k); overlaps summed; gated z.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -86% / 13% / -11% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 2.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.89 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.21% / 0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.35 |
| residual Sharpe after momentum and reversal | 0.27 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.42 |
| rank IC x 100 | 0.08 | 0.09 |
| IC t-stat | 1.72 | 1.86 |
| P&L t-stat, gross, unsmoothed | 0.77 | 1.13 |
| Sharpe, gross, best-net half-life | 0.22 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.27** | 0.06 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.26 | 0.27 | 0.06 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.06 | -0.02 | 0.02 | 0.06 | -0.03 | 0.20 | -0.19 | 0.07 | -0.02 | -0.14 | -0.06 | -0.02 | -0.01 | 0.08 | 0.12 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.89 | 0.26 | -2.63% | 3.15% | 25.0% |
| 2 | -0.75 | 0.08 | -2.02% | 1.99% | 15.8% |
| 5 | -0.68 | 0.03 | -1.63% | 1.46% | 11.5% |
| 10 | -0.57 | 0.05 | -1.20% | 1.06% | 8.4% |
| 20 | -0.40 | 0.14 | -0.73% | 0.74% | 5.9% |
| 40 | -0.29 | 0.17 | -0.48% | 0.53% | 4.2% |
| 60 | -0.21 | 0.22 | -0.34% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.08 | 0.07 | 0.05 | 0.04 | 0.05 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.02 | 0.02 | 0.03 | 0.04 | 0.05 | 0.04 | 0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 1.18 | -0.16 | 1.18 | -0.16 | -0.43 | -0.75 |
| 2013 | 0.37 | 2.63 | 1.20 | 2.63 | 1.20 | 2.09 | 1.53 |
| 2014 | 0.13 | 0.60 | -0.80 | 0.60 | -0.80 | 0.82 | 0.32 |
| 2015 | 0.04 | 1.10 | -0.19 | 1.10 | -0.19 | 1.47 | 0.98 |
| 2016 | -0.03 | 0.29 | -0.93 | 0.29 | -0.93 | -1.91 | -2.32 |
| 2017 | 0.17 | 0.84 | -0.37 | 0.84 | -0.37 | 1.69 | 1.16 |
| 2018 | 0.13 | -0.47 | -1.81 | -0.47 | -1.81 | -0.55 | -1.03 |
| 2019 | -0.00 | -0.15 | -1.23 | -0.15 | -1.23 | 0.76 | 0.24 |
| 2020 | -0.09 | -1.42 | -2.21 | -1.42 | -2.21 | -1.26 | -1.60 |
| 2021 | 0.15 | -0.33 | -1.39 | -0.33 | -1.39 | 1.75 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: -86% of the gross P&L (13% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.94% against 0.77%).
- Against the market: long side 0.75% a year (Sharpe 0.30), short side 0.03% (Sharpe 0.01; positive = its names lagged the market); long share 96%. Raw: long 8.63%, short -7.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.18% | -0.12 | 0.15 |
| mid | 80% | 0.62% | 0.30 | 0.32 |
| high | 44% | 0.34% | 0.16 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RRC@2004-01-02 | RRC | -0.147% | -19.0% | 959 |
| APA@2004-01-02 | APA | -0.111% | -14.3% | 669 |
| X@2004-01-02 | X | -0.109% | -14.1% | 884 |
| CREE@2004-01-02 | WOLF | -0.101% | -13.1% | 664 |
| INFN@2007-06-07 | INFN | -0.101% | -13.1% | 478 |
| EOG@2004-01-02 | EOG | 0.100% | 13.0% | 893 |
| RUN@2015-08-05 | RUN | 0.099% | 12.8% | 251 |
| WLL@2004-01-02 | WLL | 0.098% | 12.6% | 698 |
| NOI@2004-01-02 | NOV | 0.097% | 12.6% | 780 |
| AMD@2004-01-02 | AMD | 0.094% | 12.1% | 293 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00376 | 199.7% | -0.7506% | -9.7% |  |
| 2020-03-19 | IMAX@2004-01-02 | IMAX | -0.01265 | 59.3% | -0.7499% | -9.7% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.01187 | -59.5% | -0.7068% | -9.2% |  |
| 2020-03-19 | NUS@2004-01-02 | NUS | -0.01148 | 57.4% | -0.6593% | -8.5% |  |
| 2020-03-09 | APA@2004-01-02 | APA | 0.01218 | -53.9% | -0.6562% | -8.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00498 | 130.4% | -0.6490% | -8.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00528 | 112.4% | 0.5930% | 7.7% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.01650 | 35.4% | -0.5843% | -7.6% |  |
| 2014-11-28 | LPI@2011-12-15 | LPI | -0.01697 | -33.5% | 0.5690% | 7.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00534 | 106.0% | 0.5660% | 7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.17 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **86,865**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
