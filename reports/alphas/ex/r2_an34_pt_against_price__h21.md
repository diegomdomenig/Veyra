# r2_an34_pt_against_price__h21

As main, DECAY over 21 sessions.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.02** |
| Sharpe, gross, unsmoothed | -0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.07 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1767% / 13% / 1007% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.52 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 0.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.06 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.62% / -2.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.14.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.02 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.02 | 0.35 |
| residual Sharpe after momentum and reversal | -0.07 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.40 |
| rank IC x 100 | 0.03 | 0.04 |
| IC t-stat | 0.52 | 0.63 |
| P&L t-stat, gross, unsmoothed | -0.06 | 1.08 |
| Sharpe, gross, best-net half-life | -0.13 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.25 | 0.17 |
| best-net half-life | 60 | 0 |
| style R² | 0.03 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.02 | **-0.07** | 0.11 | 0.03 | 0.01 |
| unsmoothed (h0) | -0.02 | -0.07 | 0.11 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.05 | 0.01 | 0.02 | -0.06 | 0.06 | -0.04 | 0.05 | -0.01 | -0.05 | -0.01 | -0.01 | -0.08 | 0.03 | 0.03 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | -0.02 | -2.01% | 1.80% | 14.2% |
| 2 | -0.26 | -0.05 | -1.56% | 1.14% | 9.1% |
| 5 | -0.25 | -0.08 | -1.37% | 0.82% | 6.5% |
| 10 | -0.30 | -0.15 | -1.50% | 0.61% | 4.8% |
| 20 | -0.31 | -0.18 | -1.41% | 0.47% | 3.7% |
| 40 | -0.26 | -0.14 | -1.28% | 0.41% | 3.2% |
| 60 | -0.25 | -0.13 | -1.18% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.01 | -0.00 | 0.01 | 0.01 | -0.01 | 0.05 | 0.09 | 0.10 | 0.02 | 0.09 | 0.09 | 0.12 | 0.14 | 0.17 | 0.07 | 0.10 | 0.04 | 0.11 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | -0.66 | -0.89 | -0.66 | -0.89 | -0.30 | -0.43 |
| 2013 | 0.09 | 0.86 | 0.33 | 0.86 | 0.33 | -0.49 | -0.69 |
| 2014 | 0.26 | 0.82 | 0.54 | 0.82 | 0.54 | 0.81 | 0.62 |
| 2015 | 0.31 | -0.09 | -0.38 | -0.09 | -0.38 | -1.51 | -1.58 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | -0.32 | -1.45 | -1.64 | -1.45 | -1.64 | -0.96 | -1.05 |
| 2019 | 0.03 | -0.92 | -1.41 | -0.92 | -1.41 | 0.17 | 0.01 |
| 2020 | 0.05 | 1.16 | 0.66 | 1.16 | 0.66 | 1.05 | 0.86 |
| 2021 | -0.04 | -0.70 | -1.04 | -0.70 | -1.04 | 1.83 | 1.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.02

- Top 1% of name-days: 1767% of the gross P&L (13% of the absolute contributions); top 10 names: 1007%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.56% against -0.12%).
- Against the market: long side -1.84% a year (Sharpe -0.34), short side 1.70% (Sharpe 0.38; positive = its names lagged the market); long share 1347%. Raw: long 2.94%, short -3.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 533% | -0.63% | -0.20 | 0.06 |
| mid | -1017% | 1.19% | 0.30 | 0.11 |
| high | 584% | -0.69% | -0.15 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.749% | 637.6% | 91 |
| VIR@2019-10-11 | VIR | -0.403% | 342.5% | 80 |
| ALLK@2018-07-19 | ALLK | -0.380% | 323.7% | 13 |
| HAQ.U@2005-07-29 | ALT | -0.376% | 319.9% | 31 |
| RHAT@2004-01-02 | RHT | 0.349% | -297.1% | 93 |
| CHGO@2004-01-02 | BJRI | 0.346% | -294.1% | 58 |
| NTNX@2016-09-30 | NTNX | 0.333% | -283.4% | 172 |
| IPOA@2017-09-29 | SPCE | 0.328% | -279.3% | 16 |
| MOS@2004-10-25 | MOS | -0.327% | 278.5% | 125 |
| ARCT@2017-11-16 | ARCT | -0.304% | 258.7% | 16 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-08 | AVII@2004-01-02 | SRPT | 0.10079 | -51.3% | -5.1700% | 440.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.05592 | -89.9% | -5.0250% | 428.1% | yes |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.09342 | -38.1% | -3.5547% | 302.8% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.08804 | 35.6% | -3.1386% | 267.4% |  |
| 2021-01-11 | AVII@2004-01-02 | SRPT | -0.25767 | 9.1% | -2.3391% | 199.3% |  |
| 2021-04-07 | FGEN@2014-11-14 | FGEN | 0.05423 | -43.0% | -2.3327% | 198.7% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | -0.06096 | -34.0% | 2.0734% | -176.6% |  |
| 2020-03-26 | TLRY@2018-07-19 | TLRY | -0.03519 | 56.7% | -1.9968% | 170.1% |  |
| 2021-01-19 | ARCT@2017-11-16 | ARCT | 0.13524 | 14.7% | 1.9848% | -169.1% |  |
| 2014-10-28 | SYRG@2011-07-27 | SYRG | -0.12903 | 14.8% | -1.9046% | 162.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.04 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **91,933**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
