# r2_in10_buy_dip__h40

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); events with Z <= -2, x = min(-Z, 4) / 2, L = 10, decayed over 40 sessions (variant d).

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.11 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1353% / 23% / 428% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0031 / 0.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / -0.12% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 63% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.08 | 0.05 |
| residual Sharpe after momentum and reversal | 0.28 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.21 |
| rank IC x 100 | 0.35 | -0.06 |
| IC t-stat | 1.54 | -0.38 |
| P&L t-stat, gross, unsmoothed | -0.26 | 0.17 |
| Sharpe, gross, best-net half-life | 0.07 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | 0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.07 | **0.28** | -0.34 | 0.04 | 0.32 |
| unsmoothed (h0) | -0.08 | -0.10 | -0.16 | 0.11 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.15 | -0.27 | -0.06 | 0.04 | -0.05 | -0.54 | -0.08 | -0.32 | 0.00 | 0.33 | 0.36 | 0.37 | 0.39 | -0.25 | 0.46 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | -0.08 | -1.45% | 1.09% | 8.6% |
| 2 | -0.60 | -0.22 | -1.58% | 0.83% | 6.6% |
| 5 | -0.60 | -0.28 | -1.64% | 0.70% | 5.5% |
| 10 | -0.62 | -0.35 | -1.80% | 0.58% | 4.6% |
| 20 | -0.37 | -0.14 | -1.12% | 0.46% | 3.7% |
| 40 | -0.37 | -0.15 | -1.09% | 0.41% | 3.2% |
| 60 | -0.15 | 0.07 | -0.41% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.36 | 0.36 | 0.36 | 0.38 | 0.39 | 0.42 | 0.53 | 0.55 | 0.58 | 0.51 | 0.55 | 0.58 | 0.60 | 0.61 | 0.56 | 0.53 | 0.51 | 0.58 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 0.60 | 0.34 | -1.29 | -1.74 | 0.60 | 0.34 |
| 2013 | 0.63 | 1.05 | 0.73 | -0.21 | -0.85 | 1.05 | 0.73 |
| 2014 | 0.90 | -0.21 | -0.49 | 0.26 | -0.28 | -0.21 | -0.49 |
| 2015 | 0.57 | -0.73 | -0.94 | -0.48 | -0.94 | -0.73 | -0.94 |
| 2016 | -0.81 | 0.58 | 0.34 | -0.01 | -0.55 | 0.58 | 0.34 |
| 2017 | -0.37 | -0.40 | -0.65 | 0.12 | -0.47 | -0.40 | -0.65 |
| 2018 | 0.00 | -0.13 | -0.37 | 0.65 | 0.06 | -0.13 | -0.37 |
| 2019 | 1.03 | -0.02 | -0.24 | -0.61 | -1.22 | -0.02 | -0.24 |
| 2020 | -0.22 | -0.69 | -0.88 | -0.13 | -0.49 | -0.69 | -0.88 |
| 2021 | 2.55 | 1.18 | 1.00 | 1.18 | 0.90 | 1.18 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.07

- Top 1% of name-days: 1353% of the gross P&L (23% of the absolute contributions); top 10 names: 428%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.30% against 0.19%).
- Against the market: long side 0.29% a year (Sharpe 0.09), short side -0.12% (Sharpe -0.07; positive = its names lagged the market); long share 167%. Raw: long 8.21%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 251% | 0.48% | 0.33 | 0.37 |
| mid | 54% | 0.10% | 0.07 | 0.33 |
| high | -205% | -0.39% | -0.34 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DRNA@2014-01-30 |  | 0.117% | 61.4% | 720 |
| DCO@2004-01-02 | DCO | 0.117% | 61.0% | 835 |
| FTAI@2015-05-15 | FTAI | 0.113% | 59.3% | 406 |
| FOSL@2004-01-02 | FOSL | 0.103% | 54.1% | 2053 |
| ARNA@2004-01-02 | ARNA | 0.103% | 54.1% | 1578 |
| AMHC@2004-01-02 | TVTY | 0.094% | 49.2% | 2481 |
| VRX@2004-01-02 | BHC | 0.089% | 46.8% | 2481 |
| AMRX@2018-05-07 | AMRX | -0.089% | -46.7% | 42 |
| COWN@2006-07-13 | COWN | 0.085% | 44.6% | 470 |
| HRIw@2016-06-20 | HRI | 0.084% | 43.8% | 1097 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.01457 | 78.7% | 1.1469% | 60.1% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.01071 | 80.4% | 0.8607% | 45.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00858 | 87.7% | 0.7527% | 39.4% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00773 | 70.5% | 0.5450% | 28.5% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | 0.01243 | -36.0% | -0.4471% | -23.4% |  |
| 2021-10-28 | CREE@2004-01-02 | WOLF | 0.01337 | 33.2% | 0.4438% | 23.2% |  |
| 2017-03-23 | FLXN@2014-02-12 | FLXN | 0.01121 | 33.4% | 0.3743% | 19.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00212 | 171.6% | 0.3641% | 19.1% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | 0.00547 | -64.9% | -0.3552% | -18.6% |  |
| 2012-11-02 | ACTV@2011-05-25 | ACTV | 0.00852 | -41.7% | -0.3550% | -18.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.08

- Top 1% of name-days: -844% of the gross P&L (37% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.09% against -0.21%).
- Against the market: long side -0.04% a year (Sharpe -0.01), short side -0.17% (Sharpe -0.10; positive = its names lagged the market); long share 19%. Raw: long 3.39%, short -3.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -250% | 0.51% | 0.35 | 0.22 |
| mid | 160% | -0.33% | -0.22 | 0.21 |
| high | 190% | -0.39% | -0.30 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.131% | -63.5% | 1513 |
| CEMP@2012-02-03 | CEMP | 0.093% | -45.3% | 402 |
| MTDR@2012-02-02 | MTDR | -0.088% | 42.8% | 1334 |
| SGMS@2004-01-02 | SGMS | -0.082% | 39.7% | 1591 |
| GOGO@2013-06-21 | GOGO | -0.079% | 38.4% | 913 |
| SN@2011-12-14 | SN | 0.079% | -38.3% | 750 |
| CRC@2014-12-01 | CRC | 0.078% | -37.8% | 738 |
| MW@2004-01-02 | TLRD | -0.078% | 37.8% | 1380 |
| FTK@2005-07-27 | FTK | -0.078% | 37.7% | 958 |
| NGVT@2016-05-16 | NGVT | -0.077% | 37.3% | 724 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-23 | ITCI@2014-01-31 | ITCI | 0.01745 | -31.6% | -0.5520% | 26.9% |  |
| 2018-05-08 | GOGO@2013-06-21 | GOGO | 0.01458 | -35.7% | -0.5200% | 25.3% |  |
| 2012-08-07 | DCO@2004-01-02 | DCO | 0.01697 | 28.4% | 0.4825% | -23.5% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00707 | -64.1% | -0.4533% | 22.1% |  |
| 2015-11-03 | UNT@2004-01-02 | UNT | 0.01979 | 21.3% | 0.4221% | -20.5% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00689 | -61.3% | -0.4220% | 20.5% |  |
| 2012-07-10 | MAKO@2008-02-14 | MAKO | 0.00952 | -43.1% | -0.4101% | 20.0% |  |
| 2013-08-22 | ANF@2004-01-02 | ANF | 0.02135 | -17.7% | -0.3772% | 18.4% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00718 | -52.5% | -0.3770% | 18.3% |  |
| 2012-01-06 | IART@2004-01-02 | IART | 0.01897 | -19.7% | -0.3738% | 18.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.23 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **39,748**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
