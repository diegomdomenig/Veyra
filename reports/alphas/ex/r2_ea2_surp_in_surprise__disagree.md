# r2_ea2_surp_in_surprise__disagree

EA2 main score on releases where the surprise and the surprise-in-surprise disagree in sign (a beat below the usual beat, a miss above the usual miss): the catalogue's key test.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.06** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.01 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 232% / 15% / 218% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.16 |
| IC t-stat (Newey-West, 10 lags) | -0.48 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.22 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 7.7% |
| cost-model cost a year | 2.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / -0.56% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.06 | -0.01 |
| residual Sharpe after momentum and reversal | 0.09 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.07 |
| rank IC x 100 | -0.02 | -0.03 |
| IC t-stat | -0.48 | -0.62 |
| P&L t-stat, gross, unsmoothed | 0.22 | -0.04 |
| Sharpe, gross, best-net half-life | -0.11 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.60 |
| best-net half-life | 5 | 10 |
| style R² | 0.04 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.06 | **0.09** | -0.03 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.06 | 0.09 | -0.03 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | 0.14 | -0.04 | -0.02 | 0.09 | -0.02 | 0.03 | -0.08 | -0.05 | 0.03 | 0.00 | -0.03 | 0.03 | -0.02 | 0.04 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.06 | -2.51% | 2.47% | 19.6% |
| 2 | -0.71 | -0.06 | -1.85% | 1.46% | 11.6% |
| 5 | -0.64 | -0.11 | -1.45% | 0.97% | 7.7% |
| 10 | -0.70 | -0.26 | -1.47% | 0.69% | 5.4% |
| 20 | -0.74 | -0.37 | -1.50% | 0.52% | 4.1% |
| 40 | -0.77 | -0.44 | -1.50% | 0.41% | 3.3% |
| 60 | -0.81 | -0.49 | -1.55% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.01 | -0.03 | -0.05 | -0.04 | -0.02 | -0.02 | -0.02 | -0.03 | -0.06 | -0.06 | -0.06 | -0.06 | -0.08 | -0.10 | -0.12 | -0.09 | -0.08 | -0.08 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.56 | -1.13 | -0.56 | -1.13 | 1.36 | 0.98 |
| 2013 | -0.09 | -0.36 | -1.94 | -0.36 | -1.94 | -1.13 | -1.94 |
| 2014 | -0.08 | -1.22 | -2.13 | -1.22 | -2.13 | -1.07 | -1.68 |
| 2015 | -0.16 | -0.23 | -1.21 | -0.23 | -1.21 | 0.73 | 0.15 |
| 2016 | 0.42 | 2.35 | 1.21 | 2.35 | 1.21 | 1.35 | 0.76 |
| 2017 | 0.02 | 0.74 | -0.23 | 0.74 | -0.23 | 0.51 | -0.07 |
| 2018 | -0.04 | 0.01 | -1.10 | 0.01 | -1.10 | -0.44 | -1.06 |
| 2019 | -0.01 | 0.46 | -0.62 | 0.46 | -0.62 | 0.20 | -0.41 |
| 2020 | -0.04 | 0.85 | 0.21 | 0.85 | 0.21 | 0.44 | 0.05 |
| 2021 | -0.20 | -1.24 | -1.95 | -1.24 | -1.95 | -2.49 | -2.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.06

- Top 1% of name-days: 232% of the gross P&L (15% of the absolute contributions); top 10 names: 218%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against 0.19%).
- Against the market: long side 0.73% a year (Sharpe 0.23), short side -0.53% (Sharpe -0.17; positive = its names lagged the market); long share 358%. Raw: long 8.28%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 216% | 0.42% | 0.24 | 0.24 |
| mid | -60% | -0.12% | -0.06 | 0.32 |
| high | -56% | -0.11% | -0.06 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MXB@2007-11-15 | MSCI | -0.161% | -83.2% | 546 |
| DOMO@2018-06-29 | DOMO | -0.154% | -79.2% | 355 |
| WATT@2014-03-28 | WATT | 0.148% | 76.3% | 126 |
| METH@2004-01-09 | MEI | 0.144% | 74.4% | 588 |
| AMBA@2012-10-10 | AMBA | -0.139% | -71.4% | 861 |
| FDS@2004-01-02 | FDS | 0.119% | 61.5% | 417 |
| IMMU@2004-01-02 | IMMU | 0.119% | 61.3% | 210 |
| PLUG@2004-01-02 | PLUG | 0.118% | 60.9% | 42 |
| LCI@2004-01-02 | LCI | 0.116% | 59.7% | 394 |
| MNK@2013-07-01 | MNK | 0.111% | 57.3% | 294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-02 | MXB@2007-11-15 | MSCI | 0.04655 | -26.8% | -1.2488% | -64.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00655 | 168.1% | 1.1018% | 56.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00611 | 170.8% | -1.0432% | -53.8% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01766 | 52.1% | 0.9209% | 47.5% |  |
| 2020-01-13 | CDLX@2018-02-09 | CDLX | 0.03343 | 24.7% | 0.8241% | 42.5% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.01009 | 66.3% | 0.6696% | 34.5% |  |
| 2014-01-15 | MFRM@2011-11-18 | MFRM | 0.04271 | 15.3% | 0.6549% | 33.8% |  |
| 2021-01-26 | FCEL@2004-01-02 | FCEL | 0.03036 | 19.9% | 0.6039% | 31.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00779 | 69.2% | 0.5388% | 27.8% |  |
| 2021-01-14 | DOMO@2018-06-29 | DOMO | -0.06798 | 7.9% | -0.5360% | -27.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.02 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **21,534**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
