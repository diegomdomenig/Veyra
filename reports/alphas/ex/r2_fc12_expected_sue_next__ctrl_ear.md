# r2_fc12_expected_sue_next__ctrl_ear

Control: the earnings announcement premium. 1 for every name in the main's window (w = 15, F known), 0 for the other universe names, no position on sessions with fewer than 50 names in the window.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.10 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.16 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 345% / 24% / 219% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.15 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 78% |
| event IC (scored names only), mean / t-stat | 0.0091 / 2.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.92 |
| Sharpe, net, traded one session later | -0.49 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.80% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.36% / 0.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.22 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.07 | 0.14 |
| residual Sharpe after momentum and reversal | 0.10 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.25 |
| rank IC x 100 | -0.02 | 0.22 |
| IC t-stat | -0.15 | 1.48 |
| P&L t-stat, gross, unsmoothed | 0.20 | 0.38 |
| Sharpe, gross, best-net half-life | 0.03 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.45 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.28 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.16 | **0.10** | -0.01 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.07 | 0.02 | -0.00 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | -0.36 | -0.04 | 0.12 | -0.17 | -0.31 | 0.18 | -0.23 | 0.03 | 0.15 | 0.18 | 0.20 | 0.18 | -0.24 | 0.28 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.42 | 0.07 | -3.15% | 3.09% | 24.5% |
| 2 | -0.92 | 0.16 | -2.00% | 2.12% | 16.8% |
| 5 | -0.97 | 0.06 | -1.80% | 1.67% | 13.3% |
| 10 | -0.98 | 0.00 | -1.54% | 1.30% | 10.3% |
| 20 | -0.85 | -0.06 | -1.31% | 0.97% | 7.7% |
| 40 | -0.58 | -0.00 | -0.97% | 0.72% | 5.7% |
| 60 | -0.45 | 0.03 | -0.80% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.10 | -0.19 | -0.22 | -0.31 | -0.33 | -0.36 | -0.37 | -0.45 | -0.43 | -0.39 | -0.41 | -0.44 | -0.42 | -0.47 | -0.56 | -0.54 | -0.52 | -0.44 | -0.48 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.32 | 0.07 | -1.14 | 1.06 | -0.57 | -0.64 | -1.05 |
| 2013 | -0.13 | -2.04 | -3.43 | -1.44 | -3.34 | 0.50 | -0.08 |
| 2014 | 0.74 | -0.30 | -1.59 | -1.43 | -3.11 | 0.23 | -0.34 |
| 2015 | -0.79 | -0.11 | -1.25 | -1.55 | -3.13 | 1.35 | 0.79 |
| 2016 | 0.55 | 1.44 | 0.33 | 0.83 | -0.73 | 0.47 | -0.08 |
| 2017 | 0.13 | 0.44 | -0.88 | 1.14 | -0.57 | -2.35 | -2.98 |
| 2018 | -0.58 | 0.15 | -0.96 | 0.41 | -1.07 | 2.00 | 1.41 |
| 2019 | -0.26 | 0.42 | -0.71 | -0.21 | -1.81 | -1.33 | -1.92 |
| 2020 | 0.50 | 1.61 | 0.86 | 2.76 | 1.62 | -0.99 | -1.35 |
| 2021 | -0.23 | -1.34 | -2.39 | -1.82 | -3.17 | 1.02 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.16

- Top 1% of name-days: 345% of the gross P&L (24% of the absolute contributions); top 10 names: 219%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.34% against 0.35%).
- Against the market: long side 0.87% a year (Sharpe 0.36), short side -0.50% (Sharpe -0.44; positive = its names lagged the market); long share 233%. Raw: long 8.90%, short -8.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 0.25% | 0.19 | 0.29 |
| mid | -159% | -0.56% | -0.44 | 0.30 |
| high | 189% | 0.67% | 0.57 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CIEN@2004-01-02 | CIEN | 0.139% | 39.2% | 2356 |
| PLAY@2014-10-10 | PLAY | 0.124% | 35.2% | 1503 |
| RH@2012-11-02 | RH | 0.117% | 33.1% | 1984 |
| GIII@2004-01-02 | GIII | 0.101% | 28.6% | 2356 |
| ATU@2004-01-02 | EPAC | -0.090% | -25.6% | 2356 |
| MOV@2004-01-02 | MOV | 0.081% | 23.1% | 2356 |
| AVGO@2009-08-06 | AVGO | 0.079% | 22.3% | 2356 |
| SMTC@2004-01-02 | SMTC | 0.076% | 21.6% | 2356 |
| NX@2008-04-24 | NX | 0.075% | 21.2% | 2356 |
| SIG@2004-11-16 | SIG | 0.071% | 20.2% | 2356 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00719 | 76.6% | 0.5510% | 15.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00404 | 124.5% | 0.5033% | 14.3% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00837 | 57.1% | 0.4780% | 13.6% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.00806 | 40.7% | 0.3276% | 9.3% |  |
| 2015-12-09 | VRA@2010-10-21 | VRA | 0.00705 | 46.1% | 0.3249% | 9.2% |  |
| 2020-03-24 | KBH@2004-01-02 | KBH | 0.00847 | 37.6% | 0.3185% | 9.0% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.00778 | -40.8% | -0.3175% | -9.0% |  |
| 2018-08-31 | SWB@2004-01-02 | AOBC | 0.00715 | 43.6% | 0.3116% | 8.8% |  |
| 2020-03-19 | AIR@2004-01-02 | AIR | 0.00847 | 36.4% | 0.3086% | 8.8% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00494 | 60.2% | 0.2977% | 8.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: 630% of the gross P&L (25% of the absolute contributions); top 10 names: 434%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.19% against 0.16%).
- Against the market: long side 0.72% a year (Sharpe 0.29), short side -0.54% (Sharpe -0.44; positive = its names lagged the market); long share 390%. Raw: long 8.70%, short -8.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 243% | 0.39% | 0.29 | 0.28 |
| mid | -481% | -0.77% | -0.60 | 0.28 |
| high | 337% | 0.54% | 0.46 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RH@2012-11-02 | RH | 0.111% | 69.1% | 1887 |
| CIEN@2004-01-02 | CIEN | 0.094% | 58.8% | 2234 |
| DSW@2005-06-29 | DBI | -0.090% | -56.0% | 1850 |
| GIII@2004-01-02 | GIII | 0.089% | 55.7% | 2234 |
| PLAY@2014-10-10 | PLAY | 0.088% | 54.9% | 1416 |
| AVGO@2009-08-06 | AVGO | 0.088% | 54.7% | 2234 |
| MOV@2004-01-02 | MOV | 0.086% | 53.5% | 2234 |
| CMN@2004-01-02 |  | 0.080% | 49.9% | 2130 |
| BWS@2004-01-02 | CAL | 0.077% | 47.7% | 2234 |
| NX@2008-04-24 | NX | 0.073% | 45.7% | 2234 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00862 | 76.6% | 0.6599% | 41.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00414 | 124.5% | 0.5156% | 32.2% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00733 | 57.1% | 0.4189% | 26.1% |  |
| 2018-08-31 | SWB@2004-01-02 | AOBC | 0.00890 | 43.6% | 0.3879% | 24.2% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.00635 | 60.2% | 0.3824% | 23.8% |  |
| 2020-03-16 | PLAY@2014-10-10 | PLAY | 0.00805 | -45.7% | -0.3684% | -23.0% |  |
| 2015-12-09 | VRA@2010-10-21 | VRA | 0.00790 | 46.1% | 0.3642% | 22.7% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | 0.00636 | -57.2% | -0.3638% | -22.7% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.00874 | 40.7% | 0.3554% | 22.2% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.00857 | -40.8% | -0.3496% | -21.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.28 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **61,826**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
