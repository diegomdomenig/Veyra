# r2_an34_pt_against_price__nopt_dn

No-old-target cut-after-rise leg (pt_dir < 0, own63 >= 0.10) against every other universe name at 0 (ungated z), DECAY 42.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.17 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -544% / 36% / 36% |
| rank IC (1 session ahead), mean | -0.0028 |
| IC information ratio, annualised | -0.44 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.86 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 6.8% |
| cost-model cost a year | 3.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.20% / 0.86% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.25 | 0.28 |
| residual Sharpe after momentum and reversal | 0.25 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.22 |
| rank IC x 100 | -0.28 | -0.15 |
| IC t-stat | -1.15 | -0.78 |
| P&L t-stat, gross, unsmoothed | 0.86 | 0.99 |
| Sharpe, gross, best-net half-life | 0.25 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.07 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.25 | **0.25** | -0.05 | 0.03 | 0.01 |
| unsmoothed (h0) | 0.25 | 0.25 | -0.05 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.16 | 0.06 | -0.07 | 0.02 | -0.09 | -0.06 | -0.04 | -0.05 | -0.10 | 0.08 | 0.06 | 0.11 | 0.06 | -0.03 | 0.07 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.25 | -0.37% | 0.86% | 6.8% |
| 2 | -0.17 | 0.14 | -0.46% | 0.64% | 5.1% |
| 5 | -0.31 | -0.02 | -0.79% | 0.56% | 4.4% |
| 10 | -0.54 | -0.27 | -1.34% | 0.48% | 3.8% |
| 20 | -0.58 | -0.32 | -1.37% | 0.42% | 3.3% |
| 40 | -0.76 | -0.50 | -1.66% | 0.37% | 2.9% |
| 60 | -0.82 | -0.54 | -1.68% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.28 | -0.31 | -0.29 | -0.31 | -0.28 | -0.24 | -0.17 | -0.18 | -0.21 | -0.24 | -0.25 | -0.31 | -0.29 | -0.29 | -0.24 | -0.29 | -0.17 | -0.18 | -0.20 | -0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.60 | 2.00 | 1.34 | 2.00 | 1.34 | 2.00 | 1.34 |
| 2013 | -0.81 | 0.18 | -0.37 | 0.18 | -0.37 | 0.18 | -0.37 |
| 2014 | -0.11 | -1.32 | -1.71 | -1.32 | -1.71 | -1.32 | -1.71 |
| 2015 | -0.76 | 0.99 | 0.52 | 0.99 | 0.52 | 0.99 | 0.52 |
| 2016 | -1.12 | 0.54 | 0.20 | 0.54 | 0.20 | 0.54 | 0.20 |
| 2017 | 1.37 | -1.82 | -2.19 | -1.82 | -2.19 | -1.82 | -2.19 |
| 2018 | 1.08 | -0.17 | -0.48 | -0.17 | -0.48 | -0.17 | -0.48 |
| 2019 | 1.15 | 0.69 | 0.17 | 0.69 | 0.17 | 0.69 | 0.17 |
| 2020 | 0.05 | 0.01 | -0.27 | 0.01 | -0.27 | 0.01 | -0.27 |
| 2021 | -1.40 | 0.29 | -0.15 | 0.29 | -0.15 | 0.29 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.25

- Top 1% of name-days: -544% of the gross P&L (36% of the absolute contributions); top 10 names: 36%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.42% against 0.65%).
- Against the market: long side -0.20% a year (Sharpe -0.13), short side 0.86% (Sharpe 0.27; positive = its names lagged the market); long share -31%. Raw: long 5.81%, short -5.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.35% | 0.30 | 0.14 |
| mid | 78% | 0.51% | 0.32 | 0.20 |
| high | -32% | -0.21% | -0.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.198% | 30.4% | 1078 |
| AVXS@2016-02-11 | AVXS | -0.138% | -21.1% | 53 |
| AERI@2013-10-25 | AERI | -0.110% | -16.8% | 1001 |
| PCG@2004-01-02 | PCG | 0.105% | 16.1% | 1641 |
| AVII@2004-01-02 | SRPT | -0.102% | -15.6% | 1464 |
| MTDR@2012-02-02 | MTDR | 0.099% | 15.1% | 1128 |
| VCG@2005-02-09 | WIN | 0.094% | 14.5% | 791 |
| TWTR@2013-11-07 | TWTR | 0.091% | 13.9% | 1078 |
| BE@2018-07-25 | BE | -0.087% | -13.4% | 541 |
| APA@2004-01-02 | APA | 0.085% | 13.1% | 1620 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.02504 | -68.8% | 1.7223% | 26.5% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.01813 | 81.6% | -1.4792% | -22.7% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.02254 | 50.0% | -1.1280% | -17.3% |  |
| 2015-06-23 | GDOT@2010-07-22 | GDOT | -0.02185 | 40.6% | -0.8864% | -13.6% |  |
| 2018-04-16 | ACIA@2016-05-13 | ACIA | -0.02046 | -36.0% | 0.7359% | 11.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00876 | -81.2% | 0.7111% | 10.9% | yes |
| 2021-01-08 | AVII@2004-01-02 | SRPT | -0.01234 | -51.3% | 0.6328% | 9.7% |  |
| 2019-08-02 | BL@2016-10-28 | BL | -0.01901 | 31.7% | -0.6018% | -9.3% |  |
| 2015-04-28 | TWTR@2013-11-07 | TWTR | -0.02614 | -18.2% | 0.4751% | 7.3% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | -0.00762 | 62.1% | -0.4733% | -7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | -0.49 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **92,115**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
