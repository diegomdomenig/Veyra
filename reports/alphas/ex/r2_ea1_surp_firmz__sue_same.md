# r2_ea1_surp_firmz__sue_same

EA1 control: the SEC seasonal surprise eps_sue (decayed over 42 sessions) on exactly the names where the main score is live: is its lead the measure or the sample?.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 15% / -1% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 2.03 |
| IC t-stat (Newey-West, 10 lags) | 5.87 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0065 / 5.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.10% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.35 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.35 |
| residual Sharpe after momentum and reversal | 0.45 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.34 |
| rank IC x 100 | 0.46 | 0.53 |
| IC t-stat | 5.87 | 5.75 |
| P&L t-stat, gross, unsmoothed | 1.79 | 1.10 |
| Sharpe, gross, best-net half-life | 0.15 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.45** | 0.26 | -0.02 | 0.35 |
| unsmoothed (h0) | 0.55 | 0.45 | 0.26 | -0.02 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.21 | -0.02 | 0.02 | 0.00 | -0.04 | 0.58 | -0.02 | 0.18 | 0.21 | -0.21 | -0.25 | 0.01 | -0.12 | 0.29 | 0.46 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.55 | -0.88% | 1.77% | 14.1% |
| 2 | -0.39 | 0.35 | -0.75% | 1.18% | 9.3% |
| 5 | -0.37 | 0.21 | -0.67% | 0.81% | 6.4% |
| 10 | -0.36 | 0.09 | -0.65% | 0.58% | 4.6% |
| 20 | -0.32 | 0.05 | -0.59% | 0.45% | 3.6% |
| 40 | -0.23 | 0.10 | -0.43% | 0.38% | 3.0% |
| 60 | -0.16 | 0.15 | -0.30% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.42 | 0.39 | 0.38 | 0.33 | 0.34 | 0.34 | 0.34 | 0.34 | 0.35 | 0.33 | 0.31 | 0.33 | 0.31 | 0.32 | 0.29 | 0.25 | 0.25 | 0.26 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.30 | -0.34 | 0.30 | -0.34 | 0.88 | 0.62 |
| 2013 | 0.44 | 0.53 | -1.10 | 0.53 | -1.10 | -0.88 | -1.40 |
| 2014 | 0.47 | 1.34 | -0.33 | 1.34 | -0.33 | 1.18 | 0.60 |
| 2015 | 1.19 | 2.84 | 1.65 | 2.84 | 1.65 | 1.38 | 1.06 |
| 2016 | 0.35 | -0.72 | -2.01 | -0.72 | -2.01 | -0.81 | -1.13 |
| 2017 | 0.81 | 1.78 | 0.46 | 1.78 | 0.46 | 0.05 | -0.32 |
| 2018 | 0.24 | 0.47 | -0.93 | 0.47 | -0.93 | -0.61 | -1.02 |
| 2019 | 0.19 | 0.75 | -0.47 | 0.75 | -0.47 | -1.20 | -1.58 |
| 2020 | 0.01 | -1.15 | -1.69 | -1.15 | -1.69 | -0.39 | -0.60 |
| 2021 | 0.62 | 2.07 | 1.09 | 2.07 | 1.09 | 1.84 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -64% of the gross P&L (15% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.04% against 1.13%).
- Against the market: long side 1.13% a year (Sharpe 0.67), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 8.78%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.46% | 0.45 | 0.29 |
| mid | -12% | -0.13% | -0.12 | 0.31 |
| high | 71% | 0.80% | 0.70 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVAV@2007-01-23 | AVAV | -0.081% | -7.1% | 1484 |
| SIG@2004-11-16 | SIG | 0.062% | 5.5% | 1526 |
| AVII@2004-01-02 | SRPT | 0.060% | 5.3% | 1353 |
| ADBE@2004-01-02 | ADBE | 0.060% | 5.3% | 1606 |
| TIBX@2004-01-02 | TIBX | -0.059% | -5.2% | 378 |
| BF.B@2004-01-02 | BF.B | -0.055% | -4.9% | 728 |
| UNFI@2004-01-02 | UNFI | 0.054% | 4.8% | 748 |
| GME@2004-01-02 | GME | 0.053% | 4.7% | 1297 |
| MW@2004-01-02 | TLRD | -0.052% | -4.6% | 1189 |
| PSMT@2004-01-02 | PSMT | -0.049% | -4.4% | 1509 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00372 | 199.7% | 0.7423% | 6.6% |  |
| 2012-06-11 | CMTL@2004-01-02 | CMTL | -0.07359 | -9.3% | 0.6851% | 6.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00303 | 134.8% | 0.4092% | 3.6% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05206 | 7.6% | -0.3966% | -3.5% |  |
| 2012-06-12 | DBRN@2004-01-02 | ASNA | -0.05794 | 6.6% | -0.3840% | -3.4% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05120 | 7.3% | -0.3752% | -3.3% |  |
| 2012-06-11 | VRNT@2004-01-02 | VRNT | 0.10702 | -3.5% | -0.3744% | -3.3% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.03241 | -9.4% | -0.3038% | -2.7% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.04444 | -6.8% | 0.3022% | 2.7% |  |
| 2012-06-14 | BF.B@2004-01-02 | BF.B | -0.10285 | 2.9% | -0.3000% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.36 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **13,764**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
