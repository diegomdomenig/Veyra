# r2_in35_no_sell_into_strength__z1_qw

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; (iv) no such sale known in the last 40 sessions; score +1 while all hold, for at most 40 sessions of a run, 0 elsewhere; (iv) replaced by: no such sale known since the window opened (the WINSTART session).

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.29 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.12 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 726% / 33% / -164% |
| rank IC (1 session ahead), mean | -0.0018 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.35 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / 0.26% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 18% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | -0.15 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | -0.17 | -0.27 |
| residual Sharpe after momentum and reversal | 0.29 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | -0.13 |
| rank IC x 100 | -0.18 | -0.19 |
| IC t-stat | -0.35 | -0.58 |
| P&L t-stat, gross, unsmoothed | -0.50 | -0.82 |
| Sharpe, gross, best-net half-life | 0.09 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.33 |
| best-net half-life | 20 | 40 |
| style R² | 0.16 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.11 | **0.29** | 0.04 | -0.10 | 0.09 |
| unsmoothed (h0) | -0.17 | 0.08 | 0.02 | -0.11 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.22 | -0.06 | 0.08 | -0.03 | -0.19 | 0.21 | 0.22 | 0.07 | 0.09 | -0.05 | -0.11 | -0.10 | -0.11 | -0.05 | 0.16 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.02 | -0.17 | -1.27% | 1.01% | 8.0% |
| 2 | -0.49 | -0.02 | -0.64% | 0.55% | 4.4% |
| 5 | -0.27 | 0.11 | -0.37% | 0.45% | 3.6% |
| 10 | -0.39 | -0.05 | -0.59% | 0.42% | 3.3% |
| 20 | -0.23 | 0.09 | -0.38% | 0.40% | 3.2% |
| 40 | -0.28 | 0.04 | -0.49% | 0.39% | 3.1% |
| 60 | -0.49 | -0.18 | -0.85% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.18 | -0.10 | -0.05 | -0.04 | 0.19 | 0.34 | 0.45 | 0.25 | 0.20 | -0.05 | 0.21 | -0.14 | -0.20 | -0.44 | -0.05 | 0.07 | 0.06 | 0.29 | 0.02 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.60 | -1.04 | 0.23 | -0.52 | 0.12 | -0.36 |
| 2013 | 2.05 | 1.99 | 1.36 | 1.26 | -0.34 | 1.03 | 0.63 |
| 2014 | 1.38 | 0.45 | -0.07 | 1.24 | 0.10 | 0.37 | -0.02 |
| 2015 | -1.35 | 0.90 | 0.34 | 0.56 | -0.79 | 0.51 | 0.15 |
| 2016 | -0.52 | 0.59 | 0.09 | -0.58 | -1.87 | 0.32 | -0.03 |
| 2017 | 0.53 | -0.90 | -1.30 | 0.52 | -0.73 | 0.00 | -0.34 |
| 2018 | -1.58 | 1.05 | 0.49 | 0.33 | -1.08 | -0.47 | -0.86 |
| 2019 | 2.28 | -0.72 | -1.00 | -1.98 | -2.81 | -1.26 | -1.52 |
| 2020 | -0.04 | -0.74 | -0.95 | -1.79 | -2.19 | -0.02 | -0.22 |
| 2021 | -2.02 | 0.35 | 0.16 | 0.26 | -0.15 | 0.38 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.11

- Top 1% of name-days: 726% of the gross P&L (33% of the absolute contributions); top 10 names: -164%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.16% against 0.15%).
- Against the market: long side -0.12% a year (Sharpe -0.07), short side 0.31% (Sharpe 0.30; positive = its names lagged the market); long share -63%. Raw: long 1.71%, short -1.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -67% | -0.10% | -0.15 | 0.07 |
| mid | 12% | 0.02% | 0.02 | 0.09 |
| high | 155% | 0.23% | 0.27 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KPPC@2007-05-29 |  | -0.079% | -52.5% | 562 |
| AHC@2004-01-02 | HES | -0.069% | -46.1% | 719 |
| CXO@2007-08-03 | CXO | 0.066% | 43.6% | 701 |
| SMG@2004-01-02 | SMG | -0.065% | -43.3% | 719 |
| TPIC@2016-07-22 | TPIC | -0.064% | -42.6% | 157 |
| CLR@2007-05-15 | CLR | 0.064% | 42.5% | 719 |
| CACC@2004-01-02 | CACC | 0.059% | 39.5% | 654 |
| CBG@2004-06-10 | CBRE | -0.055% | -36.6% | 719 |
| SEM@2009-09-25 | SEM | -0.053% | -35.1% | 708 |
| FOXF@2013-08-08 | FOXF | -0.050% | -33.4% | 256 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | PXD@2004-01-02 | PXD | 0.01898 | -36.9% | -0.7008% | -46.7% |  |
| 2020-03-09 | AHC@2004-01-02 | HES | 0.01836 | -33.7% | -0.6183% | -41.2% |  |
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.01582 | 32.8% | 0.5191% | 34.6% |  |
| 2020-03-12 | GDOT@2010-07-22 | GDOT | 0.01725 | -25.6% | -0.4412% | -29.4% |  |
| 2020-03-10 | PXD@2004-01-02 | PXD | 0.01914 | 20.4% | 0.3911% | 26.0% |  |
| 2014-01-08 | FRX@2004-01-02 | FRX | 0.01961 | 17.9% | 0.3517% | 23.4% |  |
| 2020-03-09 | TPIC@2016-07-22 | TPIC | 0.01919 | -18.3% | -0.3516% | -23.4% |  |
| 2016-01-25 | KPPC@2007-05-29 | KS | 0.01557 | -21.1% | -0.3293% | -21.9% |  |
| 2014-09-22 | SIAL@2004-01-02 | SIAL | 0.00904 | 33.2% | 0.3006% | 20.0% |  |
| 2020-03-18 | GDOT@2010-07-22 | GDOT | 0.00979 | -29.7% | -0.2909% | -19.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: -320% of the gross P&L (36% of the absolute contributions); top 10 names: 120%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -0.23% against -0.21%).
- Against the market: long side -0.33% a year (Sharpe -0.20), short side 0.15% (Sharpe 0.15; positive = its names lagged the market); long share 179%. Raw: long 0.99%, short -1.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 137% | -0.29% | -0.48 | 0.05 |
| mid | -13% | 0.03% | 0.04 | 0.05 |
| high | -24% | 0.05% | 0.06 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AHC@2004-01-02 | HES | -0.081% | 37.9% | 460 |
| FOXF@2013-08-08 | FOXF | -0.064% | 30.1% | 152 |
| HUM@2004-01-02 | HUM | -0.059% | 28.0% | 460 |
| OSK@2004-01-02 | OSK | 0.056% | -26.1% | 460 |
| SMG@2004-01-02 | SMG | -0.055% | 25.9% | 460 |
| CERN@2004-01-02 | CERN | 0.055% | -25.7% | 460 |
| PXD@2004-01-02 | PXD | -0.055% | 25.7% | 460 |
| SLB@2004-01-02 | SLB | -0.051% | 23.9% | 460 |
| APA@2004-01-02 | APA | -0.047% | 22.1% | 442 |
| SIAL@2004-01-02 |  | 0.047% | -22.0% | 221 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | PXD@2004-01-02 | PXD | 0.01738 | -36.9% | -0.6418% | 30.2% |  |
| 2020-03-09 | AHC@2004-01-02 | HES | 0.01684 | -33.7% | -0.5669% | 26.7% |  |
| 2014-09-22 | SIAL@2004-01-02 | SIAL | 0.01483 | 33.2% | 0.4930% | -23.2% |  |
| 2020-03-13 | GDOT@2010-07-22 | GDOT | 0.01199 | 32.8% | 0.3935% | -18.5% |  |
| 2020-03-10 | PXD@2004-01-02 | PXD | 0.01863 | 20.4% | 0.3807% | -17.9% |  |
| 2020-03-12 | GDOT@2010-07-22 | GDOT | 0.01449 | -25.6% | -0.3707% | 17.4% |  |
| 2020-03-09 | TPIC@2016-07-22 | TPIC | 0.01759 | -18.3% | -0.3223% | 15.2% |  |
| 2015-09-02 | HTWR@2009-02-25 | HTWR | 0.01426 | -20.8% | -0.2962% | 13.9% |  |
| 2020-06-09 | DK@2006-05-04 | DK | 0.02131 | -13.5% | -0.2877% | 13.5% |  |
| 2015-08-31 | MDCO@2004-01-02 | MDCO | 0.01257 | 21.9% | 0.2751% | -12.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | 0.00 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **73,635**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
