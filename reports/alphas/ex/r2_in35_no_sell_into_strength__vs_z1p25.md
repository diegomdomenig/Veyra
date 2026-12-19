# r2_in35_no_sell_into_strength__vs_z1p25

IN35: the price is up, the window is open, and the usual sellers are absent. (i) at least 3 distinct officers or directors (people) with a sale (code S, VLINK excluded) known in each of the 3 previous years; (ii) Z(t - 63, t - 1) >= 1.25 (industry-relative log return over sigma63 sqrt(63)); (iii) the firm's usual trading window (catalogue I11: the densest run of its insiders' non-plan trade days by session of the quarter, over 12 previous quarters) opened 10 to 40 sessions before t; traded only among names meeting (i)-(iii) (at most 40 sessions of a run): +1 if no such sale is known in the last 40 sessions, -1 if one is.

Family IN, catalogue idea IN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.26** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.33 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.26 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 217% / 37% / 173% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0028 / -0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.68 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.44% |
| daily turnover | 9.6% |
| cost-model cost a year | 4.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.83% / -0.78% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.26 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.22 | -0.10 |
| residual Sharpe after momentum and reversal | 0.33 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.26 |
| rank IC x 100 | -0.02 | -0.04 |
| IC t-stat | -0.39 | -0.78 |
| P&L t-stat, gross, unsmoothed | -0.68 | -0.33 |
| Sharpe, gross, best-net half-life | 0.26 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.02 |
| best-net half-life | 10 | 40 |
| style R² | 0.03 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.26 | **0.33** | -0.10 | -0.04 | 0.02 |
| unsmoothed (h0) | -0.22 | -0.18 | -0.07 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.06 | -0.04 | -0.03 | 0.01 | -0.04 | -0.11 | 0.02 | -0.09 | 0.03 | 0.06 | 0.05 | 0.07 | 0.03 | -0.09 | 0.03 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.60 | -0.22 | -7.06% | 5.94% | 47.1% |
| 2 | -1.09 | -0.41 | -4.70% | 2.76% | 21.9% |
| 5 | -0.74 | -0.24 | -3.05% | 1.83% | 14.5% |
| 10 | -0.11 | 0.26 | -0.44% | 1.21% | 9.6% |
| 20 | -0.23 | 0.08 | -0.73% | 0.76% | 6.0% |
| 40 | -0.15 | 0.16 | -0.37% | 0.51% | 4.0% |
| 60 | -0.26 | 0.05 | -0.57% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.02 | -0.02 | -0.01 | -0.02 | -0.02 | -0.04 | -0.05 | -0.04 | -0.05 | -0.03 | -0.05 | -0.00 | -0.07 | 0.00 | 0.06 | 0.01 | 0.06 | -0.09 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | 0.72 | 0.38 | 0.14 | -1.39 | 0.72 | 0.38 |
| 2013 | 0.03 | -1.02 | -1.39 | -1.39 | -2.94 | -1.02 | -1.39 |
| 2014 | 0.09 | 1.72 | 1.23 | 0.57 | -1.10 | 1.72 | 1.23 |
| 2015 | -0.20 | 0.18 | -0.34 | 0.44 | -1.25 | 0.18 | -0.34 |
| 2016 | 0.14 | 1.65 | 1.18 | -0.57 | -2.02 | 1.65 | 1.18 |
| 2017 | -0.11 | 0.84 | 0.39 | -1.74 | -3.20 | 0.84 | 0.39 |
| 2018 | 0.09 | 0.66 | 0.34 | 1.08 | -0.35 | 0.66 | 0.34 |
| 2019 | -0.18 | -1.46 | -1.80 | -0.85 | -2.27 | -1.46 | -1.80 |
| 2020 | 0.01 | -0.01 | -0.23 | 0.17 | -0.46 | -0.01 | -0.23 |
| 2021 | 0.27 | -0.09 | -0.45 | 0.29 | -0.77 | -0.09 | -0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.26

- Top 1% of name-days: 217% of the gross P&L (37% of the absolute contributions); top 10 names: 173%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 1.00% against 1.00%).
- Against the market: long side 1.83% a year (Sharpe 0.43), short side -0.78% (Sharpe -0.20; positive = its names lagged the market); long share 175%. Raw: long 8.71%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 153% | 1.53% | 0.62 | 0.19 |
| mid | -129% | -1.29% | -0.51 | 0.29 |
| high | 76% | 0.76% | 0.32 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HMSY@2004-01-02 | HMSY | 0.538% | 53.6% | 1439 |
| FRX@2004-01-02 |  | 0.309% | 30.7% | 263 |
| Z@2011-07-20 | Z | 0.282% | 28.1% | 973 |
| PANL@2004-01-02 | OLED | -0.270% | -26.9% | 1221 |
| BMI@2004-01-02 | BMI | 0.262% | 26.1% | 1167 |
| FRPT@2014-11-07 | FRPT | -0.234% | -23.4% | 332 |
| TIVO@2004-01-02 | TIVO | 0.227% | 22.7% | 1071 |
| IPAR@2004-01-02 | IPAR | 0.217% | 21.6% | 1444 |
| RNG@2013-09-27 | RNG | 0.208% | 20.7% | 702 |
| EXTR@2004-01-02 | EXTR | 0.201% | 20.0% | 345 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-08-03 | HMSY@2004-01-02 | HMSY | 0.15301 | 16.3% | 2.4866% | 24.8% |  |
| 2021-01-15 | BMI@2004-01-02 | BMI | 0.24223 | -7.8% | -1.8902% | -18.9% |  |
| 2020-02-26 | FRPT@2014-11-07 | FRPT | 0.17087 | -9.3% | -1.5955% | -15.9% |  |
| 2014-02-18 | FRX@2004-01-02 | FRX | 0.05063 | 27.5% | 1.3935% | 13.9% |  |
| 2021-02-08 | BMI@2004-01-02 | BMI | 0.24224 | 5.4% | 1.3076% | 13.0% |  |
| 2020-03-02 | AAPL@2004-01-02 | AAPL | 0.13409 | 9.3% | 1.2484% | 12.5% |  |
| 2018-05-04 | GB@2004-01-02 | ITGR | 0.08718 | 14.2% | 1.2410% | 12.4% |  |
| 2012-05-08 | MAKO@2008-02-14 | MAKO | -0.03305 | -36.5% | 1.2080% | 12.0% |  |
| 2016-11-01 | JBSS@2004-01-02 | JBSS | 0.05718 | 21.0% | 1.1983% | 12.0% |  |
| 2021-01-06 | BMI@2004-01-02 | BMI | 0.22158 | 5.4% | 1.1940% | 11.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 39% of the gross P&L (16% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.94% against -0.96%).
- Against the market: long side -1.17% a year (Sharpe -0.25), short side 0.30% (Sharpe 0.07; positive = its names lagged the market); long share 134%. Raw: long 4.10%, short -5.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | -0.35% | -0.12 | 0.14 |
| mid | 77% | -0.75% | -0.25 | 0.20 |
| high | -13% | 0.13% | 0.05 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BRKL@2004-01-02 | BRKL | -0.278% | 28.8% | 29 |
| CBU@2004-01-02 | CBU | 0.277% | -28.8% | 153 |
| HMSY@2004-01-02 | HMSY | 0.254% | -26.4% | 58 |
| IIVI@2004-01-02 | IIVI | -0.249% | 25.8% | 57 |
| ZBRA@2004-01-02 | ZBRA | -0.232% | 24.1% | 209 |
| MLAB@2004-01-02 | MLAB | -0.221% | 22.9% | 36 |
| NVDA@2004-01-02 | NVDA | -0.209% | 21.7% | 159 |
| OII@2004-01-02 | OII | 0.201% | -20.9% | 39 |
| CMN@2004-01-02 | CMD | 0.200% | -20.7% | 131 |
| MU@2004-01-02 | MU | -0.184% | 19.1% | 64 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-01-24 | IIVI@2004-01-02 | IIVI | -0.15466 | 14.8% | -2.2904% | 23.8% |  |
| 2019-06-03 | MLAB@2004-01-02 | MLAB | 0.08130 | -25.7% | -2.0915% | 21.7% |  |
| 2015-07-29 | STRZA@2013-01-14 | STRZA | -0.19345 | -9.8% | 1.8883% | -19.6% |  |
| 2020-02-26 | FRPT@2014-11-07 | FRPT | 0.18870 | -9.3% | -1.7621% | 18.3% |  |
| 2016-05-27 | MKTO@2013-05-17 | MKTO | -0.14639 | 11.3% | -1.6547% | 17.2% |  |
| 2021-01-06 | BMI@2004-01-02 | BMI | 0.28414 | 5.4% | 1.5311% | -15.9% |  |
| 2020-03-02 | AAPL@2004-01-02 | AAPL | 0.14644 | 9.3% | 1.3634% | -14.2% |  |
| 2014-01-08 | FRX@2004-01-02 | FRX | 0.07530 | 17.9% | 1.3506% | -14.0% |  |
| 2016-10-07 | TSN@2004-01-02 | TSN | -0.14813 | -8.9% | 1.3204% | -13.7% |  |
| 2018-05-18 | CCMP@2004-01-02 | CCMP | 0.27797 | -4.7% | -1.2953% | 13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.09 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **74,657**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
