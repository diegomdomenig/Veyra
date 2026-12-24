"""Who ran a trial when it was posted, where ClinicalTrials.gov shows only the buyer.

ClinicalTrials.gov gives a study's *present* lead sponsor. After a takeover the old studies are
often rewritten to the buyer's bare name: Medivation's enzalutamide studies of 2010 say
"Pfizer", Immunomedics' "Gilead Sciences", Schering-Plough's "Merck Sharp & Dohme LLC". Mapped
at their own date they would be news of the buyer years before the deal: a look-ahead.
(A sponsor text that still has the old name, "Cubist Pharmaceuticals LLC, a subsidiary of
Merck & Co.", needs nothing here: ``sponsors.split_owner``.)

The sponsor's own study id stays as it was, and most small companies put their drug code or
name into it. Each row of ``OWNERS`` reads: a study whose present sponsor starts with *sponsor*
(normalised, ``sponsors.norm``) and whose id starts with *id* was run by *original* until the
day before *until*, the closing of the deal. ``None`` stands for a company that was never in
our universe (the study is then nobody's until the deal). Rows are read from the top; the first
that fits the id and is not over counts, so a study can pass through two owners (Hyperion,
Horizon, Amgen). On and after the last date the present name counts.

Every row was checked against the snapshot of 2026-12 (2026-12-24): the ids with the drugs of
their studies, the dates of the studies against the listing's end. It cannot be complete. An
id without a company's mark (a number, "PROTOCOL 1") does not say whose the study was;
``unknown_owners`` counts the studies that look bought but have no row.
"""

from __future__ import annotations

import re
from datetime import date

import polars as pl

from veyra.alt.sponsors import norm

D = date

# (present sponsor, study id, original company or None, first day of the next owner)
OWNERS: list[tuple[str, str, str | None, date]] = [
    # --- spin-offs and units whose present name is younger than their studies
    ("ORGANON", r"P0\d{4}", "Schering-Plough", D(2009, 11, 4)),
    ("ORGANON", r"DMVT", None, D(2024, 10, 28)),  # Dermavant
    ("ORGANON", r"", "Merck Sharp & Dohme", D(2021, 6, 3)),
    ("VIATRIS", r"AC-?0\d\d", "Actelion", D(2017, 6, 16)),
    ("VIATRIS", r"(AC|ID)-?0\d\d", None, D(2024, 3, 15)),  # Idorsia
    ("VIATRIS", r"[A-C]\d{7}", "Pfizer", D(2020, 11, 16)),
    ("SOLVENTUM", r"KCI|PREV", None, D(2019, 10, 11)),  # Kinetic Concepts, private from 2011
    ("SOLVENTUM", r"", "3M Company", D(2024, 4, 1)),
    ("ZIMVIE", r"[23]\d{3}", None, D(2015, 6, 24)),  # Biomet 3i
    ("ZIMVIE", r"", "Zimmer Biomet", D(2022, 3, 1)),
    ("BIOVERATIV", r"", "Biogen", D(2017, 2, 2)),
    ("BAXALTA", r"", "Baxter International", D(2015, 7, 1)),
    ("MEDTRONIC MITG", r"(MA|RD)-?\d", "Given Imaging", D(2014, 2, 27)),
    ("MEDTRONIC MITG", r"COV|SYN|AS0|MA-?\d|RD-?\d", "Tyco Healthcare", D(2015, 1, 27)),
    ("MEDTRONIC MITG", r"", None, D(2015, 1, 27)),
    ("MALLINCKRODT", r"COV|\d{4}-\d\d-\d{3}|105-95", "Covidien", D(2013, 7, 1)),
    ("MALLINCKRODT", r"CPI-?AP", "Cadence Pharmaceuticals", D(2014, 3, 19)),
    ("MALLINCKRODT", r"QSC", "Questcor Pharmaceuticals", D(2014, 8, 15)),
    ("MALLINCKRODT", r"SCMP", "Sucampo Pharmaceuticals", D(2018, 2, 13)),
    ("MALLINCKRODT", r"INOT|INO-|IK-", None, D(2015, 4, 16)),  # Ikaria
    # --- Merck
    ("MERCK SHARP DOHME", r"(P0\d{4}|[CI]9\d-?\d{3})", "Schering-Plough", D(2009, 11, 4)),
    ("MERCK SHARP DOHME", r"8669-", "ARIAD Pharmaceuticals", D(2010, 5, 5)),
    (
        "MERCK SHARP DOHME",
        r"(01-7|03-1|06-1|08-1|025-1|033-1|041-1)\d\d",
        "Inspire Pharmaceuticals",
        D(2011, 5, 16),
    ),
    ("MERCK SHARP DOHME", r"NV-|1894-|2355-", "Idenix Pharmaceuticals", D(2014, 8, 5)),
    ("MERCK SHARP DOHME", r"OPT-", "Optimer Pharmaceuticals", D(2013, 10, 23)),
    ("MERCK SHARP DOHME", r"3009-", "Cubist Pharmaceuticals", D(2015, 1, 21)),
    ("MERCK SHARP DOHME", r"7962-", "Acceleron Pharma", D(2021, 11, 19)),
    ("ALLERGAN", r"1602-", "Merck Sharp & Dohme", D(2015, 8, 6)),  # ubrogepant, licensed
    # --- Pfizer
    ("PFIZER", r"\d{4}[A-Z]\d?-\d{5,6}", "Wyeth", D(2009, 10, 16)),
    ("PFIZER", r"MDV\d", "Medivation", D(2016, 9, 28)),
    ("PFIZER", r"BHV", "Biohaven Pharmaceutical Holding Company Ltd.", D(2022, 10, 3)),
    ("PFIZER", r"GBT", "Global Blood Therapeutics", D(2022, 10, 5)),
    ("PFIZER", r"ARRAY", "Array BioPharma", D(2019, 7, 30)),
    ("PFIZER", r"AN\d{4}", "Anacor Pharmaceuticals", D(2016, 6, 24)),
    ("PFIZER", r"APD\d", "Arena Pharmaceuticals", D(2022, 3, 11)),
    ("PFIZER", r"TTI-", "Trillium Therapeutics", D(2021, 11, 17)),
    ("PFIZER", r"ICA-", "Icagen", D(2011, 10, 27)),
    ("PFIZER", r"EPOE|ZIN-", "Hospira", D(2015, 9, 3)),
    ("PFIZER", r"ALO-", "Alpharma", D(2008, 12, 30)),
    ("PFIZER", r"ALO-|MRE\d|K\d{3}-", "King Pharmaceuticals", D(2011, 3, 1)),
    ("PFIZER", r"DFC-", "Javelin Pharmaceuticals", D(2010, 7, 2)),
    ("PFIZER", r"VER00", "Vicuron Pharmaceuticals", D(2005, 9, 14)),
    ("PFIZER", r"MET\d|VESPER", "Metsera", D(2025, 11, 13)),
    ("PFIZER", r"C016$", "Coley Pharmaceutical Group", D(2008, 1, 2)),
    ("BIOGEN", r"B\d{7}", "Pfizer", D(2018, 4, 11)),  # PF-04958242
    ("BIOGEN", r"RTA|40[28]-C", "Reata Pharmaceuticals", D(2023, 9, 26)),
    ("BIOGEN", r"217-", "Sage Therapeutics", D(2025, 7, 31)),
    # --- Gilead, Bristol, Celgene
    ("GILEAD", r"IMMU|IM-T", "Immunomedics", D(2020, 10, 23)),
    ("GILEAD", r"CVT", "CV Therapeutics", D(2009, 4, 17)),
    ("GILEAD", r"AMB-|DAR-", "Myogen", D(2006, 11, 18)),
    ("GILEAD", r"CB\d{4}|M102|MBX", "CymaBay Therapeutics", D(2024, 3, 22)),
    ("GILEAD", r"SCI-CD47|5F9", "Forty Seven", D(2020, 4, 7)),
    ("GILEAD", r"P7977|P2938", "Pharmasset", D(2012, 1, 18)),
    ("GILEAD", r"101-\d\d", None, D(2011, 4, 8)),  # Calistoga
    ("BRISTOL MYERS SQUIBB", r"MDX", "Medarex", D(2009, 9, 2)),
    ("BRISTOL MYERS SQUIBB", r"KOS-", "Kosan Biosciences", D(2008, 6, 27)),
    ("BRISTOL MYERS SQUIBB", r"INH-", "Inhibitex", D(2012, 2, 14)),
    ("BRISTOL MYERS SQUIBB", r"AVID", None, D(2020, 9, 1)),  # Forbius
    # fedratinib: Sanofi's, then Impact Biomedicines', then Celgene's
    ("BRISTOL MYERS SQUIBB", r"(ARD|INT|TES|EFC|TED|TDU|POP|BEX)\d{4,5}$", None, D(2018, 2, 12)),
    ("BRISTOL MYERS SQUIBB", r"(ARD|INT|TES|EFC|TED|TDU|POP|BEX)\d{4,5}$", "Celgene",
     D(2019, 11, 21)),
    ("CELGENE", r"AZA PH", "Pharmion", D(2008, 3, 8)),
    ("CELGENE", r"ABI-?0|CA0\d\d", "Abraxis BioScience", D(2010, 10, 16)),
    ("CELGENE", r"RPC0", "Receptos", D(2015, 8, 28)),
    ("CELGENE", r"JCAR", "Juno Therapeutics", D(2018, 3, 6)),
    ("CELGENE", r"ACE-(ST|MM)-", None, D(2016, 12, 16)),  # Acetylon
    # --- Amgen
    ("AMGEN", r"PX-?171|CFZ|OPZ|201[12]-00\d$", "Onyx Pharmaceuticals", D(2013, 10, 1)),
    ("AMGEN", r"MT103", "Micromet", D(2012, 3, 7)),
    ("AMGEN", r"CC-10004", "Celgene", D(2019, 11, 21)),
    ("AMGEN", r"HPN-|HYP\d", "Hyperion Therapeutics", D(2015, 5, 8)),
    ("AMGEN", r"RP103", "Raptor Pharmaceutical Corp", D(2016, 10, 25)),
    ("AMGEN", r"VIB\d", "Viela Bio", D(2021, 3, 15)),
    ("AMGEN", r"TED01RV", None, D(2017, 5, 8)),  # River Vision
    ("AMGEN", r"HZ|HPN-|HYP\d|RP103|VIB\d|TED01RV", "Horizon Therapeutics", D(2023, 10, 6)),
    ("AMGEN", r"CL0\d\d_", "ChemoCentryx", D(2022, 10, 20)),
    # --- Lilly, AbbVie, Abbott, Allergan
    ("ELI LILLY", r"CA225|CP0\d-|CP1\d-|IMCL", "ImClone Systems", D(2008, 11, 25)),
    ("ABBVIE", r"S1\d\d\.", None, D(2010, 2, 16)),  # Solvay
    ("ABBVIE", r"NBI-", "Neurocrine Biosciences", D(2010, 6, 16)),
    ("ABBVIE", r"HULUC", "PDL BioPharma", D(2008, 12, 18)),
    ("ABBVIE", r"IMGN", "ImmunoGen", D(2024, 2, 12)),
    ("ABBVIE", r"CVL-", "Cerevel Therapeutics", D(2024, 8, 1)),
    ("ABBVIE", r"RGX-", "REGENXBIO", D(2021, 11, 16)),
    ("ABBVIE", r"SCRX", None, D(2016, 6, 1)),  # Stemcentrx
    ("ABBVIE", r"\d{4}-\d{3}-\d{3}|(RGH|SCT|LIN|DAL)-(MD|PK)|DUR001|RST-001", "Allergan",
     D(2020, 5, 8)),
    ("ABBOTT", r"S\d{3}\.\d", None, D(2010, 2, 16)),  # Solvay
    ("ABBOTT MEDICAL DEVICES", r"TC\d{6}|HEARTMATE|THORATEC", "Thoratec", D(2015, 10, 8)),
    ("ABBOTT MEDICAL DEVICES", r"AGA-?0", "AGA Medical Holdings", D(2010, 11, 19)),
    (
        "ABBOTT MEDICAL DEVICES",
        r"SJM|CRD|C[RSV]\d{4}|AF\d{4}|CSD|HP-0|C-0\d-|AGA-?0|TC\d{6}|HEARTMATE|MOMENTUM|THORATEC",
        "St. Jude Medical",
        D(2017, 1, 4),
    ),
    ("ABBOTT MEDICAL DEVICES", r"0[2-5]-\d{3}|VISION II", "Guidant", D(2006, 4, 21)),
    ("ALLERGAN", r"MAP0", "MAP Pharmaceuticals", D(2013, 3, 1)),
    ("ALLERGAN", r"ANT-1207", None, D(2016, 1, 7)),  # Anterios
    ("ALLERGAN", r"TAR-100", None, D(2014, 8, 19)),  # Taris
    # --- devices
    ("MEDTRONIC", r"HW-?\w*\d", "HeartWare International", D(2016, 8, 23)),
    ("MEDTRONIC", r"EV3-", "ev3 Inc.", D(2010, 7, 12)),
    ("BOSTON SCIENTIFIC", r"CR-CA-|CLINICALS|VERSION VOM|SEPTAL|PACMAN|OPERA |LEADER V|ACC VERS",
     "Guidant", D(2006, 4, 21)),
    ("STRYKER", r"\d{2,4}[A-Z]?-T-|TORNIER", "Tornier N.V.", D(2015, 10, 1)),
    ("STRYKER", r"\d{2,4}[A-Z]?-T-|TORNIER|WRIGHT|\d\d-SJA-", "Wright Medical Group",
     D(2020, 11, 11)),
    ("ZIMMER BIOMET", r"BMET|BIOMET|GBMET|ORTHO\.CR|INT\.CR|CS-0\d\d|BBI-|BB-IDE", "Biomet, Inc.",
     D(2015, 6, 24)),
    ("INTEGRA", r"DSC127", "Derma Sciences", D(2017, 2, 24)),
    # --- Jazz, Alexion, Regeneron, BioMarin, Teva, Endo, Bausch
    ("JAZZ", r"CLTR|CPX", "Celator Pharmaceuticals", D(2016, 7, 12)),
    ("JAZZ", r"CMX\d", "Chimerix", D(2025, 4, 21)),
    ("JAZZ", r"ONC2\d\d", None, D(2021, 1, 8)),  # Oncoceutics
    ("JAZZ", r"ONC2\d\d", "Chimerix", D(2025, 4, 21)),
    ("JAZZ", r"GW", None, D(2021, 5, 5)),  # GW Pharmaceuticals
    ("JAZZ", r"OMC-", None, D(2005, 6, 24)),  # Orphan Medical
    ("JAZZ", r"ZWI?-?ZW25|ZWI-", "Zymeworks", D(2022, 12, 16)),
    ("ALEXION", r"ACH\d", "Achillion Pharmaceuticals", D(2020, 1, 28)),
    ("ALEXION", r"LAL-|NGLU", "Synageva BioPharma", D(2015, 6, 22)),
    ("ALEXION", r"ENB-", None, D(2012, 2, 8)),  # Enobia
    ("REGENERON", r"CMP-", "Checkmate Pharmaceuticals", D(2022, 5, 31)),
    ("REGENERON", r"DB-", "Decibel Therapeutics", D(2023, 9, 25)),
    ("BIOMARIN", r"PRO(0\d\d|-DMD)", "Prosensa Holding", D(2015, 1, 15)),
    ("TEVA", r"IXL|IXR|BDP", "IVAX Corporation", D(2006, 1, 26)),
    ("TEVA", r"C\d{4,5}/|C2/13", "Cephalon", D(2011, 10, 14)),
    ("TEVA", r"DR-", "Barr Pharmaceuticals", D(2008, 12, 23)),
    ("TEVA", r"SD-809", "Auspex Pharmaceuticals", D(2015, 5, 5)),
    ("TEVA", r"LBR-", None, D(2014, 7, 21)),  # Labrys
    ("ENDO USA", r"AUX", "Auxilium Pharmaceuticals", D(2015, 1, 29)),
    ("ENDO USA", r"IP\d{3}-", "Indevus Pharmaceuticals", D(2009, 3, 23)),
    ("ENDO USA", r"PAR", "Par Pharmaceutical Companies", D(2015, 9, 28)),
    ("ENDO USA", r"FOR01", None, D(2009, 8, 25)),  # ProStrakan
    ("BAUSCH", r"ISTA|VIT-|CL-(S&E|PKT|SAF)", "ISTA Pharmaceuticals", D(2012, 6, 6)),
    ("BAUSCH", r"MNTX", "Progenics Pharmaceuticals", D(2011, 2, 7)),
    ("BAUSCH", r"3200[A-Z]\d", "Wyeth", D(2009, 10, 16)),
    ("BAUSCH", r"RF[A-Z]{2}\d{4}|BZUC|MPUC|MPPK|BUCF|RECD|RNLC|MGIB|MNTX", "Salix Pharmaceuticals",
     D(2015, 4, 1)),
    ("BAUSCH", r"CB-01-02", "Santarus", D(2014, 1, 2)),
    ("BAUSCH", r"DL6049|POLYL", None, D(2011, 12, 9)),  # Dermik, Sanofi's
    # --- buyers outside the universe: the original owner's studies come back
    ("NOVARTIS", r"[VM]\d{2,3}(_\d\d)?P?\d*E?\d*$", "Chiron Corporation", D(2006, 4, 20)),
    ("NOVARTIS", r"AVXS", "AveXis", D(2018, 5, 15)),
    ("NOVARTIS", r"MDCO", "The Medicines Company", D(2020, 1, 6)),
    ("CHIESI", r"MDCO", "The Medicines Company", D(2016, 6, 21)),
    ("CHIESI", r"AEGR", "Aegerion Pharmaceuticals", D(2016, 11, 30)),
    ("AMRYT", r"AEGR", "Aegerion Pharmaceuticals", D(2016, 11, 30)),
    ("MELINTA", r"CE01", "Cempra", D(2017, 11, 3)),
    ("MELINTA", r"MDCO|TMC-", "The Medicines Company", D(2018, 1, 5)),
    ("GENZYME", r"ILX|CAM|CLO2", "ILEX Oncology", D(2004, 12, 20)),
    ("GENZYME", r"AMD\d", "AnorMED", D(2006, 11, 16)),
    ("SANOFI", r"BLU-", "Blueprint Medicines", D(2025, 7, 18)),
    ("GENENTECH", r"PIPF|GIPF", "InterMune", D(2014, 9, 29)),
    ("HOFFMANN LA ROCHE", r"RXDX", "Ignyta", D(2018, 2, 8)),
    ("HOFFMANN LA ROCHE", r"ANA773", "Anadys Pharmaceuticals", D(2011, 11, 23)),
    ("ASTRAZENECA", r"137|2993|BC[AB]\d|DFA\d|CFA\d|H8O", "Amylin Pharmaceuticals",
     D(2012, 8, 8)),
    ("ASTRAZENECA", r"137|2993|BC[AB]\d|DFA\d|CFA\d|H8O|CV181|MB102", "Bristol-Myers Squibb",
     D(2014, 2, 1)),
    ("ASTRAZENECA", r"LAS-MD|LAC-MD", "Forest Laboratories", D(2014, 7, 1)),
    ("TAKEDA", r"AP(24534|32788)", "ARIAD Pharmaceuticals", D(2017, 2, 16)),
    ("TAKEDA", r"AFX", "Affymax", D(2013, 6, 5)),
    ("SHIRE", r"LEVP|HP802|1263-|0624-", "ViroPharma", D(2014, 1, 24)),
    ("SHIRE", r"DX-|EDEMA", "Dyax", D(2016, 1, 22)),
    ("SHIRE", r"PAR-C|TED-C|CL0600", "NPS Pharmaceuticals", D(2015, 2, 21)),
    ("SHIRE", r"TKT", "Transkaryotic Therapies", D(2005, 7, 28)),
    ("ASTELLAS", r"OSI|110-12", "OSI Pharmaceuticals", D(2010, 6, 9)),
    ("ASTELLAS", r"ATX-MTM", "Audentes Therapeutics", D(2020, 1, 15)),
    ("ASTELLAS", r"ISEE|OPH2", "IVERIC bio", D(2023, 7, 11)),
    ("IPSEN", r"MM-398", "Merrimack Pharmaceuticals", D(2017, 4, 3)),
    ("EISAI", r"PALO|IROF|ZYC|DACO|3000-0", "MGI Pharma", D(2008, 1, 28)),
    ("EISAI", r"L1069|L4389|93-04", "Ligand Pharmaceuticals", D(2006, 10, 25)),
    ("EISAI", r"APD356-0\d\d", "Arena Pharmaceuticals", D(2017, 1, 4)),
    ("SOBI|SWEDISH ORPHAN BIOVITRUM", r"AVA-", "Dova Pharmaceuticals", D(2019, 11, 13)),
    ("SOBI|SWEDISH ORPHAN BIOVITRUM", r"PAC\d", "CTI BioPharma", D(2023, 6, 26)),
    ("SUMITOMO|SUMITOVANT", r"MVT-", "Myovant Sciences", D(2023, 3, 10)),
    ("NOVO NORDISK", r"DCR-", "Dicerna Pharmaceuticals", D(2021, 12, 28)),
    # --- others
    ("ASTEX PHARMACEUTICALS", r"AT\d", None, D(2011, 7, 20)),  # Astex Therapeutics, Cambridge
    ("RESHAPE LIFESCIENCES", r"2009-1$|(THE )?REDUCE|RESHAPE", None, D(2017, 10, 2)),  # balloon
    ("VAXART", r"BTA|AP611", "Aviragen Therapeutics", D(2018, 2, 13)),
    ("CELLDEX", r"KTN3379", None, D(2016, 11, 29)),  # Kolltan
    ("CELLDEX", r"CDX", None, D(2008, 3, 8)),  # private until AVANT Immunotherapeutics
    ("CELLDEX", r"", "AVANT Immunotherapeutics", D(2008, 10, 1)),
    ("FOREST", r"CLDA", "Clinical Data", D(2011, 4, 14)),
    ("LIGAND", r"PCO-", "Pharmacopeia", D(2008, 12, 23)),
    ("LIGAND", r"APLINDORE", "Neurogen Corporation", D(2009, 12, 23)),
    ("LIGAND", r"MB07", "Metabasis Therapeutics", D(2010, 1, 27)),
    ("COHERUS", r"SRF", "Surface Oncology", D(2023, 9, 8)),
    ("MYLAN", r"0\d{3}$", "Theravance Biopharma", D(2018, 11, 9)),  # revefenacin
]  # fmt: skip

_ROWS = [
    (i, re.compile(rf"^(?:{s})\b"), re.compile(rf"^(?:{p})"), o, until)
    for i, (s, p, o, until) in enumerate(OWNERS)
]


def owner_then(sponsor: str, study_id: str | None, day: date | None) -> tuple[bool, str | None]:
    """(whether a row of ``OWNERS`` counts, the original company's name or None)."""
    return _then([r for r in _ROWS if r[1].match(norm(sponsor))], study_id, day)


def _then(rows: list, study_id: str | None, day: date | None) -> tuple[bool, str | None]:
    sid = (study_id or "").strip().upper()
    for _, _, pattern, original, until in rows:
        if day is not None and day < until and pattern.match(sid):
            return True, original
    return False, None


def names_then(df: pl.DataFrame, name: str, study_id: str, day: str) -> pl.DataFrame:
    """``df`` with ``sponsor_then``: the sponsor's name on ``day``, null where the original
    company is known to be none of ours."""
    rows = {n: [r for r in _ROWS if r[1].match(norm(n))] for n in df[name].unique() if n}
    cols = df.select(name, study_id, day)
    out = []
    for n, sid, d in cols.iter_rows():
        found, original = _then(rows.get(n) or [], sid, d)
        out.append(original if found else n)
    return df.with_columns(pl.Series("sponsor_then", out, dtype=pl.String))


def unknown_owners(sponsors: pl.DataFrame, min_years: int = 5) -> pl.DataFrame:
    """Studies that look bought but have no row: mapped by the present name of a large sponsor
    (100 or more studies), with an id that starts with letters this sponsor used for less than
    ``min_years`` between its first and last study. Needs ``sponsor``, ``org_study_id``,
    ``first_post_date`` and ``security_id``, one row per study and sponsor, and leaves out the
    studies ``OWNERS`` covers. A count of the limit, not a list of errors: a sponsor's own
    short programme looks the same."""
    x = sponsors.with_columns(
        pl.col("org_study_id").str.to_uppercase().str.extract(r"^\s*([A-Z]{2,})").alias("mark"),
        pl.len().over("sponsor").alias("_all"),
    ).drop_nulls("mark")
    x = x.filter(pl.col("_all") >= 100, pl.col("security_id").is_not_null())
    span = pl.col("first_post_date").max() - pl.col("first_post_date").min()
    x = x.filter(span.over("sponsor", "mark").dt.total_days() < min_years * 365)
    known = [
        owner_then(s, i, d)[0]
        for s, i, d in x.select("sponsor", "org_study_id", "first_post_date").iter_rows()
    ]
    return x.filter(~pl.Series(known, dtype=pl.Boolean)).drop("_all")
