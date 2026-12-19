# r2_fc82_early_reporter_nowcast__comb_mkt

__comb (mean of the revenue and EPS nowcasts); neutralised to market + style.

Family FU-C, catalogue idea FC82; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 24% / -16% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 3.86 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0107 / 3.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / 0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 67% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.88.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.51 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.51 |
| residual Sharpe after momentum and reversal | 0.77 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.55 |
| rank IC x 100 | 0.32 | 0.33 |
| IC t-stat | 3.86 | 3.53 |
| P&L t-stat, gross, unsmoothed | 2.58 | 1.67 |
| Sharpe, gross, best-net half-life | 0.43 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.41 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.77** | 0.21 | -0.16 | 0.05 |
| unsmoothed (h0) | 0.76 | 0.77 | 0.21 | -0.16 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.10 | 0.04 | -0.04 | 0.06 | 0.48 | -0.03 | 0.42 | 0.04 | -0.37 | -0.35 | -0.24 | -0.24 | 0.34 | 0.41 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.13 | 0.76 | 0.79% | 3.78% | 30.0% |
| 2 | 0.08 | 0.57 | 0.40% | 2.42% | 19.2% |
| 5 | 0.03 | 0.53 | 0.13% | 1.79% | 14.2% |
| 10 | 0.04 | 0.48 | 0.13% | 1.30% | 10.3% |
| 20 | 0.17 | 0.43 | 0.54% | 0.59% | 4.7% |
| 40 | 0.21 | 0.43 | 0.67% | 0.43% | 3.4% |
| 60 | 0.18 | 0.38 | 0.58% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.25 | 0.25 | 0.16 | 0.15 | 0.13 | 0.10 | 0.08 | 0.05 | 0.06 | 0.14 | 0.11 | 0.16 | 0.21 | 0.21 | 0.22 | 0.17 | 0.18 | 0.13 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.70 | -0.06 | 0.70 | -0.06 | 1.30 | 1.02 |
| 2013 | 0.10 | 0.88 | -0.09 | 0.88 | -0.09 | 0.92 | 0.56 |
| 2014 | 0.15 | 1.22 | 0.24 | 1.22 | 0.24 | -0.09 | -0.43 |
| 2015 | 0.35 | -0.06 | -0.75 | -0.06 | -0.75 | 0.31 | 0.13 |
| 2016 | 0.00 | 1.06 | 0.39 | 1.06 | 0.39 | -1.57 | -1.76 |
| 2017 | 0.66 | 1.23 | 0.55 | 1.23 | 0.55 | 1.95 | 1.70 |
| 2018 | 0.31 | 0.64 | -0.16 | 0.64 | -0.16 | 2.65 | 2.37 |
| 2019 | 0.72 | 0.85 | 0.21 | 0.85 | 0.21 | 0.58 | 0.36 |
| 2020 | 0.84 | 0.83 | 0.47 | 0.83 | 0.47 | 1.06 | 0.90 |
| 2021 | 0.00 | 0.69 | 0.08 | 0.69 | 0.08 | -1.44 | -1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 61% of the gross P&L (24% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 5.06% against 4.73%).
- Against the market: long side 3.22% a year (Sharpe 0.69), short side 1.49% (Sharpe 0.29; positive = its names lagged the market); long share 68%. Raw: long 7.07%, short -2.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 1.07% | 0.32 | 0.21 |
| mid | 18% | 0.87% | 0.24 | 0.21 |
| high | 59% | 2.80% | 0.88 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HOME@2016-08-04 | HOME | -0.610% | -12.9% | 217 |
| GES@2004-01-02 | GES | -0.319% | -6.7% | 990 |
| RH@2012-11-02 | RH | 0.309% | 6.5% | 722 |
| CIEN@2004-01-02 | CIEN | 0.283% | 6.0% | 1107 |
| SWB@2004-01-02 |  | -0.223% | -4.7% | 888 |
| AIR@2004-01-02 | AIR | 0.212% | 4.5% | 25 |
| AMBA@2012-10-10 | AMBA | -0.205% | -4.3% | 744 |
| FNSR@2004-01-02 | FNSR | -0.192% | -4.0% | 732 |
| EXPR@2010-05-13 | EXPR | 0.182% | 3.9% | 174 |
| UNFI@2004-01-02 | UNFI | -0.181% | -3.8% | 1024 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | -0.05342 | 124.5% | -6.6501% | -14.1% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.04789 | 76.6% | 3.6678% | 7.8% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.03950 | -57.2% | -2.2582% | -4.8% |  |
| 2016-01-11 | SHLM@2004-01-02 | SHLM | -0.08755 | -24.9% | 2.1788% | 4.6% |  |
| 2020-03-18 | GES@2004-01-02 | GES | -0.04421 | -38.1% | 1.6834% | 3.6% |  |
| 2020-03-18 | HOME@2016-08-04 | HOME | 0.04753 | -34.8% | -1.6540% | -3.5% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.02648 | 62.1% | 1.6446% | 3.5% |  |
| 2020-03-19 | HOME@2016-08-04 | HOME | 0.04299 | 37.8% | 1.6267% | 3.4% |  |
| 2020-03-16 | PLAY@2014-10-10 | PLAY | 0.03122 | -45.7% | -1.4282% | -3.0% |  |
| 2020-03-23 | PLAY@2014-10-10 | PLAY | 0.04982 | 28.4% | 1.4123% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.25 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **90,379**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
