# r2_fl91_declaration_delay__noreg

FL91 dividend declaration delay: for every payer with an E (no regularity filter), E = the same quarter's declaration date last year + 364 days; with no new dividend record known, -1 from the first session after E + 7 days and -2 after E + 30, ending when a record is known or 63 sessions after the flag starts; members only, others 0, sessions with no live name NaN.

Family FL, catalogue idea FL91; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.36 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.41 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -196% / 46% / -56% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0045 / -0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.04% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.20 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.24 | 0.12 |
| residual Sharpe after momentum and reversal | 0.36 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.23 |
| rank IC x 100 | 0.29 | -0.04 |
| IC t-stat | 1.40 | -0.24 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.40 |
| Sharpe, gross, best-net half-life | 0.31 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.12 |
| best-net half-life | 10 | 10 |
| style R² | 0.08 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.36 | **0.36** | 0.13 | -0.07 | 0.03 |
| unsmoothed (h0) | 0.24 | 0.28 | 0.10 | -0.11 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.01 | 0.06 | 0.03 | 0.00 | -0.07 | 0.20 | 0.04 | 0.16 | 0.02 | -0.16 | -0.11 | -0.09 | -0.07 | 0.09 | 0.08 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.24 | -1.76% | 2.53% | 20.1% |
| 2 | -0.06 | 0.36 | -0.23% | 1.41% | 11.2% |
| 5 | 0.01 | 0.35 | 0.02% | 1.00% | 7.9% |
| 10 | 0.01 | 0.31 | 0.04% | 0.76% | 6.0% |
| 20 | -0.02 | 0.23 | -0.06% | 0.57% | 4.5% |
| 40 | -0.11 | 0.11 | -0.35% | 0.45% | 3.6% |
| 60 | -0.24 | -0.04 | -0.75% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.19 | 0.27 | 0.37 | 0.36 | 0.13 | 0.20 | 0.19 | 0.33 | 0.40 | 0.31 | 0.23 | 0.31 | 0.35 | 0.35 | 0.42 | 0.40 | 0.29 | 0.29 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 7.18 | 0.69 | 0.49 | 1.42 | 1.23 | 0.13 | -0.02 |
| 2013 | -1.65 | -1.36 | -1.55 | -1.61 | -1.97 | -1.12 | -1.31 |
| 2014 | 0.99 | 1.74 | 1.14 | 1.02 | 0.04 | 2.51 | 2.12 |
| 2015 | 0.83 | 1.13 | 0.52 | 0.84 | -0.08 | 0.63 | 0.19 |
| 2016 | -0.14 | 1.19 | 0.68 | 1.21 | 0.43 | 0.62 | 0.25 |
| 2017 | 1.16 | -0.33 | -0.82 | -0.64 | -1.51 | -0.45 | -0.73 |
| 2018 | 0.33 | -0.60 | -1.15 | -0.30 | -1.13 | -1.08 | -1.50 |
| 2019 | -1.33 | -0.06 | -0.50 | 0.15 | -0.56 | -0.15 | -0.45 |
| 2020 | -0.12 | 1.72 | 1.42 | 0.83 | 0.37 | 1.75 | 1.52 |
| 2021 | 1.31 | 0.30 | -0.32 | 0.70 | -0.30 | 0.18 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.36

- Top 1% of name-days: -196% of the gross P&L (46% of the absolute contributions); top 10 names: -56%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 1.54% against 1.39%).
- Against the market: long side 0.63% a year (Sharpe 0.26), short side 0.56% (Sharpe 0.12; positive = its names lagged the market); long share 53%. Raw: long 6.65%, short -5.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.45% | 0.19 | 0.25 |
| mid | 7% | 0.10% | 0.03 | 0.28 |
| high | 60% | 0.84% | 0.41 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAY@2014-10-10 | PLAY | -0.356% | -25.6% | 1574 |
| BNN@2004-01-02 | BAM | -0.331% | -23.8% | 2129 |
| MW@2004-01-02 | TLRD | -0.283% | -20.4% | 1560 |
| OLG@2004-01-02 | BRS | -0.228% | -16.4% | 1354 |
| BTU@2017-04-04 | BTU | 0.227% | 16.4% | 631 |
| GPRE@2006-03-15 | GPRE | -0.212% | -15.3% | 1836 |
| GVA@2004-01-02 | GVA | 0.207% | 14.9% | 2129 |
| DB@2004-01-02 | DB | 0.199% | 14.3% | 2129 |
| PLCE@2004-01-02 | PLCE | -0.184% | -13.2% | 2129 |
| CHGO@2004-01-02 | BJRI | 0.179% | 12.9% | 2129 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-10-09 | MW@2004-01-02 | MW | -0.14703 | 27.8% | -4.0846% | -29.5% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | -0.03153 | 57.1% | -1.8015% | -13.0% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.04065 | 43.0% | -1.7475% | -12.6% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.04733 | -36.5% | 1.7286% | 12.5% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.04462 | -38.2% | 1.7037% | 12.3% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.02120 | 76.6% | -1.6237% | -11.7% |  |
| 2013-03-05 | BGS@2007-05-23 | BGS | -0.35934 | 4.4% | -1.5749% | -11.4% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.03884 | 35.3% | -1.3704% | -9.9% |  |
| 2020-03-13 | BTU@2017-04-04 | BTU | -0.03770 | 35.3% | -1.3298% | -9.6% |  |
| 2017-04-18 | GNC@2011-04-01 | GNC | -0.05150 | 24.7% | -1.2732% | -9.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -352% of the gross P&L (48% of the absolute contributions); top 10 names: -77%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.24% against 0.98%).
- Against the market: long side 0.63% a year (Sharpe 0.25), short side 0.15% (Sharpe 0.03; positive = its names lagged the market); long share 80%. Raw: long 6.66%, short -5.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.40% | 0.16 | 0.25 |
| mid | -1% | -0.01% | -0.00 | 0.28 |
| high | 61% | 0.59% | 0.28 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLAY@2014-10-10 | PLAY | -0.522% | -53.2% | 1574 |
| BNN@2004-01-02 | BAM | -0.321% | -32.8% | 2117 |
| GVA@2004-01-02 | GVA | 0.266% | 27.1% | 2117 |
| BTU@2017-04-04 | BTU | 0.250% | 25.5% | 631 |
| MW@2004-01-02 | TLRD | -0.227% | -23.1% | 1548 |
| DB@2004-01-02 | DB | 0.203% | 20.7% | 2117 |
| SIG@2004-11-16 | SIG | -0.201% | -20.5% | 2117 |
| OLG@2004-01-02 | BRS | -0.198% | -20.2% | 1342 |
| GPRE@2006-03-15 | GPRE | -0.196% | -20.0% | 1836 |
| CHGO@2004-01-02 | BJRI | 0.189% | 19.3% | 2117 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.04409 | 76.6% | -3.3767% | -34.5% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.10508 | 27.8% | -2.9191% | -29.8% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | -0.03732 | 57.1% | -2.1321% | -21.8% |  |
| 2020-03-19 | BYD@2004-01-02 | BYD | -0.04479 | 43.0% | -1.9254% | -19.7% |  |
| 2020-03-16 | CHGO@2004-01-02 | BJRI | -0.04518 | -36.5% | 1.6500% | 16.9% |  |
| 2020-03-18 | CHGO@2004-01-02 | BJRI | -0.03994 | -38.2% | 1.5250% | 15.6% |  |
| 2016-08-05 | CPSI@2004-01-02 | CPSI | -0.04791 | -29.7% | 1.4252% | 14.6% |  |
| 2020-03-13 | BTU@2017-04-04 | BTU | -0.03782 | 35.3% | -1.3339% | -13.6% |  |
| 2020-03-24 | CHGO@2004-01-02 | BJRI | -0.03749 | 35.3% | -1.3227% | -13.5% |  |
| 2020-03-16 | BYD@2004-01-02 | BYD | -0.04446 | -29.3% | 1.3043% | 13.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.20 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **75,462**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
