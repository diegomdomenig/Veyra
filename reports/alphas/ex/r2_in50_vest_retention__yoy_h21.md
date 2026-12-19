# r2_in50_vest_retention__yoy_h21

IN50: how much vested stock insiders keep. Vest event (catalogue I9): an officer or director (person) with non-derivative F (tax withholding) lines on trade date d; vested = the owner's code M or A acquisitions dated d or d - 1 if at least the F shares and implying at least 20% withheld, else F shares / 0.4; net = vested - F shares; net x close(d) >= $25,000. kept = 1 - (the owner's code S shares, any plan status, with trade dates d .. d + W calendar days, split-adjusted, filed by U) / net, clipped to [0, 1]; U = 3 sessions after the window's last session (or the vest filing's K if later); base = the owner's mean kept over their previous vests within 3 years usable by U (at least 3); dev = kept - base; variant (e): the net-value-weighted mean kept of the vests usable in the last H sessions minus the same measure 252 sessions earlier; W = 30, H = 21.

Family IN, catalogue idea IN50; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.26 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 14% / 88% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.23 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.99 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.26 |
| residual Sharpe after momentum and reversal | 0.39 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.22 |
| rank IC x 100 | 0.03 | 0.00 |
| IC t-stat | 0.23 | 0.03 |
| P&L t-stat, gross, unsmoothed | 0.99 | 0.85 |
| Sharpe, gross, best-net half-life | 0.17 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.54 |
| best-net half-life | 40 | 40 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.39** | -0.11 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.30 | 0.39 | -0.11 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.04 | -0.14 | 0.03 | 0.04 | -0.02 | -0.33 | 0.02 | -0.09 | -0.04 | 0.10 | 0.08 | 0.11 | 0.07 | -0.13 | 0.13 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.30 | -2.49% | 3.08% | 24.4% |
| 2 | -0.90 | 0.03 | -2.36% | 2.19% | 17.4% |
| 5 | -0.90 | -0.04 | -2.14% | 1.80% | 14.3% |
| 10 | -0.57 | 0.19 | -1.25% | 1.42% | 11.2% |
| 20 | -0.41 | 0.24 | -0.78% | 0.98% | 7.8% |
| 40 | -0.41 | 0.17 | -0.66% | 0.69% | 5.5% |
| 60 | -0.51 | 0.01 | -0.79% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | -0.00 | -0.05 | -0.07 | -0.14 | -0.13 | -0.10 | -0.16 | -0.17 | -0.17 | -0.19 | -0.12 | -0.10 | -0.08 | 0.01 | -0.11 | -0.18 | -0.15 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 1.58 | 0.48 | 1.58 | 0.48 | -0.21 | -0.86 |
| 2013 | -0.37 | 0.15 | -1.24 | 0.15 | -1.24 | 1.58 | 0.91 |
| 2014 | 0.44 | 1.25 | -0.23 | 1.25 | -0.23 | 1.58 | 0.89 |
| 2015 | -0.42 | -0.01 | -1.22 | -0.01 | -1.22 | 0.77 | 0.16 |
| 2016 | 0.73 | 1.20 | 0.04 | 1.20 | 0.04 | 0.11 | -0.47 |
| 2017 | -0.33 | -0.47 | -1.80 | -0.47 | -1.80 | -1.78 | -2.38 |
| 2018 | 0.23 | 1.58 | 0.41 | 1.58 | 0.41 | 0.47 | -0.08 |
| 2019 | 0.09 | -0.36 | -1.59 | -0.36 | -1.59 | 0.66 | 0.09 |
| 2020 | -0.03 | 0.20 | -0.72 | 0.20 | -0.72 | 0.44 | -0.04 |
| 2021 | -0.49 | -2.09 | -3.17 | -2.09 | -3.17 | -1.50 | -2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 37% of the gross P&L (14% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.71% against 0.84%).
- Against the market: long side 1.03% a year (Sharpe 0.39), short side -0.22% (Sharpe -0.08; positive = its names lagged the market); long share 127%. Raw: long 8.92%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.72% | 0.45 | 0.20 |
| mid | -65% | -0.55% | -0.30 | 0.30 |
| high | 79% | 0.67% | 0.34 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LOCK@2012-10-03 |  | 0.154% | 18.3% | 542 |
| PCS@2007-04-19 | TMUS | 0.135% | 16.1% | 522 |
| EBAY@2004-01-02 | EBAY | 0.121% | 14.5% | 1345 |
| GRPN@2011-11-04 | GRPN | 0.118% | 14.1% | 746 |
| UCTT@2004-03-25 | UCTT | -0.115% | -13.7% | 417 |
| TNS@2004-03-16 | TNS | 0.115% | 13.7% | 62 |
| GOOG@2004-08-19 | GOOG | 0.112% | 13.3% | 910 |
| UNFI@2004-01-02 | UNFI | -0.106% | -12.6% | 640 |
| PETD@2004-01-02 | PDCE | 0.103% | 12.3% | 713 |
| MENT@2004-01-02 | MENT | 0.102% | 12.2% | 184 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-11 | TNS@2004-03-16 | TNS | 0.02677 | 42.6% | 1.1400% | 13.6% |  |
| 2015-10-29 | LOCK@2012-10-03 | LOCK | 0.01620 | 43.9% | 0.7106% | 8.5% |  |
| 2012-07-26 | PCS@2007-04-19 | PCS | 0.01844 | 36.8% | 0.6784% | 8.1% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00884 | -72.0% | -0.6360% | -7.6% |  |
| 2015-07-21 | LOCK@2012-10-03 | LOCK | -0.01269 | -49.3% | 0.6250% | 7.5% |  |
| 2013-11-05 | BSFT@2010-06-16 | BSFT | 0.02567 | -24.0% | -0.6166% | -7.4% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | 0.01240 | 47.2% | 0.5855% | 7.0% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.01175 | -48.7% | -0.5724% | -6.8% |  |
| 2017-11-07 | TRUE@2014-05-16 | TRUE | -0.01614 | -35.3% | 0.5691% | 6.8% |  |
| 2017-11-07 | TRIP@2011-12-21 | TRIP | 0.02294 | -23.2% | -0.5327% | -6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.23 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **83,379**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
