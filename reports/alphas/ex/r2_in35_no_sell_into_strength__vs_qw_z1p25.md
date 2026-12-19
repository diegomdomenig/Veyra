# r2_in35_no_sell_into_strength__vs_qw_z1p25

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.25 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; traded only among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no such sale is known since the window opened (the WINSTART session), -1 if one is.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.43 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.36 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 174% / 36% / 77% |
| rank IC (1 session ahead), mean | 0.0000 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 9.5% |
| cost-model cost a year | 4.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.10% / -0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.38 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.27 | 0.19 |
| residual Sharpe after momentum and reversal | 0.43 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.37 |
| rank IC x 100 | 0.00 | -0.05 |
| IC t-stat | 0.08 | -0.85 |
| P&L t-stat, gross, unsmoothed | 0.87 | 0.61 |
| Sharpe, gross, best-net half-life | 0.37 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.12 |
| best-net half-life | 10 | 10 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.37 | **0.43** | -0.09 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.27 | 0.28 | -0.05 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | -0.07 | 0.00 | -0.01 | -0.03 | -0.10 | 0.02 | -0.05 | 0.02 | 0.05 | 0.05 | 0.06 | 0.03 | -0.07 | 0.02 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 0.27 | -4.79% | 5.85% | 46.4% |
| 2 | -0.81 | -0.14 | -3.53% | 2.73% | 21.6% |
| 5 | -0.48 | 0.01 | -2.00% | 1.81% | 14.4% |
| 10 | 0.02 | 0.37 | 0.08% | 1.20% | 9.5% |
| 20 | -0.05 | 0.23 | -0.17% | 0.76% | 6.1% |
| 40 | -0.28 | 0.04 | -0.64% | 0.49% | 3.9% |
| 60 | -0.41 | -0.09 | -0.85% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.00 | 0.00 | 0.01 | -0.01 | -0.01 | -0.06 | -0.05 | -0.06 | -0.07 | -0.08 | -0.05 | -0.08 | -0.04 | -0.07 | -0.02 | 0.03 | 0.04 | 0.02 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 1.17 | 0.84 | 0.22 | -1.26 | 1.17 | 0.84 |
| 2013 | -0.06 | -0.55 | -0.93 | -0.31 | -1.72 | -0.55 | -0.93 |
| 2014 | 0.06 | 1.19 | 0.67 | 0.86 | -0.74 | 1.19 | 0.67 |
| 2015 | -0.12 | -0.18 | -0.71 | 0.84 | -0.79 | -0.18 | -0.71 |
| 2016 | 0.13 | 1.29 | 0.86 | -0.22 | -1.69 | 1.29 | 0.86 |
| 2017 | 0.10 | 0.71 | 0.32 | -0.73 | -1.99 | 0.71 | 0.32 |
| 2018 | 0.01 | -0.04 | -0.38 | 1.46 | -0.11 | -0.04 | -0.38 |
| 2019 | -0.13 | -1.32 | -1.70 | -1.03 | -2.56 | -1.32 | -1.70 |
| 2020 | -0.06 | -0.02 | -0.26 | 0.29 | -0.41 | -0.02 | -0.26 |
| 2021 | 0.23 | 1.08 | 0.81 | 1.63 | 0.83 | 1.08 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.37

- Top 1% of name-days: 174% of the gross P&L (36% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.46% against 1.51%).
- Against the market: long side 2.10% a year (Sharpe 0.47), short side -0.55% (Sharpe -0.13; positive = its names lagged the market); long share 136%. Raw: long 9.53%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 92% | 1.38% | 0.56 | 0.20 |
| mid | 6% | 0.09% | 0.03 | 0.29 |
| high | 2% | 0.04% | 0.02 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BMI@2004-01-02 | BMI | 0.505% | 33.5% | 1173 |
| NVCR@2015-10-02 | NVCR | -0.471% | -31.2% | 227 |
| HMSY@2004-01-02 | HMSY | 0.397% | 26.3% | 1439 |
| COHU@2004-01-02 | COHU | -0.354% | -23.4% | 205 |
| PRFT@2004-01-02 | PRFT | 0.294% | 19.5% | 131 |
| Z@2011-07-20 | Z | 0.292% | 19.3% | 994 |
| PNFP@2004-01-02 | PNFP | 0.273% | 18.1% | 420 |
| PANL@2004-01-02 | OLED | -0.272% | -18.0% | 1221 |
| SCL@2004-01-02 | SCL | 0.263% | 17.4% | 1764 |
| FRX@2004-01-02 |  | 0.234% | 15.5% | 263 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-04 | PRFT@2004-01-02 | PRFT | 0.13737 | 13.3% | 1.8315% | 12.1% |  |
| 2018-08-03 | HMSY@2004-01-02 | HMSY | 0.11036 | 16.3% | 1.7935% | 11.9% |  |
| 2021-03-24 | PACB@2010-10-27 | PACB | -0.16495 | -9.3% | 1.5303% | 10.1% |  |
| 2020-12-03 | COHU@2004-01-02 | COHU | -0.10194 | 14.6% | -1.4863% | -9.9% |  |
| 2021-01-15 | BMI@2004-01-02 | BMI | 0.17888 | -7.8% | -1.3959% | -9.3% |  |
| 2021-01-06 | PNFP@2004-01-02 | PNFP | 0.14649 | 9.3% | 1.3568% | 9.0% |  |
| 2012-05-08 | MAKO@2008-02-14 | MAKO | -0.03689 | -36.5% | 1.3482% | 8.9% |  |
| 2021-03-24 | NANO@2004-01-02 | ONTO | 0.28022 | 4.4% | 1.2248% | 8.1% |  |
| 2021-03-26 | NANO@2004-01-02 | ONTO | 0.18302 | 6.6% | 1.2069% | 8.0% |  |
| 2016-10-28 | LOGM@2009-07-01 | LOGM | 0.13637 | 8.5% | 1.1591% | 7.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 124% of the gross P&L (15% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.18% against 1.23%).
- Against the market: long side 0.85% a year (Sharpe 0.18), short side 0.49% (Sharpe 0.11; positive = its names lagged the market); long share 63%. Raw: long 6.37%, short -5.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.25% | 0.08 | 0.14 |
| mid | 45% | 0.56% | 0.19 | 0.21 |
| high | 34% | 0.42% | 0.15 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAM@2004-01-02 | SAM | 0.354% | 28.7% | 73 |
| BMI@2004-01-02 | BMI | 0.339% | 27.5% | 112 |
| IIVI@2004-01-02 | IIVI | -0.334% | -27.1% | 57 |
| NANO@2004-01-02 | ONTO | 0.296% | 24.0% | 28 |
| PNFP@2004-01-02 | PNFP | 0.271% | 22.0% | 34 |
| COHU@2004-01-02 | COHU | -0.232% | -18.9% | 54 |
| BRKL@2004-01-02 | BRKL | -0.209% | -16.9% | 29 |
| HMSY@2004-01-02 | HMSY | 0.207% | 16.8% | 60 |
| PRFT@2004-01-02 | PRFT | 0.200% | 16.2% | 62 |
| CBU@2004-01-02 | CBU | 0.195% | 15.9% | 156 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-24 | IIVI@2004-01-02 | IIVI | -0.28262 | 14.8% | -4.1853% | -34.1% |  |
| 2021-01-06 | PNFP@2004-01-02 | PNFP | 0.20436 | 9.3% | 1.8929% | 15.4% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | -0.03758 | -48.9% | 1.8364% | 14.9% |  |
| 2019-06-03 | MLAB@2004-01-02 | MLAB | 0.06273 | -25.7% | -1.6137% | -13.1% |  |
| 2020-02-26 | FRPT@2014-11-07 | FRPT | 0.16992 | -9.3% | -1.5867% | -12.9% |  |
| 2016-05-27 | MKTO@2013-05-17 | MKTO | -0.13596 | 11.3% | -1.5368% | -12.5% |  |
| 2021-03-24 | PACB@2010-10-27 | PACB | -0.16495 | -9.3% | 1.5303% | 12.5% |  |
| 2015-03-02 | FSL@2011-05-26 | FSL | 0.12319 | 11.8% | 1.4499% | 11.8% |  |
| 2013-11-01 | PSMT@2004-01-02 | PSMT | 0.24350 | 5.9% | 1.4477% | 11.8% |  |
| 2021-03-26 | NANO@2004-01-02 | ONTO | 0.20477 | 6.6% | 1.3504% | 11.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.06 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **74,741**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
