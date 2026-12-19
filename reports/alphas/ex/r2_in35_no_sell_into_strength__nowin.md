# r2_in35_no_sell_into_strength__nowin

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.5 (industry-relative log return over sigma63 sqrt(63)); (iii) [dropped] the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere (does the window matter?).

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.39 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.25 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 391% / 28% / 125% |
| rank IC (1 session ahead), mean | -0.0058 |
| IC information ratio, annualised | -0.96 |
| IC t-stat (Newey-West, 10 lags) | -1.41 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0030 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / -0.09% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.01 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.17 | -0.08 |
| residual Sharpe after momentum and reversal | 0.39 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.01 |
| rank IC x 100 | -0.58 | -0.71 |
| IC t-stat | -1.41 | -2.32 |
| P&L t-stat, gross, unsmoothed | 0.51 | -0.26 |
| Sharpe, gross, best-net half-life | 0.29 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.28 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.29 | **0.39** | 0.16 | -0.13 | 0.19 |
| unsmoothed (h0) | 0.17 | 0.48 | 0.03 | -0.17 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.30 | -0.30 | -0.07 | 0.11 | -0.06 | -0.18 | 0.32 | 0.26 | 0.09 | 0.20 | -0.14 | -0.22 | -0.15 | -0.17 | -0.01 | 0.28 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | 0.17 | -1.09% | 1.31% | 10.4% |
| 2 | -0.40 | 0.05 | -0.68% | 0.70% | 5.6% |
| 5 | -0.18 | 0.18 | -0.32% | 0.55% | 4.4% |
| 10 | -0.06 | 0.26 | -0.11% | 0.50% | 3.9% |
| 20 | -0.08 | 0.24 | -0.15% | 0.47% | 3.8% |
| 40 | -0.02 | 0.29 | -0.04% | 0.43% | 3.4% |
| 60 | -0.09 | 0.24 | -0.16% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.58 | -0.47 | -0.26 | 0.06 | 0.05 | -0.34 | -0.41 | -0.07 | 0.32 | 0.47 | 0.14 | -0.10 | -0.10 | -0.23 | 0.01 | 0.12 | -0.38 | -0.20 | 0.27 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | -0.71 | -1.11 | -0.54 | -1.31 | -0.71 | -1.11 |
| 2013 | -3.33 | 1.28 | 1.00 | 0.37 | -0.66 | 1.28 | 1.00 |
| 2014 | 1.17 | 0.11 | -0.29 | 1.20 | -0.14 | 0.11 | -0.29 |
| 2015 | -1.69 | 1.63 | 1.29 | 1.63 | 0.49 | 1.63 | 1.29 |
| 2016 | 0.62 | 0.82 | 0.48 | -0.63 | -1.59 | 0.82 | 0.48 |
| 2017 | -1.49 | 0.12 | -0.16 | 0.47 | -0.36 | 0.12 | -0.16 |
| 2018 | -2.06 | 1.44 | 1.00 | 0.97 | -0.08 | 1.44 | 1.00 |
| 2019 | 0.01 | -1.60 | -1.92 | -1.32 | -2.35 | -1.60 | -1.92 |
| 2020 | 0.07 | -0.13 | -0.39 | -0.57 | -0.92 | -0.13 | -0.39 |
| 2021 | -3.27 | 0.54 | 0.28 | -0.15 | -1.19 | 0.54 | 0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.29

- Top 1% of name-days: 391% of the gross P&L (28% of the absolute contributions); top 10 names: 125%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.48% against 0.58%).
- Against the market: long side 0.71% a year (Sharpe 0.32), short side -0.09% (Sharpe -0.07; positive = its names lagged the market); long share 114%. Raw: long 4.79%, short -4.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 0.42% | 0.46 | 0.19 |
| mid | -88% | -0.51% | -0.48 | 0.23 |
| high | 115% | 0.67% | 0.54 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABMD@2004-01-02 | ABMD | 0.127% | 22.0% | 1852 |
| ALNY@2004-05-28 | ALNY | 0.110% | 19.0% | 1896 |
| TTWO@2004-01-02 | TTWO | 0.103% | 17.9% | 1896 |
| BLDR@2005-06-22 | BLDR | 0.083% | 14.4% | 1219 |
| WWE@2004-01-02 | WWE | 0.082% | 14.3% | 1896 |
| ALGN@2004-01-02 | ALGN | 0.079% | 13.7% | 1896 |
| COHR@2004-01-02 | COHR | 0.077% | 13.4% | 1896 |
| STRA@2004-01-02 | STRA | -0.074% | -12.8% | 1896 |
| ASF@2004-01-02 | NSP | 0.068% | 11.7% | 1896 |
| SFG@2004-01-02 |  | 0.068% | 11.7% | 823 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.02165 | 51.7% | 1.1193% | 19.4% |  |
| 2020-03-09 | PXD@2004-01-02 | PXD | 0.02057 | -36.9% | -0.7593% | -13.1% |  |
| 2015-07-24 | SFG@2004-01-02 | SFG | 0.01019 | 47.9% | 0.4885% | 8.5% |  |
| 2013-07-25 | MDSO@2009-06-25 | MDSO | 0.01983 | 22.3% | 0.4416% | 7.6% |  |
| 2019-08-07 | XNCR@2013-12-03 | XNCR | 0.02184 | -20.0% | -0.4376% | -7.6% |  |
| 2015-08-04 | TREE@2008-08-21 | TREE | 0.01012 | 42.3% | 0.4279% | 7.4% |  |
| 2020-03-10 | PXD@2004-01-02 | PXD | 0.01979 | 20.4% | 0.4045% | 7.0% |  |
| 2020-03-09 | CXO@2007-08-03 | CXO | 0.02063 | -17.6% | -0.3632% | -6.3% |  |
| 2017-10-27 | ALGN@2004-01-02 | ALGN | 0.02131 | 16.2% | 0.3460% | 6.0% |  |
| 2012-07-25 | LL@2007-11-09 | LL | 0.01291 | 26.8% | 0.3458% | 6.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 392% of the gross P&L (35% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.25% against 0.28%).
- Against the market: long side 0.13% a year (Sharpe 0.07), short side 0.13% (Sharpe 0.13; positive = its names lagged the market); long share 49%. Raw: long 1.23%, short -0.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 114% | 0.32% | 0.41 | 0.06 |
| mid | -42% | -0.12% | -0.13 | 0.06 |
| high | 28% | 0.08% | 0.08 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CXO@2007-08-03 | CXO | -0.146% | -52.0% | 536 |
| PXD@2004-01-02 | PXD | -0.098% | -34.8% | 559 |
| FAF@2010-06-02 | FAF | -0.080% | -28.4% | 559 |
| TREE@2008-08-21 | TREE | 0.071% | 25.2% | 392 |
| RRC@2004-01-02 | RRC | -0.063% | -22.6% | 488 |
| ITCI@2014-01-31 | ITCI | -0.059% | -21.1% | 351 |
| NFX@2004-01-02 | NFX | 0.056% | 20.1% | 440 |
| MLI@2004-01-02 | MLI | 0.055% | 19.5% | 559 |
| ZBRA@2004-01-02 | ZBRA | 0.054% | 19.3% | 559 |
| XLNX@2004-01-02 | XLNX | 0.052% | 18.6% | 559 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | PXD@2004-01-02 | PXD | 0.02060 | -36.9% | -0.7604% | -27.2% |  |
| 2015-08-04 | TREE@2008-08-21 | TREE | 0.01299 | 42.3% | 0.5491% | 19.6% |  |
| 2019-02-07 | CENTA@2007-02-06 | CENTA | 0.02111 | -21.8% | -0.4599% | -16.4% |  |
| 2019-08-06 | PODD@2007-05-15 | PODD | 0.01931 | 21.4% | 0.4126% | 14.7% |  |
| 2014-05-07 | STRA@2004-01-02 | STRA | 0.01900 | 21.1% | 0.4001% | 14.3% |  |
| 2015-01-28 | ABMD@2004-01-02 | ABMD | 0.01300 | 29.3% | 0.3805% | 13.6% |  |
| 2020-03-09 | CXO@2007-08-03 | CXO | 0.02066 | -17.6% | -0.3637% | -13.0% |  |
| 2019-08-07 | XNCR@2013-12-03 | XNCR | 0.01762 | -20.0% | -0.3529% | -12.6% |  |
| 2020-03-10 | PXD@2004-01-02 | PXD | 0.01727 | 20.4% | 0.3528% | 12.6% |  |
| 2018-01-26 | ABAX@2004-01-02 | ABAX | 0.02003 | 17.5% | 0.3504% | 12.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.66 | -0.52 | -0.37 |

## Trials

Trials in this window, every evaluation counted: **73,565**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
