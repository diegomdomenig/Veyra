# r2_fq86_fscore__small

The F-score outside the 1,000 largest names only (variant c).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.01 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.30 / 0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -861% / 12% / -46% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.75 |
| IC t-stat (Newey-West, 10 lags) | 5.19 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 5.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.38 |
| annual return, net of 5 bps | -0.75% |
| daily turnover | 6.0% |
| cost-model cost a year | 3.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / -0.40% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | -0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | -0.08 |
| residual Sharpe after momentum and reversal | -0.01 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.11 |
| rank IC x 100 | 0.35 | 0.45 |
| IC t-stat | 5.19 | 5.27 |
| P&L t-stat, gross, unsmoothed | 0.30 | -0.23 |
| Sharpe, gross, best-net half-life | 0.10 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.35 |
| best-net half-life | 0 | 0 |
| style R² | 0.38 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **-0.01** | 0.12 | 0.03 | 0.04 |
| unsmoothed (h0) | 0.10 | -0.01 | 0.12 | 0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.14 | -0.29 | -0.03 | 0.07 | -0.22 | 0.16 | -0.05 | -0.05 | 0.22 | 0.07 | 0.05 | 0.46 | 0.09 | -0.01 | 0.38 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.10 | -0.75% | 0.76% | 6.0% |
| 2 | -0.30 | -0.00 | -0.78% | 0.53% | 4.2% |
| 5 | -0.31 | -0.03 | -0.80% | 0.46% | 3.7% |
| 10 | -0.31 | -0.05 | -0.80% | 0.42% | 3.4% |
| 20 | -0.31 | -0.06 | -0.79% | 0.39% | 3.1% |
| 40 | -0.33 | -0.08 | -0.82% | 0.36% | 2.9% |
| 60 | -0.33 | -0.10 | -0.85% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.33 | 0.30 | 0.30 | 0.29 | 0.28 | 0.29 | 0.29 | 0.27 | 0.26 | 0.27 | 0.28 | 0.27 | 0.28 | 0.26 | 0.26 | 0.26 | 0.26 | 0.26 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | -0.89 | -1.45 | -0.89 | -1.45 | -0.89 | -1.45 |
| 2013 | 0.40 | 0.78 | 0.24 | 0.78 | 0.24 | 0.78 | 0.24 |
| 2014 | 0.53 | 0.74 | 0.36 | 0.74 | 0.36 | 0.74 | 0.36 |
| 2015 | 0.39 | 0.52 | 0.13 | 0.52 | 0.13 | 0.52 | 0.13 |
| 2016 | 0.52 | 0.37 | -0.03 | 0.37 | -0.03 | 0.37 | -0.03 |
| 2017 | 0.36 | -0.59 | -1.05 | -0.59 | -1.05 | -0.59 | -1.05 |
| 2018 | 0.53 | 0.66 | 0.25 | 0.66 | 0.25 | 0.66 | 0.25 |
| 2019 | -0.04 | -1.13 | -1.58 | -1.13 | -1.58 | -1.13 | -1.58 |
| 2020 | -0.23 | -1.40 | -1.68 | -1.40 | -1.68 | -1.40 | -1.68 |
| 2021 | 0.80 | 2.18 | 1.86 | 2.18 | 1.86 | 2.18 | 1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: -861% of the gross P&L (12% of the absolute contributions); top 10 names: -46%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.74% against 0.26%).
- Against the market: long side 0.61% a year (Sharpe 0.22), short side -0.40% (Sharpe -0.13; positive = its names lagged the market); long share 302%. Raw: long 8.48%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 204% | 0.52% | 0.28 | 0.63 |
| mid | -13% | -0.03% | -0.02 | 0.33 |
| high | -91% | -0.23% | -0.38 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LE@2014-04-07 | LE | 0.089% | 34.7% | 1689 |
| PI@2016-07-21 | PI | -0.072% | -27.9% | 1103 |
| CONN@2004-01-02 | CONN | -0.070% | -27.3% | 1870 |
| ALNY@2004-05-28 | ALNY | -0.067% | -26.0% | 377 |
| TROX@2012-06-18 | TROX | 0.064% | 25.1% | 1256 |
| AMHC@2004-01-02 | TVTY | -0.063% | -24.6% | 2403 |
| STRP@2013-08-01 |  | -0.062% | -24.1% | 562 |
| REGI@2012-01-19 | REGI | 0.061% | 23.7% | 2094 |
| FLGT@2016-09-29 | FLGT | 0.061% | 23.7% | 441 |
| AVII@2004-01-02 | SRPT | -0.060% | -23.4% | 1222 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00292 | 171.6% | -0.5014% | -19.6% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00931 | -48.6% | -0.4523% | -17.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00159 | 281.1% | -0.4455% | -17.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00196 | 199.7% | -0.3917% | -15.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00123 | 295.4% | -0.3628% | -14.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00357 | -92.8% | 0.3310% | 12.9% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00202 | 151.2% | -0.3055% | -11.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00320 | 91.1% | 0.2917% | 11.4% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00300 | 80.4% | -0.2415% | -9.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00246 | 97.6% | -0.2406% | -9.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.48 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **82,574**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
