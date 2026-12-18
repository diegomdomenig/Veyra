# r2_in10_buy_dip__ctr1_thr1_h10

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale) on the events with Z <= -1, L = 10, decayed over 10 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.82** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 164% / 51% / 58% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.36 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.00 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -1.99 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 8.1% |
| cost-model cost a year | 5.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.95% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 30% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.89 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.82 | 0.89 |
| residual Sharpe after momentum and reversal | 0.97 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.84 |
| rank IC x 100 | 0.02 | 0.05 |
| IC t-stat | 0.06 | 0.18 |
| P&L t-stat, gross, unsmoothed | 2.36 | 2.55 |
| Sharpe, gross, best-net half-life | 0.63 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.23 |
| best-net half-life | 2 | 5 |
| style R² | 0.03 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.82 | **0.97** | -0.00 | -0.08 | 0.03 |
| unsmoothed (h0) | 0.82 | 0.97 | -0.00 | -0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.06 | 0.02 | 0.00 | -0.03 | -0.04 | 0.00 | 0.16 | -0.00 | -0.01 | -0.00 | -0.02 | -0.05 | -0.06 | -0.01 | 0.03 | 0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.82 | 0.00% | 1.43% | 11.3% |
| 2 | 0.04 | 0.63 | 0.08% | 1.02% | 8.1% |
| 5 | 0.01 | 0.51 | 0.01% | 0.88% | 7.0% |
| 10 | -0.06 | 0.39 | -0.14% | 0.85% | 6.7% |
| 20 | -0.04 | 0.33 | -0.10% | 0.67% | 5.3% |
| 40 | -0.05 | 0.26 | -0.09% | 0.40% | 3.1% |
| 60 | -0.10 | 0.20 | -0.21% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.07 | 0.08 | -0.08 | -0.12 | -0.08 | -0.31 | -0.33 | -0.27 | -0.29 | -0.28 | -0.10 | -0.18 | -0.10 | -0.14 | 0.14 | 0.31 | 0.33 | 0.39 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.34 | 0.51 | -0.45 | 0.51 | -0.45 | 0.49 | -0.15 |
| 2013 | 1.41 | 0.74 | -0.13 | 0.74 | -0.13 | 0.69 | 0.13 |
| 2014 | -0.68 | -0.01 | -1.03 | -0.01 | -1.03 | -0.56 | -1.20 |
| 2015 | 1.27 | 2.01 | 1.07 | 2.01 | 1.07 | 1.09 | 0.49 |
| 2016 | -2.41 | 0.90 | 0.01 | 0.90 | 0.01 | 0.14 | -0.52 |
| 2017 | -0.59 | 0.53 | -0.37 | 0.53 | -0.37 | 1.51 | 0.86 |
| 2018 | -1.00 | 0.06 | -0.89 | 0.06 | -0.89 | -0.45 | -1.16 |
| 2019 | 1.56 | 0.47 | -0.62 | 0.47 | -0.62 | 0.55 | -0.28 |
| 2020 | -0.05 | 2.15 | 1.68 | 2.15 | 1.68 | 1.98 | 1.62 |
| 2021 | -0.12 | -0.68 | -1.33 | -0.68 | -1.33 | -0.31 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.82

- Top 1% of name-days: 164% of the gross P&L (51% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.44% against 1.51%).
- Against the market: long side 0.60% a year (Sharpe 0.29), short side 0.90% (Sharpe 0.41; positive = its names lagged the market); long share 40%. Raw: long 1.69%, short -0.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.52% | 0.35 | 0.10 |
| mid | 54% | 0.81% | 0.52 | 0.09 |
| high | 12% | 0.18% | 0.15 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.212% | 14.1% | 637 |
| VVI@2004-01-02 | VVI | 0.110% | 7.3% | 749 |
| KMI@2011-02-11 | KMI | 0.104% | 6.9% | 749 |
| MAXR@2017-10-10 | MAXR | -0.102% | -6.7% | 213 |
| MDCA@2004-01-02 | MDCA | 0.100% | 6.7% | 252 |
| KAMNA@2004-01-02 | KAMN | 0.095% | 6.3% | 749 |
| OEC@2014-07-25 | OEC | 0.091% | 6.0% | 311 |
| MRNA@2018-12-07 | MRNA | 0.090% | 5.9% | 106 |
| AXK@2004-01-02 | AXDX | 0.089% | 5.9% | 414 |
| PAH@2014-01-23 | ESI | 0.087% | 5.8% | 567 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-25 | PLSE@2016-05-18 | PLSE | 0.02755 | 24.4% | 0.6730% | 4.5% |  |
| 2020-02-25 | MRNA@2018-12-07 | MRNA | 0.02046 | 27.8% | 0.5690% | 3.8% |  |
| 2016-03-15 | ENDP@2004-01-02 | ENDP | -0.02449 | -22.6% | 0.5534% | 3.7% |  |
| 2015-12-16 | PAH@2014-01-23 | PAH | 0.02330 | 20.9% | 0.4880% | 3.2% |  |
| 2014-11-28 | CJES@2011-07-29 | CJES | 0.02820 | -17.0% | -0.4803% | -3.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00737 | -64.1% | 0.4724% | 3.1% |  |
| 2018-12-20 | GTHX@2017-05-17 | GTHX | -0.01074 | -42.6% | 0.4572% | 3.0% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00711 | -61.3% | 0.4354% | 2.9% |  |
| 2020-05-27 | OEC@2014-07-25 | OEC | 0.02225 | 19.2% | 0.4278% | 2.8% |  |
| 2016-05-26 | OVAS@2013-04-30 | OVAS | 0.01462 | -29.1% | -0.4259% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.03 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **41,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
