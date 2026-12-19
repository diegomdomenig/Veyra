# r2_nw39_channel_reaction_drift__all12

Unsigned continuation on all 12 groups: +z[k] for a FOC article in any group (GUID not earnings), |z| >= 0.5, decayed over rows k+1 .. k+10.

Family NW, catalogue idea NW39; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 16% / -12% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.71 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.97% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.27% / 0.13% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.25 |
| residual Sharpe after momentum and reversal | 0.56 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.27 |
| rank IC x 100 | 0.08 | 0.08 |
| IC t-stat | 1.71 | 1.58 |
| P&L t-stat, gross, unsmoothed | 0.64 | 0.78 |
| Sharpe, gross, best-net half-life | -0.08 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.56** | 0.05 | -0.51 | 0.17 |
| unsmoothed (h0) | 0.21 | 0.56 | 0.05 | -0.51 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.22 | -0.00 | 0.10 | -0.06 | -0.05 | 0.44 | 0.10 | 0.13 | 0.20 | -0.17 | -0.16 | -0.09 | -0.07 | 0.13 | 0.26 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | 0.21 | -4.98% | 5.68% | 45.1% |
| 2 | -0.79 | 0.17 | -2.85% | 3.22% | 25.6% |
| 5 | -0.85 | -0.04 | -2.48% | 2.12% | 16.8% |
| 10 | -0.86 | -0.18 | -2.12% | 1.42% | 11.3% |
| 20 | -0.73 | -0.19 | -1.59% | 0.93% | 7.4% |
| 40 | -0.56 | -0.11 | -1.12% | 0.66% | 5.2% |
| 60 | -0.48 | -0.08 | -0.97% | 0.56% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.12 | 0.08 | 0.04 | 0.04 | 0.04 | 0.05 | 0.03 | -0.01 | -0.02 | 0.02 | -0.01 | 0.01 | -0.00 | -0.02 | -0.01 | 0.05 | 0.03 | 0.02 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | -0.24 | -1.79 | -0.24 | -1.79 | 0.36 | -0.09 |
| 2013 | 0.11 | -0.10 | -1.90 | -0.10 | -1.90 | 0.67 | 0.18 |
| 2014 | -0.03 | 0.33 | -1.47 | 0.33 | -1.47 | -1.01 | -1.45 |
| 2015 | 0.21 | -0.56 | -1.94 | -0.56 | -1.94 | -0.31 | -0.75 |
| 2016 | 0.02 | -0.06 | -1.47 | -0.06 | -1.47 | -1.11 | -1.60 |
| 2017 | -0.03 | 1.83 | 0.40 | 1.83 | 0.40 | 1.77 | 1.32 |
| 2018 | 0.06 | -0.65 | -2.04 | -0.65 | -2.04 | 1.11 | 0.68 |
| 2019 | 0.15 | 0.43 | -0.73 | 0.43 | -0.73 | 0.32 | -0.10 |
| 2020 | 0.09 | -0.40 | -1.23 | -0.40 | -1.23 | -1.75 | -2.08 |
| 2021 | 0.18 | 1.61 | 0.46 | 1.61 | 0.46 | 0.11 | -0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: -19% of the gross P&L (16% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.99% against 0.95%).
- Against the market: long side -0.32% a year (Sharpe -0.09), short side 1.26% (Sharpe 0.33; positive = its names lagged the market); long share -34%. Raw: long 7.56%, short -6.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 0.86% | 0.37 | 0.22 |
| mid | 31% | 0.30% | 0.10 | 0.29 |
| high | -22% | -0.21% | -0.08 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | 0.404% | 42.5% | 106 |
| OMER@2009-10-08 | OMER | -0.209% | -22.0% | 434 |
| PCG@2004-01-02 | PCG | -0.197% | -20.7% | 643 |
| GME@2004-01-02 | GME | 0.168% | 17.6% | 315 |
| MMR@2004-01-02 | MMR | -0.141% | -14.8% | 56 |
| VVUS@2004-01-02 | VVUS | -0.136% | -14.3% | 238 |
| MNK@2013-07-01 | MNK | 0.130% | 13.7% | 485 |
| EQT@2004-01-02 | EQT | -0.129% | -13.6% | 361 |
| ZFGN@2014-06-19 | ZFGN | -0.126% | -13.2% | 40 |
| ANAC@2010-11-24 | ANAC | 0.123% | 12.9% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.03394 | 57.0% | 1.9341% | 20.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.02258 | 74.6% | -1.6842% | -17.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.01892 | 87.0% | -1.6464% | -17.3% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02137 | 73.9% | 1.5780% | 16.6% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.01760 | 77.5% | -1.3645% | -14.4% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.01827 | -61.9% | 1.1317% | 11.9% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.01834 | 57.0% | -1.0451% | -11.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.01067 | 92.7% | 0.9892% | 10.4% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.01911 | -50.7% | -0.9689% | -10.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00982 | 96.0% | -0.9421% | -9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.00 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **77,408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
