# Cluster brief: macro, rates and ETFs

*For the ideation agent covering **macro, rates and ETFs**: FRED/ALFRED series with vintages, the release and FOMC calendar, Cboe volatility indexes, surveys and nowcasts, FINRA margin debt, and ETF returns from the daily bars. Read the shared instructions and the data card first. Your output goes to `docs/alpha_research/ideas/macro_etf.md` with ID prefix `MA`.*

| Agent | Focus | Output file | ID prefix |
|---|---|---|---|
| MA | Macro, rates and ETFs | `docs/alpha_research/ideas/macro_etf.md` | `MA` |

## What this data is good for

Macro data is the same for every stock on a given day. On its own it can only time the market, and **market timing is not what we want**: portfolios are dollar-neutral and neutralised to industry, beta, volatility and size. A thesis here must turn a common series into a **difference between stocks**. Three ways do that:

- **exposure × shock:** a stock's sensitivity to rates, credit, oil, the dollar, inflation or volatility, times what that factor just did or is likely to do;
- **exposure as a characteristic:** whether carrying a macro exposure earns a premium, or is mispriced, in the cross-section;
- **macro as a conditioner:** a regime that changes how other signals behave, e.g. reversal in high-VIX months.

ETFs add a fast, daily view of each factor and of sectors, countries and styles. Release days add a calendar of known information shocks.

## Questions to start from

These are starting points, not a checklist. Go well beyond them.

**Exposures and slow reaction**
- Which stocks react late to a rate, credit, oil, dollar or gold move? Look for catch-up over the next days when the stock's estimated exposure says it should have moved but it didn't. Where is the delay longest: small caps, low attention, complicated firms?
- Is the reaction stronger within an industry (two banks with different rate sensitivity) than across industries? Within-industry exposure differences survive industry neutralisation; industry-level ones mostly don't.
- How should exposures be estimated: residual returns (after market and industry), weekly rather than daily returns, long windows with shrinkage? Are exposures to changes in the yield curve's level, slope and real-yield part different signals?
- What does a *change* in a stock's macro exposure say? A bank whose rate beta flips, or an industrial whose oil beta shrinks, may have changed its business before the accounts show it.

**Is the exposure priced?**
- Do stocks with high sensitivity to inflation, uncertainty (`USEPUINDXD`), volatility (VIX, VVIX), credit or liquidity earn a premium or a discount? Does the sign depend on the regime, e.g. the stock-bond correlation?
- Hedging demand: in stress, do investors overpay for stocks that hedge (low credit beta, positive VIX beta) and underpay for the rest, with reversal after?
- Equity duration: do long-duration stocks (cash flows far in the future) react predictably to real-yield moves?

**Release days and the FOMC cycle**
- Announcement-day premia: high-beta stocks are said to be paid on macro release days. Which stocks, exactly: those with high beta *measured on release days*, or with high sensitivity to the specific release (payrolls vs CPI)?
- Pre-FOMC drift and the FOMC cycle in the cross-section: which stocks rise before statements and which fall after?
- Release-day reaction quality: which stocks over- or under-react to a CPI or payrolls surprise, and does that revert or drift over the next days? With no consensus forecasts, the surprise can be measured by the market's own reaction (e.g. the TLT or SPY move on the release day, known the next session) or by the first print against the trend, SPF or GDPNow.
- Revisions: payrolls and GDP are revised in later releases. Does a large revision move the stocks most exposed to it?

**Regimes as conditioners**
- VIX level and term structure (VIX/VIX3M), VVIX, SKEW, credit spread levels and changes, NFCI and stress indexes, curve inversion, the Sahm indicator: which strengthen reversal, momentum or low-risk signals?
- Funding stress and crowded positions: do crowded or levered stocks sell off together when financial conditions tighten?
- Margin debt (FINRA, monthly): does a speculative climate change how lottery-like or retail-heavy stocks behave?

**ETFs as information about stocks**
- Sector, industry and style ETFs move on flows as well as news. Does a stock that moved with its ETF (not on its own news) give the move back? Does one that failed to follow its ETF catch up?
- Commodity ETFs to producers and users: oil to energy producers, refiners, airlines and chemicals; gold to miners; natural gas to utilities and fertiliser makers. Spreads within an industry work better than industry bets here.
- Country and regional ETFs to US firms with business abroad: which firms behave like foreign stocks? (Exposure from returns belongs here; exposure from segment data is cross-source.)
- Style ETFs (MTUM, QUAL, USMV, VLUE, SPLV) as proxies for factor flows: after a sharp style-ETF move, do stocks that load on that style revert?
- Volatility products (VXX, VIXY): does a large VIX-futures move predict the cross-section through vol-sensitive stocks?

**Nowcasts and surveys**
- GDPNow revisions, regional Fed surveys (Philadelphia, Empire, Dallas: activity, orders, prices paid) and SCE household expectations arrive monthly or more often. Which stocks are exposed to each, and do they move with a delay?
- Prices-paid surveys and PPI against stocks with weak pricing power (cross-source if pricing power needs margins).
- SPF forecast changes as news about the outlook. (Disagreement can't be measured: we hold only the SPF medians.)

## Pitfalls specific to this data

- **Same-day closes are not known at 15:30** ([decision 1](../decisions.md)). That applies to ETF closes, Treasury yields, VIX and every other `close` series. Use earlier sessions' closes, or the 15:30 price of one of the 33 ETFs that have one (data card, section 6; [intraday card](../cards/intraday.md)), and say which. IEF, UUP, the style and country ETFs and VXX have no 15:30 price. Five old ideas in this area used the same-day ETF close and are now lagged a session in the 15:30 test: `dx_geo_segment_mom`, `dx_macro_shock_diffusion`, `dx_credit_to_equity`, `dx_inflation_beta_signed`, `dx_release_window_catchup`. Their old results below were measured with information not available at 15:30.
- **Revisions.** Always read release series through `asof`. A value first printed in month *m* and revised later must be used as first printed until the revision is published. Backfilled history before a series' first vintage holds revised values; prefer strict mode for releases.
- **Weekly FX.** FRED's daily FX rates arrive a week at a time. Use currency ETFs for daily moves.
- **Credit spreads.** The ICE BofA OAS series start in 2023-12. Use Moody's `DBAA`/`BAA10Y` or HYG minus IEF.
- **Few independent events.** About 12 CPI and payroll reports and 8 FOMC meetings a year: roughly 97 FOMC statements in the whole window. The cross-section helps, but a release-day idea rests on few dates, and a handful of days (e.g. March 2020) can dominate. Say how the thesis guards against this.
- **Neutralisation can remove the idea.** A bet on beta itself disappears after beta neutralisation; a bet on a sector's macro exposure disappears after industry neutralisation. Say which neutralisation the thesis survives, or ask for a different one and say why, as `dx_aday_beta_gate` did (industry-neutral only).
- **Noisy betas.** Daily betas to a factor over a few months are mostly noise. Use long windows, shrinkage, weekly returns or industry pooling, and state the choice.
- **Regime breaks.** The fed funds target sat at its floor until 2015-12 and again from 2020-03 to 2022-03, which mutes short-rate signals; the hiking cycle started in 2022-03. Relations such as the stock-bond correlation can change sign between regimes. Ideas that assume one sign throughout should say so.
- **ETF identity and inception.** Select ETFs by `security_id`. Several started after 2012 (XLRE, XLC, MTUM, QUAL, VLUE).
- **Unscheduled actions.** Emergency FOMC statements were not on any calendar. Don't treat them as known ahead.
- **Market timing.** A thesis whose score is the same for every stock on a day is not usable. Every score must vary across stocks.

## How the old library did here

Old results were for the top 1,000, in-sample 2012-2019. "Best gross" is the best variant's gross Sharpe; "Median gross" is the median over its variants. Read them as a rough map of what has been tried, not as a target. Some ideas also used other data, shown in the "Other data" column.

- **Strongest: macro combined with another source.** Foreign-market moves weighted by a firm's geographic sales reached 2.01 (best variant; median 1.28), but it used the same-day close of country ETFs, so the result overstates what is possible at 15:30. Holder-portfolio pressure and crowded hedge-fund longs, with funding stress as the regime, reached 1.40 and 1.22.
- **Release-day beta was steady but modest:** `dx_aday_beta_gate` 0.79 best, 0.76 median.
- **Basket-footprint and slow-follower ideas**, mostly built on intraday bars, reached 0.52-0.84.
- **Pure macro-exposure ideas were weak.** Growth news × cyclical exposure had one variant at 0.82 but a median of 0.17. Credit moves × leverage 0.65, uncertainty beta 0.56, late reaction to macro moves 0.38, the FOMC cycle 0.32, VIX and vol-of-vol beta 0.17, the monetary-policy premium 0.15, currency × foreign sales 0.14, constrained firms after FOMC surprises 0.01.
- **Inflation beta with a regime-dependent sign was negative:** −0.60 best, −0.66 median.

The 2020-2023 years, with high inflation and a fast hiking cycle, are new to the window and may change this. Smaller stocks (ranks 1,001-2,000) may react more slowly to macro moves.

### The 20 old ideas that used macro, rates & etfs data

| Old idea | What it tested | Other data | Horizon | Best gross | Median gross | Variants |
|---|---|---|---|---|---|---|
| `dx_geo_segment_mom` | foreign markets weighted by where the firm sells | Financial statements | 1-3m | 2.01 | 1.28 | 6 |
| `dx_own_press_stress` | holder-portfolio pressure, by sign, holder type and regime | Institutional ownership | 1-4w | 1.40 | 1.24 | 6 |
| `dx_hf_crowding_unwind` | crowded hedge-fund longs under funding stress | Institutional ownership | 1-4w | 1.22 | 0.97 | 6 |
| `dx_footprint_rev` | Basket footprint | Intraday bars & trades | 1-5d | 0.84 | 0.73 | 6 |
| `dx_nowcast_cyclical` | growth news and cyclical exposure |  | 1-3m | 0.82 | 0.17 | 6 |
| `dx_aday_beta_gate` | beta is paid on announcement days | Daily prices & volume | 1d | 0.79 | 0.76 | 6 |
| `dx_basket_footprint_rev` | reversal of moves that arrived with the basket | Intraday bars & trades | 1-5d | 0.66 | 0.34 | 6 |
| `dx_credit_to_equity` | credit moves and levered firms | Financial statements | 1-5d | 0.65 | 0.37 | 6 |
| `dx_intraday_delay_d_etf` | Slow followers | Intraday bars & trades | 1-3m | 0.62 | 0.62 | 1 |
| `dx_delay_gated_catchup` | Slow followers | Intraday bars & trades | 1-5d | 0.58 | 0.42 | 6 |
| `dx_uncertainty_beta` | exposure to economic uncertainty |  | 1-3m | 0.56 | 0.25 | 6 |
| `dx_delay_gated_catchup_d_plain` | Slow followers | Daily prices & volume | 1-5d | 0.52 | 0.52 | 1 |
| `dx_release_window_catchup` | who has not yet reacted by 15:30 |  | 1-3d | 0.41 | 0.16 | 6 |
| `dx_macro_shock_diffusion` | late reaction to macro moves, within industry |  | 2-10d | 0.38 | 0.23 | 6 |
| `dx_fomc_cycle_xs` | the cross-section over the FOMC cycle | Daily prices & volume | 1w | 0.32 | 0.24 | 6 |
| `dx_vix_vov_beta` | exposure to volatility and to volatility of volatility |  | 1m | 0.17 | 0.04 | 6 |
| `dx_mp_exposure_premium` | the monetary policy risk premium |  | 1-3m | 0.15 | 0.05 | 6 |
| `dx_fx_sales_shock` | currency moves weighted by foreign sales | Financial statements | 1-6m | 0.14 | −0.04 | 6 |
| `dx_fomc_constrained_lag` | constrained firms after a policy surprise (crossover) | Financial statements | 1w | 0.01 | −0.19 | 6 |
| `dx_inflation_beta_signed` | inflation exposure with a regime-dependent sign |  | 1-3m | −0.60 | −0.66 | 6 |
