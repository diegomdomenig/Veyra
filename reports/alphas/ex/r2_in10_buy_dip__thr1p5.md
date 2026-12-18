# r2_in10_buy_dip__thr1p5

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -1.5 (variant b), x = min(-Z, 4) / 2, L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.24 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.07 / -0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -203% / 39% / 89% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0038 / 0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -1.04% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.20% / -0.27% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | 0.06 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | -0.00 |
| residual Sharpe after momentum and reversal | -0.24 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | 0.08 |
| rank IC x 100 | 0.12 | -0.27 |
| IC t-stat | 0.45 | -1.29 |
| P&L t-stat, gross, unsmoothed | -0.45 | -0.01 |
| Sharpe, gross, best-net half-life | -0.17 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.40 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.15 | **-0.24** | -0.11 | 0.12 | 0.10 |
| unsmoothed (h0) | -0.15 | -0.24 | -0.11 | 0.12 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.20 | -0.29 | -0.04 | 0.02 | -0.01 | -0.58 | -0.10 | -0.37 | -0.00 | 0.37 | 0.42 | 0.41 | 0.45 | -0.27 | 0.57 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | -0.15 | -1.56% | 1.15% | 9.1% |
| 2 | -0.74 | -0.29 | -1.60% | 0.85% | 6.8% |
| 5 | -0.80 | -0.40 | -1.84% | 0.78% | 6.2% |
| 10 | -0.79 | -0.42 | -2.02% | 0.75% | 6.0% |
| 20 | -0.49 | -0.23 | -1.45% | 0.54% | 4.3% |
| 40 | -0.41 | -0.18 | -1.12% | 0.39% | 3.1% |
| 60 | -0.40 | -0.17 | -1.04% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | -0.01 | -0.01 | 0.14 | 0.20 | 0.33 | 0.25 | 0.16 | 0.27 | 0.24 | 0.25 | 0.26 | 0.52 | 0.59 | 0.62 | 0.53 | 0.51 | 0.57 | 0.54 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | -0.96 | -1.66 | -0.96 | -1.66 | 0.10 | -0.19 |
| 2013 | 0.85 | 0.83 | 0.02 | 0.83 | 0.02 | 1.52 | 1.15 |
| 2014 | -0.15 | -0.02 | -0.60 | -0.02 | -0.60 | -0.84 | -1.13 |
| 2015 | 0.36 | -1.66 | -2.28 | -1.66 | -2.28 | -0.93 | -1.13 |
| 2016 | -0.96 | 0.94 | 0.18 | 0.94 | 0.18 | 0.92 | 0.67 |
| 2017 | -0.14 | 0.89 | 0.35 | 0.89 | 0.35 | -0.88 | -1.15 |
| 2018 | 0.13 | 0.08 | -0.67 | 0.08 | -0.67 | -0.57 | -0.83 |
| 2019 | 0.26 | -0.61 | -1.36 | -0.61 | -1.36 | 0.08 | -0.14 |
| 2020 | 0.49 | -0.92 | -1.26 | -0.92 | -1.26 | -0.91 | -1.08 |
| 2021 | 0.77 | 0.74 | 0.16 | 0.74 | 0.16 | 0.82 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.15

- Top 1% of name-days: -203% of the gross P&L (39% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.14% against -0.31%).
- Against the market: long side -0.31% a year (Sharpe -0.11), short side 0.00% (Sharpe 0.00; positive = its names lagged the market); long share 102%. Raw: long 1.85%, short -2.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | 0.07% | 0.06 | 0.15 |
| mid | 33% | -0.10% | -0.08 | 0.14 |
| high | 90% | -0.28% | -0.27 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.145% | -47.3% | 992 |
| OAS@2010-06-17 | OAS | -0.102% | 33.3% | 862 |
| VVI@2004-01-02 | VVI | -0.092% | 30.0% | 1069 |
| KMI@2011-02-11 | KMI | -0.082% | 26.8% | 1069 |
| RRGB@2004-01-02 | RRGB | -0.079% | 25.7% | 1069 |
| AMED@2004-01-02 | AMED | 0.075% | -24.5% | 1069 |
| CRK@2004-01-02 | CRK | -0.072% | 23.5% | 339 |
| LPI@2011-12-15 | LPI | 0.070% | -23.0% | 737 |
| TUP@2004-01-02 | TUP | -0.069% | 22.7% | 1014 |
| NGVT@2016-05-16 | NGVT | -0.068% | 22.0% | 509 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.01700 | -41.0% | -0.6967% | 22.8% |  |
| 2017-09-25 | PLSE@2016-05-18 | PLSE | 0.01900 | 24.4% | 0.4642% | -15.2% |  |
| 2020-04-27 | CMN@2004-01-02 | CMD | 0.01943 | 21.2% | 0.4119% | -13.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00603 | -64.1% | -0.3869% | 12.6% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00587 | -61.3% | -0.3597% | 11.8% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.01571 | -22.2% | -0.3491% | 11.4% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | 0.00903 | 38.0% | 0.3429% | -11.2% |  |
| 2020-04-27 | KSS@2004-01-02 | KSS | 0.01832 | 17.7% | 0.3246% | -10.6% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00611 | -52.5% | -0.3211% | 10.5% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.00577 | -51.4% | -0.2965% | 9.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.01 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **39,622**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
