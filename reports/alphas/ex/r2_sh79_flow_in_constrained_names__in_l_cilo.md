# r2_sh79_flow_in_constrained_names__in_l_cilo

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) inside the more liquid half's bottom third of CI (ranked within the half; gated).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.69 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.65 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.81 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 32% / 18% / 0% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 5.1% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.62 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.69 | 0.43 |
| residual Sharpe after momentum and reversal | 0.65 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.63 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 1.42 | 1.05 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.51 |
| Sharpe, gross, best-net half-life | 0.73 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.80 | **0.65** | 0.02 | 0.07 | 0.04 |
| unsmoothed (h0) | 0.69 | 0.54 | 0.02 | 0.06 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | -0.02 | -0.10 | 0.05 | 0.03 | 0.04 | -0.24 | 0.01 | 0.08 | -0.04 | 0.03 | 0.06 | -0.00 | 0.01 | 0.11 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | 0.69 | -2.49% | 3.20% | 25.4% |
| 2 | -1.04 | 0.59 | -1.42% | 1.98% | 15.7% |
| 5 | -0.68 | 0.61 | -0.93% | 1.51% | 12.0% |
| 10 | -0.33 | 0.72 | -0.46% | 1.19% | 9.5% |
| 20 | -0.06 | 0.80 | -0.09% | 0.94% | 7.4% |
| 40 | 0.04 | 0.77 | 0.05% | 0.73% | 5.8% |
| 60 | 0.06 | 0.73 | 0.08% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.04 | 0.02 | 0.02 | 0.05 | 0.03 | 0.08 | 0.05 | 0.05 | 0.04 | 0.03 | 0.06 | 0.05 | 0.05 | 0.03 | 0.04 | 0.01 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.00 | 1.21 | 0.20 | -0.11 | -2.84 | 1.57 | 0.80 |
| 2013 | 0.22 | 2.22 | 1.05 | 3.03 | -0.48 | 1.51 | 0.57 |
| 2014 | -0.00 | -0.17 | -1.30 | -0.48 | -3.58 | -0.64 | -1.55 |
| 2015 | 0.07 | 0.81 | 0.00 | 0.80 | -1.49 | 1.77 | 1.10 |
| 2016 | 0.05 | 0.52 | -0.41 | 1.16 | -1.50 | 1.00 | 0.27 |
| 2017 | 0.04 | -0.05 | -1.07 | -0.37 | -3.33 | 0.13 | -0.67 |
| 2018 | -0.08 | 1.20 | 0.27 | -0.21 | -2.86 | 0.45 | -0.29 |
| 2019 | 0.08 | 0.90 | 0.03 | 1.39 | -1.10 | 0.40 | -0.26 |
| 2020 | 0.07 | 0.52 | -0.02 | 0.86 | -0.66 | 0.00 | -0.41 |
| 2021 | 0.06 | 1.34 | 0.47 | 0.97 | -1.35 | 1.70 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.80

- Top 1% of name-days: 32% of the gross P&L (18% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.11% against 1.10%).
- Against the market: long side 0.72% a year (Sharpe 0.24), short side 0.38% (Sharpe 0.12; positive = its names lagged the market); long share 65%. Raw: long 8.59%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.05 | 0.00 |
| mid | 39% | 0.42% | 0.50 | 0.26 |
| high | 61% | 0.67% | 0.55 | 0.74 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COP@2004-01-02 | COP | -0.092% | -8.4% | 2517 |
| PRU@2004-01-02 | PRU | 0.071% | 6.5% | 2517 |
| RJF@2004-01-02 | RJF | 0.067% | 6.1% | 2517 |
| EWBC@2004-01-02 | EWBC | 0.065% | 5.9% | 2517 |
| HUN@2005-02-11 | HUN | -0.062% | -5.7% | 2517 |
| AMTD@2004-01-02 |  | 0.060% | 5.5% | 2224 |
| ATVI@2004-01-02 | ATVI | 0.060% | 5.5% | 2517 |
| BSX@2004-01-02 | BSX | -0.056% | -5.1% | 2517 |
| CLR@2007-05-15 | CLR | -0.055% | -5.0% | 2517 |
| GS@2004-01-02 | GS | -0.054% | -4.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-07-01 | BAX@2004-01-02 | BAX | 0.00848 | -44.4% | -0.3768% | -3.4% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.00708 | 35.6% | 0.2522% | 2.3% |  |
| 2012-04-09 | MOH@2004-01-02 | MOH | 0.00783 | -26.7% | -0.2095% | -1.9% |  |
| 2016-04-28 | STJ@2004-01-02 | STJ | -0.00792 | 25.6% | -0.2025% | -1.8% |  |
| 2016-01-21 | ALKS@2004-01-02 | ALKS | 0.00408 | -44.2% | -0.1806% | -1.6% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | -0.00482 | 37.3% | -0.1797% | -1.6% |  |
| 2015-08-04 | CGNX@2004-01-02 | CGNX | 0.00799 | -22.1% | -0.1769% | -1.6% |  |
| 2020-03-19 | TSN@2004-01-02 | TSN | -0.00777 | 22.7% | -0.1764% | -1.6% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00256 | 68.7% | 0.1756% | 1.6% |  |
| 2012-11-16 | PENN@2004-01-02 | PENN | 0.00593 | 28.2% | 0.1674% | 1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.69

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.95% against 0.96%).
- Against the market: long side 0.61% a year (Sharpe 0.19), short side 0.34% (Sharpe 0.11; positive = its names lagged the market); long share 64%. Raw: long 8.48%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 54% | 0.52% | 0.58 | 0.25 |
| high | 46% | 0.44% | 0.34 | 0.75 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COP@2004-01-02 | COP | -0.084% | -8.7% | 1785 |
| AMTD@2004-01-02 | AMTD | 0.075% | 7.8% | 1527 |
| LNC@2004-01-02 | LNC | -0.072% | -7.5% | 1036 |
| ADSK@2004-01-02 | ADSK | 0.071% | 7.4% | 1610 |
| BIIB@2004-01-02 | BIIB | 0.070% | 7.3% | 2204 |
| TRMB@2004-01-02 | TRMB | -0.067% | -7.0% | 2151 |
| BRCD@2004-01-02 | BRCD | 0.065% | 6.8% | 824 |
| HON@2004-01-02 | HON | 0.065% | 6.8% | 2478 |
| A@2004-01-02 | A | 0.065% | 6.7% | 1680 |
| AMAT@2004-01-02 | AMAT | -0.064% | -6.7% | 1166 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00522 | 68.7% | -0.3588% | -3.7% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | 0.00673 | 44.0% | 0.2961% | 3.1% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | -0.00552 | -52.5% | 0.2897% | 3.0% |  |
| 2014-06-24 | VRTX@2004-01-02 | VRTX | 0.00658 | 40.4% | 0.2659% | 2.8% |  |
| 2012-02-10 | CIE@2009-12-16 | CIE | 0.00804 | 32.6% | 0.2616% | 2.7% |  |
| 2020-03-24 | ATH@2016-12-09 | ATH | -0.00809 | 30.2% | -0.2447% | -2.6% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | 0.00661 | -33.7% | -0.2228% | -2.3% |  |
| 2015-03-25 | KRFT@2012-10-02 | KRFT | 0.00600 | 35.6% | 0.2137% | 2.2% |  |
| 2017-11-02 | NWL@2004-01-02 | NWL | 0.00745 | -26.8% | -0.1996% | -2.1% |  |
| 2012-12-20 | NYX@2006-03-08 | NYX | 0.00585 | 34.1% | 0.1995% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.12 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **82,077**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
