# r2_fs90_fourteen_week_quarter__sic

As the main score, events only in SIC2 20, 35, 36 and 52-59 (catalogue).

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.23 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 93% / 61% / 50% |
| rank IC (1 session ahead), mean | -0.0053 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -1.67 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0214 / -0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.59 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 11.4% |
| cost-model cost a year | 10.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.95% / -0.02% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 52% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.30 |
| residual Sharpe after momentum and reversal | 0.23 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.37 |
| rank IC x 100 | -0.53 | 0.06 |
| IC t-stat | -1.67 | 0.39 |
| P&L t-stat, gross, unsmoothed | 0.59 | 0.93 |
| Sharpe, gross, best-net half-life | 0.17 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.20 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.23** | 0.03 | -0.15 | 0.00 |
| unsmoothed (h0) | 0.19 | 0.23 | 0.03 | -0.15 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.03 | -0.02 | 0.02 | -0.02 | -0.04 | 0.01 | 0.08 | -0.00 | 0.02 | 0.03 | -0.02 | 0.01 | -0.02 | -0.02 | 0.01 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.02 | 0.19 | 0.27% | 1.72% | 13.6% |
| 2 | 0.03 | 0.17 | 0.30% | 1.44% | 11.4% |
| 5 | 0.02 | 0.15 | 0.19% | 1.22% | 9.6% |
| 10 | -0.06 | 0.07 | -0.57% | 0.99% | 7.9% |
| 20 | -0.06 | 0.08 | -0.40% | 0.69% | 5.5% |
| 40 | -0.07 | 0.07 | -0.41% | 0.54% | 4.3% |
| 60 | -0.30 | -0.15 | -1.41% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.53 | -0.52 | -0.38 | -0.29 | -0.14 | -0.22 | -0.44 | -0.30 | -0.24 | -0.37 | -0.40 | -0.49 | -0.54 | -0.75 | -0.73 | -0.62 | -0.42 | -0.40 | -0.46 | -0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.81 | 2.18 | 1.94 | 2.18 | 1.94 | 1.76 | 1.57 |
| 2013 | 0.26 | 0.42 | 0.16 | 0.42 | 0.16 | 0.96 | 0.74 |
| 2014 | 0.11 | -1.09 | -1.16 | -1.09 | -1.16 | -1.15 | -1.21 |
| 2015 | -0.10 | 0.13 | -0.10 | 0.13 | -0.10 | 0.78 | 0.59 |
| 2016 | -0.18 | 0.51 | 0.37 | 0.51 | 0.37 | 0.15 | 0.03 |
| 2017 | -1.43 | 0.26 | 0.04 | 0.26 | 0.04 | -0.01 | -0.20 |
| 2018 | 0.31 | -0.40 | -0.54 | -0.40 | -0.54 | -0.34 | -0.46 |
| 2019 | -2.61 | -1.53 | -1.72 | -1.53 | -1.72 | -1.24 | -1.43 |
| 2020 | 1.20 | 1.89 | 1.73 | 1.89 | 1.73 | 1.43 | 1.30 |
| 2021 | -1.59 | 0.46 | 0.19 | 0.46 | 0.19 | 0.31 | 0.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: 93% of the gross P&L (61% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 2.76% against 2.12%).
- Against the market: long side 0.90% a year (Sharpe 0.13), short side 1.17% (Sharpe 0.12; positive = its names lagged the market); long share 44%. Raw: long 4.35%, short -2.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.65% | 0.08 | 0.14 |
| mid | -21% | -0.44% | -0.06 | 0.16 |
| high | 90% | 1.91% | 0.31 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IRF@2004-01-02 | IRF | -1.845% | -87.0% | 413 |
| DBRN@2004-01-02 | ASNA | -0.984% | -46.4% | 656 |
| WSM@2004-01-02 | WSM | 0.721% | 34.0% | 1298 |
| FSLR@2006-11-17 | FSLR | 0.714% | 33.7% | 1298 |
| FRGIV@2012-04-26 | FRGI | 0.674% | 31.8% | 787 |
| SONO@2018-08-02 | SONO | 0.653% | 30.8% | 340 |
| SGH@2017-05-24 | SGH | 0.577% | 27.2% | 435 |
| NTAP@2004-01-02 | NTAP | -0.569% | -26.9% | 1298 |
| TSN@2004-01-02 | TSN | 0.564% | 26.6% | 1298 |
| GMCR@2004-01-02 |  | 0.544% | 25.7% | 574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.37692 | 47.2% | -17.7957% | -84.0% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35087 | -29.9% | -10.5002% | -49.6% |  |
| 2020-03-19 | WSM@2004-01-02 | WSM | -0.34446 | 24.8% | -8.5385% | -40.3% |  |
| 2020-03-16 | WSM@2004-01-02 | WSM | -0.32230 | -21.7% | 6.9825% | 33.0% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 32.2% |  |
| 2012-11-28 | GMCR@2004-01-02 | GMCR | 0.21374 | 27.3% | 5.8399% | 27.6% |  |
| 2016-11-21 | TSN@2004-01-02 | TSN | -0.35427 | -14.5% | 5.1331% | 24.2% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.16710 | 29.8% | 4.9865% | 23.5% |  |
| 2017-02-28 | FRGIV@2012-04-26 | FRGI | -0.20847 | -23.5% | 4.9004% | 23.1% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.19137 | 23.5% | 4.5053% | 21.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.45 | -0.33 |

## Trials

Trials in this window, every evaluation counted: **61,840**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
