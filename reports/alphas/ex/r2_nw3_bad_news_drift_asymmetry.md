# r2_nw3_bad_news_drift_asymmetry

Asymmetric drift on hard news (catalogue variant a): a session k with a non-LIST CORP article (HARD), no NARROW earnings article on k or k-1 and |z[k]| >= 1 scores x = z[k] if negative, -0.5 z[k] if positive, held over rows k+1 .. k+10; standardised among the live event names.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 16% / 23% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.79 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.98 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.66% / 0.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.66 |
| residual Sharpe after momentum and reversal | 0.54 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.67 |
| rank IC x 100 | -0.03 | 0.05 |
| IC t-stat | -0.79 | 1.12 |
| P&L t-stat, gross, unsmoothed | 1.47 | 2.14 |
| Sharpe, gross, best-net half-life | -0.11 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.54** | 0.06 | -0.17 | 0.02 |
| unsmoothed (h0) | 0.46 | 0.54 | 0.06 | -0.17 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.05 | 0.25 | -0.01 | -0.02 | 0.16 | 0.32 | -0.02 | 0.11 | -0.09 | -0.17 | -0.11 | -0.17 | -0.12 | 0.19 | 0.17 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.46 | -2.91% | 5.06% | 40.1% |
| 2 | -0.57 | 0.17 | -2.52% | 3.03% | 24.1% |
| 5 | -0.75 | -0.10 | -2.70% | 2.08% | 16.5% |
| 10 | -0.81 | -0.25 | -2.40% | 1.40% | 11.1% |
| 20 | -0.73 | -0.27 | -1.84% | 0.91% | 7.3% |
| 40 | -0.56 | -0.18 | -1.29% | 0.63% | 5.0% |
| 60 | -0.46 | -0.11 | -1.03% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | 0.01 | -0.00 | -0.02 | -0.03 | -0.08 | -0.06 | -0.07 | -0.04 | -0.03 | -0.04 | -0.08 | -0.05 | -0.07 | -0.02 | -0.03 | -0.03 | -0.00 | -0.04 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.21 | -1.31 | -0.21 | -1.31 | 0.20 | -0.20 |
| 2013 | 0.06 | 1.25 | -0.07 | 1.25 | -0.07 | 0.89 | 0.46 |
| 2014 | -0.20 | -1.41 | -2.83 | -1.41 | -2.83 | -2.06 | -2.44 |
| 2015 | 0.16 | 0.75 | -0.58 | 0.75 | -0.58 | -0.15 | -0.52 |
| 2016 | -0.02 | 0.81 | -0.34 | 0.81 | -0.34 | -0.49 | -0.91 |
| 2017 | 0.01 | 0.35 | -0.68 | 0.35 | -0.68 | 0.99 | 0.60 |
| 2018 | -0.09 | -1.61 | -2.57 | -1.61 | -2.57 | -0.18 | -0.52 |
| 2019 | -0.11 | 0.68 | -0.29 | 0.68 | -0.29 | -0.66 | -1.00 |
| 2020 | 0.13 | 2.06 | 1.33 | 2.06 | 1.33 | -0.20 | -0.53 |
| 2021 | -0.10 | 1.00 | 0.22 | 1.00 | 0.22 | 0.68 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 3% of the gross P&L (16% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.06% against 2.40%).
- Against the market: long side -0.64% a year (Sharpe -0.16), short side 3.06% (Sharpe 0.65; positive = its names lagged the market); long share -27%. Raw: long 7.21%, short -4.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 108% | 2.59% | 0.85 | 0.23 |
| mid | 39% | 0.93% | 0.27 | 0.30 |
| high | -47% | -1.12% | -0.36 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARQL@2004-01-02 | ARQL | 0.262% | 10.9% | 29 |
| PTCT@2013-06-20 | PTCT | 0.258% | 10.8% | 303 |
| CCXI@2012-02-08 | CCXI | 0.227% | 9.4% | 43 |
| PBYI@2012-10-19 | PBYI | -0.211% | -8.8% | 261 |
| ARCT@2017-11-16 | ARCT | 0.210% | 8.7% | 52 |
| PRTA@2012-12-21 | PRTA | -0.204% | -8.5% | 203 |
| SABR@2014-04-17 | SABR | 0.202% | 8.4% | 166 |
| HZNP@2011-07-28 | HZNP | -0.186% | -7.8% | 347 |
| DRNA@2014-01-30 | DRNA | 0.182% | 7.6% | 100 |
| MMR@2004-01-02 |  | -0.175% | -7.3% | 74 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.04197 | -61.9% | 2.5998% | 10.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.02259 | 103.9% | 2.3463% | 9.8% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.03548 | 51.7% | -1.8347% | -7.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.02034 | 87.0% | -1.7693% | -7.4% |  |
| 2019-10-07 | AKCA@2017-07-14 | AKCA | -0.04449 | 31.3% | -1.3938% | -5.8% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | -0.03614 | 37.2% | -1.3455% | -5.6% |  |
| 2020-05-29 | ARVN@2018-09-27 | ARVN | -0.04975 | -25.8% | 1.2845% | 5.4% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | 0.03557 | 36.0% | 1.2791% | 5.3% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.03019 | -40.7% | 1.2278% | 5.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.01403 | 83.4% | 1.1700% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.08 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **33,070**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
