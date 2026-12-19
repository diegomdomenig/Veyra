# r2_in50_vest_retention__yoy_np

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, without a 10b5-1 flag, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; variant (e): the net-value-weighted mean kept of the vests usable in the last H sessions minus the same measure 252 sessions earlier; W = 30, H = 63.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.00 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.62 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 121% / 14% / 15% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.33 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.15% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 32% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.38 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.30 | 0.09 |
| residual Sharpe after momentum and reversal | 1.00 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.32 |
| rank IC x 100 | 0.03 | -0.07 |
| IC t-stat | 0.33 | -0.80 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.31 |
| Sharpe, gross, best-net half-life | 0.69 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.17 |
| best-net half-life | 20 | 20 |
| style R² | 0.15 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.69 | **1.00** | -0.11 | -0.06 | 0.13 |
| unsmoothed (h0) | 0.30 | 0.49 | -0.11 | -0.03 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.05 | -0.08 | 0.06 | -0.01 | 0.00 | -0.28 | 0.21 | -0.06 | -0.09 | 0.08 | 0.06 | 0.06 | 0.03 | -0.12 | 0.15 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | 0.30 | -0.96% | 1.22% | 9.7% |
| 2 | -0.39 | 0.31 | -0.66% | 0.94% | 7.5% |
| 5 | -0.28 | 0.37 | -0.47% | 0.83% | 6.6% |
| 10 | -0.15 | 0.46 | -0.25% | 0.74% | 5.9% |
| 20 | 0.10 | 0.69 | 0.15% | 0.64% | 5.1% |
| 40 | -0.11 | 0.44 | -0.15% | 0.50% | 4.0% |
| 60 | -0.19 | 0.37 | -0.23% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.06 | 0.06 | 0.04 | 0.02 | 0.02 | -0.01 | -0.02 | 0.00 | 0.04 | -0.00 | -0.02 | -0.01 | -0.01 | -0.03 | -0.06 | -0.04 | -0.07 | -0.11 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | -0.46 | -1.17 | -0.99 | -1.97 | -0.46 | -1.17 |
| 2013 | -0.21 | 1.52 | 0.76 | 0.35 | -0.85 | 1.52 | 0.76 |
| 2014 | 0.21 | 2.47 | 1.75 | 2.58 | 1.48 | 2.47 | 1.75 |
| 2015 | 0.35 | 1.12 | 0.51 | 0.88 | 0.06 | 1.12 | 0.51 |
| 2016 | -0.10 | 0.89 | 0.29 | 1.04 | 0.13 | 0.89 | 0.29 |
| 2017 | -0.00 | 0.15 | -0.58 | -0.57 | -1.63 | 0.15 | -0.58 |
| 2018 | -0.05 | 0.61 | 0.03 | 0.20 | -0.68 | 0.61 | 0.03 |
| 2019 | -0.18 | 0.60 | -0.01 | -0.14 | -0.94 | 0.60 | -0.01 |
| 2020 | 0.45 | 0.41 | 0.02 | 0.42 | -0.15 | 0.41 | 0.02 |
| 2021 | -0.03 | 0.19 | -0.42 | -0.64 | -1.49 | 0.19 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.69

- Top 1% of name-days: 121% of the gross P&L (14% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.92% against 1.04%).
- Against the market: long side 0.80% a year (Sharpe 0.49), short side 0.25% (Sharpe 0.16; positive = its names lagged the market); long share 76%. Raw: long 8.66%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.41% | 0.51 | 0.24 |
| mid | 28% | 0.29% | 0.30 | 0.31 |
| high | 32% | 0.34% | 0.35 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.075% | 7.2% | 922 |
| MGRC@2004-01-02 | MGRC | 0.059% | 5.7% | 2092 |
| NVAX@2004-01-02 | NVAX | 0.057% | 5.5% | 236 |
| CMTL@2004-01-02 | CMTL | 0.052% | 5.0% | 758 |
| LGND@2004-01-02 | LGND | 0.050% | 4.8% | 767 |
| VSAT@2004-01-02 | VSAT | 0.049% | 4.7% | 2066 |
| IRTC@2016-10-20 | IRTC | -0.048% | -4.7% | 307 |
| AMPw@2005-09-15 | AMP | -0.048% | -4.6% | 2065 |
| HBI@2006-09-06 | HBI | -0.047% | -4.5% | 2070 |
| CASH@2005-01-12 | CASH | -0.047% | -4.5% | 870 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00468 | 64.9% | 0.3037% | 2.9% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.00709 | 42.6% | 0.3020% | 2.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00329 | 87.7% | 0.2885% | 2.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00173 | 151.2% | 0.2619% | 2.5% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00425 | 48.9% | 0.2079% | 2.0% |  |
| 2015-11-20 | MENT@2004-01-02 | MENT | -0.00532 | -35.7% | 0.1903% | 1.8% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00353 | -50.7% | 0.1792% | 1.7% |  |
| 2012-10-25 | PSSI@2004-01-02 | PSSI | 0.00543 | 32.3% | 0.1753% | 1.7% |  |
| 2013-03-13 | SPPI@2004-01-02 | SPPI | -0.00466 | -37.3% | 0.1741% | 1.7% |  |
| 2012-11-01 | ABMD@2004-01-02 | ABMD | 0.00537 | -31.3% | -0.1682% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 128% of the gross P&L (14% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.44% against 0.51%).
- Against the market: long side 0.42% a year (Sharpe 0.23), short side 0.10% (Sharpe 0.06; positive = its names lagged the market); long share 81%. Raw: long 8.28%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.14% | 0.14 | 0.22 |
| mid | 37% | 0.19% | 0.18 | 0.30 |
| high | 36% | 0.18% | 0.16 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HBAN@2004-01-02 | HBAN | 0.095% | 18.8% | 1760 |
| LSCC@2004-01-02 | LSCC | -0.079% | -15.6% | 1317 |
| HBI@2006-09-06 | HBI | -0.076% | -14.9% | 1644 |
| RHAT@2004-01-02 |  | 0.068% | 13.4% | 1895 |
| AMD@2004-01-02 | AMD | -0.064% | -12.6% | 483 |
| VSAT@2004-01-02 | VSAT | 0.061% | 12.0% | 1391 |
| TSLA@2010-06-29 | TSLA | -0.058% | -11.4% | 1061 |
| CASH@2005-01-12 | CASH | -0.056% | -11.0% | 688 |
| BL@2016-10-28 | BL | -0.056% | -11.0% | 509 |
| MGRC@2004-01-02 | MGRC | 0.055% | 10.9% | 1776 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.00868 | 42.6% | 0.3694% | 7.3% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | -0.00652 | -50.7% | 0.3309% | 6.5% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00616 | -48.7% | -0.3002% | -5.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00333 | 87.7% | 0.2923% | 5.8% |  |
| 2018-10-01 | AKN@2004-11-24 | AKRX | 0.00497 | -58.7% | -0.2916% | -5.8% |  |
| 2015-11-13 | FOSL@2004-01-02 | FOSL | 0.00693 | -36.5% | -0.2528% | -5.0% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | -0.00585 | 42.6% | -0.2493% | -4.9% |  |
| 2015-11-20 | MENT@2004-01-02 | MENT | -0.00662 | -35.7% | 0.2365% | 4.7% |  |
| 2019-08-08 | GDOT@2010-07-22 | GDOT | 0.00539 | -42.0% | -0.2262% | -4.5% |  |
| 2018-11-01 | FORM@2004-01-02 | FORM | 0.00684 | 31.0% | 0.2125% | 4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.10 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **82,742**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
