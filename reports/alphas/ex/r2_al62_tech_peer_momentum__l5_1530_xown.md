# r2_al62_tech_peer_momentum__l5_1530_xown

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 5 sessions ending at 15:30 of t, all peers, residual on the company's own sum over the same window.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 1.62 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.45 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 8.8% |
| cost-model cost a year | 3.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.23% / -0.87% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.81 | 0.86 |
| residual Sharpe after momentum and reversal | 0.93 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.84 |
| rank IC x 100 | 0.19 | 0.19 |
| IC t-stat | 1.62 | 1.56 |
| P&L t-stat, gross, unsmoothed | 2.63 | 2.84 |
| Sharpe, gross, best-net half-life | 0.45 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.93** | -0.01 | -0.09 | 0.02 |
| unsmoothed (h0) | 0.81 | 0.93 | -0.01 | -0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.02 | 0.08 | -0.03 | 0.04 | 0.00 | 0.17 | 0.02 | 0.10 | -0.00 | -0.11 | -0.10 | -0.13 | -0.13 | 0.10 | 0.05 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.45 | 0.81 | -5.93% | 7.63% | 60.6% |
| 2 | -1.53 | 0.34 | -3.67% | 4.23% | 33.5% |
| 5 | -1.11 | 0.23 | -2.71% | 3.02% | 23.9% |
| 10 | -0.71 | 0.29 | -1.78% | 2.27% | 18.0% |
| 20 | -0.34 | 0.39 | -0.91% | 1.69% | 13.4% |
| 40 | -0.06 | 0.47 | -0.18% | 1.28% | 10.2% |
| 60 | 0.00 | 0.45 | 0.01% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.02 | -0.05 | 0.00 | 0.01 | 0.00 | -0.03 | -0.03 | -0.11 | -0.07 | -0.09 | -0.05 | -0.04 | 0.03 | 0.04 | 0.07 | 0.02 | 0.04 | -0.09 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 0.39 | -3.37 | 0.39 | -3.37 | -0.31 | -0.66 |
| 2013 | 0.35 | 2.06 | -2.43 | 2.06 | -2.43 | 2.26 | 1.69 |
| 2014 | 0.66 | 2.20 | -1.34 | 2.20 | -1.34 | 0.97 | 0.58 |
| 2015 | -0.34 | 0.19 | -3.32 | 0.19 | -3.32 | 0.75 | 0.34 |
| 2016 | 0.11 | 0.91 | -2.30 | 0.91 | -2.30 | -1.34 | -1.88 |
| 2017 | 0.43 | 0.93 | -2.44 | 0.93 | -2.44 | -0.12 | -0.69 |
| 2018 | -0.11 | 0.00 | -3.58 | 0.00 | -3.58 | 0.64 | 0.14 |
| 2019 | 0.52 | 2.30 | -0.84 | 2.30 | -0.84 | 0.80 | 0.25 |
| 2020 | -0.20 | -0.34 | -2.58 | -0.34 | -2.58 | 0.45 | 0.06 |
| 2021 | 0.27 | 0.39 | -2.91 | 0.39 | -2.91 | 1.06 | 0.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: 28% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.85% against 1.95%).
- Against the market: long side 2.29% a year (Sharpe 0.84), short side -0.33% (Sharpe -0.12; positive = its names lagged the market); long share 117%. Raw: long 10.16%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.17% | 0.96 | 0.25 |
| mid | 29% | 0.56% | 0.43 | 0.30 |
| high | 11% | 0.22% | 0.18 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.109% | 5.6% | 1742 |
| PTLA@2013-05-22 |  | -0.078% | -4.0% | 1428 |
| WDC@2004-01-02 | WDC | 0.077% | 4.0% | 2517 |
| JUNO@2014-12-19 |  | -0.075% | -3.9% | 530 |
| MLNX@2007-02-08 |  | 0.075% | 3.8% | 2095 |
| RIMM@2004-01-02 | BB | -0.072% | -3.7% | 2307 |
| ITCI@2014-01-31 | ITCI | 0.071% | 3.6% | 1595 |
| SPWRA@2008-09-30 | SPWR | 0.069% | 3.5% | 2331 |
| SSYS@2004-01-02 | SSYS | -0.068% | -3.5% | 2517 |
| APA@2004-01-02 | APA | -0.067% | -3.4% | 1487 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00337 | 199.7% | -0.6731% | -3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00278 | 230.9% | 0.6419% | 3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00196 | 281.1% | 0.5521% | 2.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00368 | 120.1% | 0.4425% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00262 | 168.1% | -0.4400% | -2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00250 | 172.2% | 0.4306% | 2.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00447 | 87.3% | 0.3900% | 2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00216 | 170.8% | 0.3683% | 1.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00258 | 130.0% | -0.3361% | -1.7% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00350 | 89.7% | 0.3144% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.20 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **55,722**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
