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
day before *until*, the closing of the deal. Where the id alone does not prove it, a fifth entry
is a pattern that must also occur in the study's title or interventions (the drug or device).
``None`` stands for a company that was never in our universe (the study is then nobody's until
the deal). Rows are read from the top; the first that fits and is not over counts, so a study
can pass through two owners (Hyperion, Horizon, Amgen). On and after the last date the present
name counts.

The id is the lead sponsor's, so it says nothing about a collaborator. There the drug does:
``COLLABORATORS`` gives the company that owned a drug at the time an investigator's trial named
the later buyer (Abraxane trials of 2007 show Celgene, which bought Abraxis in 2010).

Every row was checked against the snapshot of 2026-12 (2026-12-24): the ids with the drugs of
their studies, the dates of the studies against the listing's end. It cannot be complete. An
id without a company's mark (a number, "PROTOCOL 1") does not say whose the study was;
``unknown_owners`` counts the studies that look bought but have no row.

**Limit for research.** The rows were written with knowledge of who was bought, and what is
missing is missing for bought companies only. "This company has no trials" therefore still says
a little about a later purchase, and must not be used as a signal or a filter (the measured size
is in ``docs/alpha_research/data_fixes/rebuild_runbook.md``, section 7).
"""

from __future__ import annotations

import re
from datetime import date

import polars as pl

from veyra.alt.sponsors import norm

D = date

# (present sponsor, study id, original company or None, first day of the next owner[, text])
OWNERS: list[tuple] = [
    # --- spin-offs and units whose present name is younger than their studies
    # Schering-Plough bought Organon BioSciences on 2007-11-19 and gave its studies new numbers
    ("ORGANON|MERCK SHARP DOHME", r"P0(5[6-9]|6\d|7\d)\d\d", None, D(2007, 11, 19)),
    ("ORGANON", r"P0\d{4}", "Schering-Plough", D(2009, 11, 4)),
    ("ORGANON", r"DMVT", None, D(2024, 10, 28)),  # Dermavant
    ("ORGANON", r"", "Merck Sharp & Dohme", D(2021, 6, 3)),
    ("VIATRIS", r"AC-?0\d\d", "Actelion", D(2017, 6, 16)),
    ("VIATRIS", r"(AC|ID)-?0\d\d", None, D(2024, 3, 15)),  # Idorsia
    ("VIATRIS", r"[A-C]\d{7}", "Pfizer", D(2020, 11, 16)),
    ("SOLVENTUM|3M", r"KCI|PREV", None, D(2019, 10, 11)),  # Kinetic Concepts, private from 2011
    ("SOLVENTUM", r"011111$", None, D(2019, 10, 11)),  # Spiracur's SNaP, KCI's from 2015
    ("SOLVENTUM", r"", "3M Company", D(2024, 4, 1)),
    ("ZIMVIE", r"[23]\d{3}", None, D(2015, 6, 24)),  # Biomet 3i
    ("ZIMVIE", r"", "Zimmer Biomet", D(2022, 3, 1)),
    ("BIOVERATIV", r"", None, D(2017, 6, 27), "BIVV009|SUTIMLIMAB|TNT009"),  # True North
    ("BIOVERATIV", r"", "Biogen", D(2017, 2, 2)),
    ("BAXALTA", r"OBI-1", None, D(2013, 3, 20)),  # Ipsen's, then Inspiration's
    ("BAXALTA", r"ARC19499", None, D(2010, 10, 5)),  # Archemix
    ("BAXALTA", r"ASKBIO", None, D(2014, 4, 2)),  # Chatham, Asklepios
    ("BAXALTA", r"AES-103", None, D(2014, 7, 7)),  # AesRx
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
    # Inspire's own, renumbered; the two AzaSite studies of 2005 were InSite Vision's
    ("MERCK SHARP DOHME", r"P0863[35]", None, D(2007, 2, 16)),
    ("MERCK SHARP DOHME", r"P086[3-5]\d|044-1\d\d", "Inspire Pharmaceuticals", D(2011, 5, 16)),
    ("MERCK SHARP DOHME", r"(P0\d{4}|[CI]9\d-?\d{3})", "Schering-Plough", D(2009, 11, 4)),
    ("MERCK SHARP DOHME", r"8669-", "ARIAD Pharmaceuticals", D(2010, 5, 5)),
    (
        "MERCK SHARP DOHME",
        r"(01-7|03-1|06-1|08-1|025-1|033-1|041-1)\d\d",
        "Inspire Pharmaceuticals",
        D(2011, 5, 16),
    ),
    ("MERCK SHARP DOHME", r"NV-|1894-|2355-|3682-|6844-|7822-", "Idenix Pharmaceuticals", D(2014, 8, 5)),
    ("MERCK SHARP DOHME", r"OPT-", "Optimer Pharmaceuticals", D(2013, 10, 23)),
    ("MERCK SHARP DOHME", r"3009-", "Cubist Pharmaceuticals", D(2015, 1, 21)),
    ("MERCK SHARP DOHME", r"7962-", "Acceleron Pharma", D(2021, 11, 19)),
    ("ALLERGAN", r"1602-", "Merck Sharp & Dohme", D(2015, 8, 6)),  # ubrogepant, licensed
    # --- Pfizer
    ("PFIZER", r"\d{4}[A-Z]\d?-\d{3,6}", "Wyeth", D(2009, 10, 16)),
    ("PFIZER", r"PRP-|673-", "BioMarin Pharmaceutical", D(2015, 10, 6)),  # talazoparib
    ("PFIZER", r"MDV\d|PRP-|673-", "Medivation", D(2016, 9, 28)),
    ("PFIZER", r"CRPC|S-3100", "Medivation", D(2016, 9, 28), "MDV3100|ENZALUTAMIDE"),
    ("PFIZER", r"FX(-0|1[AB]-)", None, D(2010, 10, 6)),  # FoldRx
    ("PFIZER", r"EXC 001", None, D(2011, 12, 1)),  # Excaliard
    ("PFIZER", r"MENACWY", None, D(2015, 10, 1)),  # GlaxoSmithKline's vaccines
    ("PFIZER", r"216$|224$|670\d01", "Baxter International", D(2014, 12, 1),
     "NEISVAC|MENC|MENINGOCOCC|HEPATITIS|TBE|FSME"),
    ("PFIZER", r"CMEK162|CLGX818", None, D(2015, 3, 2)),  # licensed to Novartis, who ran them
    ("PFIZER", r"CMEK162|CLGX818", "Array BioPharma", D(2019, 7, 30)),
    ("PFIZER", r"CN170", "Bristol-Myers Squibb", D(2016, 7, 9)),  # rimegepant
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
    ("BIOGEN", r"CNF\d", None, D(2006, 5, 31)),  # Conforma
    ("BIOGEN", r"ALK8700", "Alkermes", D(2017, 11, 28)),
    ("BIOGEN", r"273CH", "Nightstar Therapeutics", D(2019, 6, 7)),
    ("BIOGEN", r"RTA|40[28]-C", "Reata Pharmaceuticals", D(2023, 9, 26)),
    ("BIOGEN", r"217-", "Sage Therapeutics", D(2025, 7, 31)),
    # --- Gilead, Bristol, Celgene
    ("GILEAD", r"IMMU|IM-T", "Immunomedics", D(2020, 10, 23)),
    ("GILEAD", r"CVT", "CV Therapeutics", D(2009, 4, 17)),
    ("GILEAD", r"AMB-|(PROTOCOL )?DAR-|ARIES$|EMPOWER", "Myogen", D(2006, 11, 18)),
    ("GILEAD", r"CP-AI-", None, D(2006, 8, 14)),  # Corus
    ("GILEAD", r"MYR\d", None, D(2021, 3, 4)),
    ("GILEAD", r"CB\d{4}|M102|MBX", "CymaBay Therapeutics", D(2024, 3, 22)),
    ("GILEAD", r"SCI-CD47|5F9", "Forty Seven", D(2020, 4, 7)),
    ("GILEAD", r"P7977|P2938", "Pharmasset", D(2012, 1, 18)),
    ("GILEAD", r"101-\d\d", None, D(2011, 4, 8)),  # Calistoga
    ("BRISTOL MYERS SQUIBB", r"MDX", "Medarex", D(2009, 9, 2)),
    ("BRISTOL MYERS SQUIBB", r"KOS-", "Kosan Biosciences", D(2008, 6, 27)),
    ("BRISTOL MYERS SQUIBB", r"INH-|AI472|IGG-CL", "Inhibitex", D(2012, 2, 14)),
    ("BRISTOL MYERS SQUIBB", r"CV027|MYK", "MyoKardia", D(2020, 11, 17)),
    ("BRISTOL MYERS SQUIBB", r"COR01", None, D(2016, 7, 5)),  # Cormorant
    ("BRISTOL MYERS SQUIBB", r"AVID", None, D(2020, 9, 1)),  # Forbius
    # fedratinib: Sanofi's, then Impact Biomedicines', then Celgene's
    ("BRISTOL MYERS SQUIBB", r"(ARD|INT|TES|EFC|TED|TDU|POP|BEX)\d{4,5}$", None, D(2018, 2, 12)),
    ("BRISTOL MYERS SQUIBB", r"(ARD|INT|TES|EFC|TED|TDU|POP|BEX)\d{4,5}$", "Celgene",
     D(2019, 11, 21)),
    ("CELGENE", r"AZA PH|AVIDA", "Pharmion", D(2008, 3, 8)),
    ("CELGENE", r"ABI-?0|CA[0-6]0\d|CVR0|HD0", "Abraxis BioScience", D(2010, 10, 16),
     r"ABI-\d|PACLITAXEL|ABRAXANE|NAB-|DOCETAXEL"),
    ("CELGENE", r"ABI-?0|CA0\d\d", "Abraxis BioScience", D(2010, 10, 16)),
    ("CELGENE", r"GPI-|FJ-228", None, D(2010, 1, 15)),  # Gloucester
    ("CELGENE", r"AVL-", None, D(2012, 3, 7)),  # Avila
    ("CELGENE", r"ACY-", None, D(2016, 12, 16)),  # Acetylon
    ("CELGENE", r"NPI-0052|MRZ-", None, D(2016, 11, 15)),  # Nereus, then Triphase
    ("CELGENE", r"VRXP|GOG-3003", None, D(2017, 10, 2), "VTX-2337|MOTOLIMOD"),  # VentiRx
    ("CELGENE", r"RPC0", "Receptos", D(2015, 8, 28)),
    ("CELGENE", r"JCAR", "Juno Therapeutics", D(2018, 3, 6)),
    ("CELGENE", r"ACE-(ST|MM)-", None, D(2016, 12, 16)),  # Acetylon
    # --- Amgen
    ("AMGEN", r"PX-?171", None, D(2009, 11, 17)),  # Proteolix
    ("AMGEN", r"PX-?171|CFZ|OPZ|201[12]-00\d$", "Onyx Pharmaceuticals", D(2013, 10, 1)),
    ("AMGEN", r"MT103", "Micromet", D(2012, 3, 7)),
    ("AMGEN", r"CC-10004", "Celgene", D(2019, 11, 21)),
    ("AMGEN", r"HPN-|HYP\d", "Hyperion Therapeutics", D(2015, 5, 8)),
    ("AMGEN", r"RP103", "Raptor Pharmaceutical Corp", D(2016, 10, 25)),
    ("AMGEN", r"VIB\d", "Viela Bio", D(2021, 3, 15)),
    ("AMGEN", r"TED01RV|DME01RV", None, D(2017, 5, 8)),  # River Vision
    ("AMGEN", r"MPEX", None, D(2015, 10, 3)),  # Mpex, then Aptalis and Tripex
    ("AMGEN", r"MPEX", "Raptor Pharmaceutical Corp", D(2016, 10, 25)),
    ("AMGEN", r"TNB", None, D(2021, 10, 19)),  # Teneobio
    ("AMGEN", r"HZ|HPN-|HYP\d|RP103|VIB\d|TED01RV|DME01RV|MPEX", "Horizon Therapeutics", D(2023, 10, 6)),
    ("AMGEN", r"CL0\d\d_", "ChemoCentryx", D(2022, 10, 20)),
    # --- Lilly, AbbVie, Abbott, Allergan
    ("ELI LILLY", r"CA225|CP0\d-|CP1\d-|IMCL", "ImClone Systems", D(2008, 11, 25)),
    ("ELI LILLY", r"13[489]\d\d", "ImClone Systems", D(2008, 11, 25),
     "IMC-|1121B|CIXUTUMUMAB|RAMUCIRUMAB|CETUXIMAB"),
    ("ELI LILLY", r"17\d{3}|AM0010", "ARMO BioSciences", D(2018, 6, 22), "PEGILODECAKIN|AM0010"),
    ("ELI LILLY", r"17\d{3}", "Dermira", D(2020, 2, 20), "LEBRIKIZUMAB"),
    ("ELI LILLY", r"17477", "Loxo Oncology", D(2019, 2, 15)),
    ("ELI LILLY", r"16[89]\d\d", "CoLucid Pharmaceuticals", D(2017, 3, 1), "LASMIDITAN|COL-144"),
    ("ELI LILLY", r"16905", "CoLucid Pharmaceuticals", D(2017, 3, 1)),
    ("ELI LILLY", r"ART-01", None, D(2014, 1, 1)),  # Arteaus
    ("ELI LILLY", r"SIG-001", "Sigilon Therapeutics", D(2023, 8, 14)),
    ("ELI LILLY", r"VT-1", "Verve Therapeutics", D(2025, 7, 25)),
    ("ELI LILLY", r"CRV-", None, D(2025, 12, 31)),  # Curevo
    ("ELI LILLY", r"18828", None, D(2023, 8, 14), "BIMAGRUMAB"),  # Versanis
    ("ABBVIE", r"S1\d\d\.", None, D(2010, 2, 16)),  # Solvay
    ("ABBVIE", r"NBI-", "Neurocrine Biosciences", D(2010, 6, 16)),
    ("ABBVIE|ABBOTT", r"HULUC|M200|206|PDL192", "PDL BioPharma", D(2008, 12, 18)),
    ("ABBVIE|ABBOTT", r"HULUC|M200|206|PDL192", "Facet Biotech", D(2010, 4, 21)),
    ("ABBVIE", r"TNB383", None, D(2021, 6, 24)),  # Teneobio
    ("ABBVIE", r"IMGN", "ImmunoGen", D(2024, 2, 12)),
    ("ABBVIE", r"CVL-", "Cerevel Therapeutics", D(2024, 8, 1)),
    ("ABBVIE", r"RGX-", "REGENXBIO", D(2021, 11, 16)),
    ("ABBVIE", r"SCRX", None, D(2016, 6, 1)),  # Stemcentrx
    ("ABBVIE", r"\d{4}-\d{3}-\d{3}|(RGH|SCT|LIN|DAL)-(MD|PK)|DUR001|RST-001", "Allergan",
     D(2020, 5, 8)),
    ("ABBOTT", r"S\d{3}\.\d", None, D(2010, 2, 16)),  # Solvay
    # Abbott Medical Devices is St. Jude Medical, joined with Abbott Vascular: before the deal every
    # study is St. Jude's but for the companies bought by either and for Abbott Vascular's own
    ("ABBOTT MEDICAL OPTICS", r"OMC-C", None, D(2013, 8, 24)),  # OptiMedica
    ("ABBOTT MEDICAL OPTICS", r"", "Advanced Medical Optics", D(2009, 2, 26)),
    ("ABBOTT MEDICAL DEVICES", r"0[2-5]-\d{3}|VISION II|99-70\d|FRONTIER|VERSION VOM", "Guidant",
     D(2006, 4, 21)),
    ("ABBOTT MEDICAL DEVICES", r"PROTOCOL #0[34]01", None, D(2009, 11, 4)),  # Evalve
    ("ABBOTT MEDICAL DEVICES", r"SFA-1|IDEV|I-1 -", None, D(2013, 8, 15)),
    ("ABBOTT MEDICAL DEVICES", r"CS-03$", None, D(2015, 9, 1)),  # Tendyne
    ("ABBOTT MEDICAL DEVICES", r"ORBIT|CLARITY|TRUTH|CLN-00\d\d-P", "Cardiovascular Systems",
     D(2023, 4, 27)),
    ("ABBOTT MEDICAL DEVICES", r"(C-|E-|REAF|REDO-)FIRM|CLN - 1", None, D(2014, 12, 1)),  # Topera
    ("ABBOTT MEDICAL DEVICES", r"LXP-|PED-001", None, D(2011, 8, 3)),  # Levitronix
    ("ABBOTT MEDICAL DEVICES", r"TC-?\d{6}|HEARTMATE|THORATEC|BENEMACS|LXP-|PED-001|PHPCE",
     "Thoratec", D(2015, 10, 8)),
    ("ABBOTT MEDICAL DEVICES", r"AGA-?0|CL00", "AGA Medical Holdings", D(2010, 11, 19)),
    ("ABBOTT MEDICAL DEVICES", r"VP-00|EFFICAS", None, D(2013, 8, 20)),  # Endosense
    ("ABBOTT MEDICAL DEVICES", r"\d\d-SMI-", None, D(2015, 5, 1)),  # Spinal Modulation
    ("ABBOTT MEDICAL DEVICES",
     r"\d\d-\d{3}[A-D]?\b|\d{3}-00|AV[DJ]|F?33070|PROTOCOL #M|040[01]|EU-09|(C-|E-|REAF|REDO-)FIRM|"
     r"CLN - 1|SFA-1|IDEV|I-1 -|CS-03$", "Abbott Laboratories", D(2017, 1, 4)),
    ("ABBOTT MEDICAL DEVICES", r"", "St. Jude Medical", D(2017, 1, 4)),
    ("ALLERGAN", r"MAP0", "MAP Pharmaceuticals", D(2013, 3, 1)),
    ("ALLERGAN", r"ANT-1207", None, D(2016, 1, 7)),  # Anterios
    ("ALLERGAN", r"TAR-100", None, D(2014, 8, 19)),  # Taris
    ("ALLERGAN", r"RM-131", None, D(2016, 12, 15)),  # Motus
    # --- devices
    ("MEDTRONIC", r"HW-?\w*\d", "HeartWare International", D(2016, 8, 23)),
    ("MEDTRONIC ENDOVASCULAR", r"P-?99\d|P-2850", None, D(2010, 4, 21)),  # Invatec
    # VNUS (ClosureFast), then Covidien; Sapheon (VenaSeal), private until about August 2014
    ("MEDTRONIC ENDOVASCULAR", r"(CVL|CLF|RFS)-\d\d-", "VNUS Medical", D(2009, 6, 17)),
    ("MEDTRONIC ENDOVASCULAR", r"(CVL|CLF|RFS)-\d\d-", "Covidien", D(2015, 1, 27)),
    ("MEDTRONIC ENDOVASCULAR", r"CP-1\d{4}-01", None, D(2014, 8, 29)),
    ("MEDTRONIC NEUROVASCULAR", r"COVPUFS", None, D(2009, 6, 23)),  # Chestnut's Pipeline
    ("MEDTRONIC", r"EV3-", "ev3 Inc.", D(2010, 7, 12)),
    ("MEDTRONIC", r"EV3-", "Covidien", D(2015, 1, 27)),
    ("MEDTRONIC NEUROVASCULAR", r"", "ev3 Inc.", D(2010, 7, 12)),
    ("MEDTRONIC NEUROVASCULAR", r"", "Covidien", D(2015, 1, 27)),
    ("MEDTRONIC ENDOVASCULAR", r"P-\d{4}|FHT|DEFINITIVE", "ev3 Inc.", D(2010, 7, 12)),
    ("MEDTRONIC ENDOVASCULAR", r"P-\d{4}|FHT|DEFINITIVE|CIP 012|CP-?100|CVJ", "Covidien",
     D(2015, 1, 27)),
    ("MEDTRONIC SPINE", r"SP0\d0\d|LSS-", "Kyphon", D(2007, 11, 2)),
    ("MEDTRONIC", r"TP-0", None, D(2011, 1, 13), "RENAL DENERVATION|SYMPLICITY"),  # Ardian
    ("MEDTRONIC", r"", "ATS Medical", D(2010, 8, 12), r"\bATS\b"),
    ("MEDTRONIC", r"PS-0", None, D(2008, 11, 1), "CRYO"),  # CryoCath
    ("MEDTRONIC", r"CIP-140", None, D(2015, 10, 1), "TWELVE|TMVR"),
    ("MEDTRONIC", r"CP-000", None, D(2022, 8, 30), "AFFERA|SPHERE"),
    ("MEDTRONIC", r"CIRCULITE", None, D(2013, 12, 2)),
    ("BOSTON SCIENTIFIC", r"CR-CA-|CLINICALS|VERSION VOM|SEPTAL|PACMAN|OPERA |LEADER V|ACC VERS|"
     r"VR2045885|BELUGA", "Guidant", D(2006, 4, 21)),
    ("BOSTON SCIENTIFIC", r"GL-AF", "CryoCor", D(2008, 5, 28)),
    ("BOSTON SCIENTIFIC", r"VAP|G040148|B[CG][CG]20|TS-10|BTG|CUC|CGC|EKOS|UFHYS", None,
     D(2019, 8, 19)),  # BTG with Biocompatibles, EKOS, Galil and TheraSphere
    ("BOSTON SCIENTIFIC", r"MC0602|PE1\d{3}|U0552", "American Medical Systems", D(2011, 6, 17)),
    ("BOSTON SCIENTIFIC", r"MC0602|PE1\d{3}|U0552", "Endo Pharmaceuticals", D(2015, 8, 3)),
    ("BOSTON SCIENTIFIC", r"CS0\d{3}", None, D(2021, 8, 6), "IOWA APPROACH|FARAPULSE|PULSED"),
    ("BOSTON SCIENTIFIC", r"DN-\d{5}|FACTS S-ICD", None, D(2012, 6, 8)),  # Cameron Health
    ("BOSTON SCIENTIFIC", r"JETSTENT|PEARL|PERFUSE|D1\d{3}", "Possis Medical", D(2008, 4, 2),
     "ANGIOJET|JETSTREAM|THROMBECTOMY"),
    ("BOSTON SCIENTIFIC", r"JETSTENT|PEARL|PERFUSE|D1\d{3}", None, D(2014, 8, 29)),  # Medrad
    ("BOSTON SCIENTIFIC", r"0\d-0\d|PROTOCOL #0903", None, D(2010, 10, 26),
     "THERMOPLASTY|ALAIR"),  # Asthmatx
    ("BOSTON SCIENTIFIC", r"ST10|CT100", None, D(2011, 3, 3), "WATCHMAN"),  # Atritech
    ("BOSTON SCIENTIFIC", r"08-VISS", None, D(2019, 6, 12)),  # Vertiflex
    ("BOSTON SCIENTIFIC", r"CP0015", None, D(2023, 11, 17), "INTRACEPT|CLBP"),  # Relievant
    ("BOSTON SCIENTIFIC", r"2010-001|SOLACE", None, D(2015, 12, 31), "EMBOZENE|ONCO-?DOX|DEB-"),
    ("BOSTON SCIENTIFIC", r"AGX", None, D(2018, 10, 16)),  # Augmenix
    ("BOSTON SCIENTIFIC", r"CI 036|STE-HUM", None, D(2018, 8, 1)),  # Novate, Veniti
    ("C R BARD", r"CL00\d\d-", None, D(2011, 12, 20), "LUTONIX|MOXY"),
    ("PHILIPS", r"T[AD] ?0|CA 01|2009-A$", None, D(2020, 9, 1), "TACK"),  # Intact Vascular
    ("CORDIS", r"COSTAR|CP-01$", "Conor Medsystems", D(2007, 2, 1)),
    ("EDWARDS", r"CB1-|TR1-1", None, D(2017, 1, 23)),  # Valtech Cardio
    ("EDWARDS", r"CIP-310", None, D(2015, 8, 26)),  # CardiAQ
    ("EDWARDS", r"HM[CEF]", None, D(2017, 12, 1)),  # Harpoon
    ("EDWARDS", r"INVL", None, D(2024, 8, 30)),  # Innovalve
    ("STRYKER NEUROVASCULAR", r"T4902|SENAT|IRISS", "Boston Scientific", D(2011, 1, 3)),
    ("STRYKER NEUROVASCULAR", r"INT-(LR|REG)-|DQR003", None, D(2011, 10, 3)),  # Concentric
    ("STRYKER", r"STAR 8", None, D(2014, 8, 1)),  # Small Bone Innovations
    ("STRYKER", r"G100284", "Tornier N.V.", D(2015, 10, 1)),
    ("STRYKER", r"\d{2,4}[A-Z]?-T-|TORNIER", "Tornier N.V.", D(2015, 10, 1)),
    ("STRYKER", r"\d{2,4}[A-Z]?-[TW]-|TORNIER|WRIGHT|\d\d-SJA-|[A-Z]{2}\d\d-(TAR|SAL)|INT19-|G100284",
     "Wright Medical Group",
     D(2020, 11, 11)),
    ("ZIMMER BIOMET", r"BMET|BIOMET|GBMET|ORTHO\.CR|INT\.CR|CS-0\d\d|BBI-|BB-IDE|CS-101P|CA4$|JP12|IDE: G100123|"
     r"ORTHO\.CA", "Biomet, Inc.", D(2015, 6, 24)),
    ("ZIMMER BIOMET", r"121509|090809", "Biomet, Inc.", D(2015, 6, 24), "VANGUARD"),
    ("INTEGRA", r"TEI-", None, D(2015, 7, 17)),
    ("INTEGRA", r"CPR005", None, D(2010, 1, 21)),  # Acclarent
    ("INTEGRA", r"CPR005", "Johnson & Johnson", D(2024, 4, 1)),
    ("INTEGRA", r"DSC127", "Derma Sciences", D(2017, 2, 24)),
    # --- Jazz, Alexion, Regeneron, BioMarin, Teva, Endo, Bausch
    ("JAZZ", r"CLTR|CPX", "Celator Pharmaceuticals", D(2016, 7, 12)),
    ("JAZZ", r"CMX\d", "Chimerix", D(2025, 4, 21)),
    ("JAZZ", r"PGX-|CNTX-|IRB 63137", None, D(2019, 7, 26)),  # ParinGenix, then Cantex
    ("JAZZ", r"PGX-|CNTX-|IRB 63137", "Chimerix", D(2025, 4, 21)),
    ("JAZZ", r"ONC[02]\d\d|00001$", None, D(2021, 1, 8), "ONC201|ONC206|DORDAVIPRONE"),  # Oncoceutics
    ("JAZZ", r"ONC[02]\d\d|00001$", "Chimerix", D(2025, 4, 21), "ONC201|ONC206|DORDAVIPRONE"),
    ("JAZZ", r"CX-8998", None, D(2019, 8, 1)),  # Cavion
    ("JAZZ", r"RD 305|\d{3}EUSA|AZPO2", None, D(2012, 6, 12)),  # EUSA Pharma
    ("JAZZ", r"ADX-N05", None, D(2014, 1, 13)),  # Aerial BioPharma
    ("JAZZ", r"P2006-05", None, D(2014, 1, 23)),  # Gentium
    ("JAZZ", r"GW", None, D(2021, 5, 5)),  # GW Pharmaceuticals
    ("JAZZ", r"OMC-", None, D(2005, 6, 24)),  # Orphan Medical
    ("JAZZ", r"ZWI?-?ZW25|ZWI-", "Zymeworks", D(2022, 12, 16)),
    ("ALEXION", r"ACH\d", "Achillion Pharmaceuticals", D(2020, 1, 28)),
    ("ALEXION", r"LAL-|NGLU", "Synageva BioPharma", D(2015, 6, 22)),
    ("ALEXION", r"ENB-", None, D(2012, 2, 8)),  # Enobia
    ("ALEXION", r"WTX101", None, D(2018, 4, 6)),  # Wilson
    ("ALEXION", r"SYNT001", None, D(2018, 11, 2)),  # Syntimmune
    ("ALEXION", r"1\d-\d{3}$|ALXN2070", "Portola Pharmaceuticals", D(2020, 7, 2),
     "ANDEXANET|BETRIXABAN|CERDULATINIB"),
    ("REGENERON", r"CMP-", "Checkmate Pharmaceuticals", D(2022, 5, 31)),
    ("REGENERON", r"DB-", "Decibel Therapeutics", D(2023, 9, 25)),
    ("BIOMARIN", r"DMD11\d{4}|114673", None, D(2014, 1, 13)),  # GlaxoSmithKline ran drisapersen
    ("BIOMARIN", r"DMD11\d{4}|114673", "Prosensa Holding", D(2015, 1, 15)),
    ("BIOMARIN", r"PRO(0\d\d|-DMD)", "Prosensa Holding", D(2015, 1, 15)),
    ("TEVA", r"IXL|IXR|BDP", "IVAX Corporation", D(2006, 1, 26)),
    ("TEVA", r"C\d{4,5}/", "Cephalon", D(2011, 10, 14)),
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
    ("BAUSCH", r"CB-01-02", None, D(2008, 12, 11)),  # Cosmo's, licensed to Santarus
    ("BAUSCH", r"CB-01-02", "Santarus", D(2014, 1, 2)),
    ("BAUSCH", r"TRN.002|NP303", None, D(2008, 12, 8)),  # Trine's, then Napo's crofelemer
    ("BAUSCH", r"TRN.002|NP303|33DA|BFPS|CFHD|OSBP|CL SLP", "Salix Pharmaceuticals",
     D(2015, 4, 1)),
    ("BAUSCH", r"2009\d{4}|2010\d{4}", "Amgen", D(2012, 4, 1), "AMG 827"),
    ("BAUSCH", r"SP333", "Synergy Pharmaceuticals", D(2019, 3, 6)),
    ("BAUSCH", r"BVF-", "Biovail Corporation", D(2010, 9, 28)),
    ("BAUSCH", r"NVU-", None, D(2019, 12, 19)),  # Novaliq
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
    ("SHIRE", r"LEVP", None, D(2008, 10, 21)),  # Lev, not listed
    ("SHIRE", r"LEVP|HP802|1263-|0624-", "ViroPharma", D(2014, 1, 24)),
    ("SHIRE", r"DX-|EDEMA", "Dyax", D(2016, 1, 22)),
    ("SHIRE", r"PAR-C|TED-C|CL0600", "NPS Pharmaceuticals", D(2015, 2, 21)),
    ("SHIRE", r"TKT", "Transkaryotic Therapies", D(2005, 7, 28)),
    ("ASTELLAS", r"OSI|110-12", "OSI Pharmaceuticals", D(2010, 6, 9)),
    ("ASTELLAS", r"ATX-MTM", "Audentes Therapeutics", D(2020, 1, 15)),
    ("ASTELLAS", r"ISEE|OPH2", "IVERIC bio", D(2023, 7, 11)),
    ("IPSEN", r"MM-398", "Merrimack Pharmaceuticals", D(2017, 4, 3)),
    ("EISAI", r"3000-0", "Guilford Pharmaceuticals", D(2005, 10, 3)),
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
    ("FOREST", r"CLDA|PGX", "Clinical Data", D(2011, 4, 14)),
    # Axcan, then private (Aptalis, with Eurand)
    ("FOREST", r"ITO(FD|DG|LES)|UMT\d|NCXDE|REC-C|VIO16|PYLH", "Axcan Pharma", D(2008, 2, 26)),
    (
        "FOREST",
        r"ITO(FD|DG|LES)|UMT\d|NCXDE|REC-C|VIO16|PYLH|EUR-1|PR-0|CD-ME|ODO-P8|MA-LA|APT-",
        None,
        D(2014, 1, 31),
    ),
    ("FOREST", r"P0\d{4}", "Merck Sharp & Dohme", D(2014, 1, 10), "ASENAPINE"),
    ("FOREST", r"\d{7}", "Procter & Gamble", D(2009, 10, 30), "AZIMILIDE"),
    ("PACIRA", r"FX006", "Flexion Therapeutics", D(2021, 11, 19)),
    ("PACIRA", r"MYO-", None, D(2019, 4, 9)),  # MyoScience
    ("SUPERNUS", r"547-|217-", "Sage Therapeutics", D(2025, 7, 31)),
    ("EMERGENT", r"PXVX", None, D(2018, 10, 4)),  # PaxVax
    ("EMERGENT", r"H-406", None, D(2017, 10, 6)),  # Acambis, then Sanofi
    ("EMERGENT", r"(VA|AX|BT)-?0", None, D(2014, 2, 21)),  # Cangene
    ("AMAG", r"17P", None, D(2014, 11, 12)),  # Lumara
    ("VERTEX", r"VCH", None, D(2009, 3, 12)),  # ViroChem
    ("HORIZON", r"M040\d", None, D(2016, 1, 13), "PEGLOTICASE"),  # Crealta, Savient's estate
    ("LIGAND", r"PCO-", "Pharmacopeia", D(2008, 12, 23)),
    ("LIGAND", r"APLINDORE", "Neurogen Corporation", D(2009, 12, 23)),
    ("LIGAND", r"MB07", "Metabasis Therapeutics", D(2010, 1, 27)),
    ("COHERUS", r"SRF", "Surface Oncology", D(2023, 9, 8)),
    ("MYLAN", r"0\d{3}$", "Theravance Biopharma", D(2018, 11, 9)),  # revefenacin
]  # fmt: skip

# (collaborator, drug or device in the title or interventions, company that had it, until)
COLLABORATORS: list[tuple[str, str, str | None, date]] = [
    (
        "CELGENE",
        r"ABRAXANE|NAB-|NAB PACLI|ABI-007|ALBUMIN|NANOPARTICLE",
        "Abraxis BioScience",
        D(2010, 10, 16),
    ),
    ("CELGENE", r"ROMIDEPSIN|DEPSIPEPTIDE|FK228", None, D(2010, 1, 15)),  # Gloucester
    (
        "CELGENE",
        r"^(?!.*(LENALID|REVLIMID|THALID)).*(AZACIT|AZACYT|VIDAZA)",
        "Pharmion",
        D(2008, 3, 8),
    ),
    (
        "MERCK SHARP DOHME",
        r"TEMOZOLOMIDE|TEMOD[AO]|PEG-?INTRON|ALF?F?A-? ?2B|INFLIXIMAB|"
        r"POSACONAZOLE|INTEGRILIN|EPTIFIBATIDE|GOLIMUMAB|MOMETASONE",
        "Schering-Plough",
        D(2009, 11, 4),
    ),
    (
        "PFIZER",
        r"TEMSIROLIMUS|TORISEL|ETANERCEPT|ENBREL|SIROLIMUS|VENLAFAXINE|TIGECYCLINE|"
        r"GEMTUZUMAB|METHYLNALTREXONE|BOSUTINIB|NERATINIB",
        "Wyeth",
        D(2009, 10, 16),
    ),
    ("PFIZER", r"MDV3100|ENZALUTAMIDE", "Medivation", D(2016, 9, 28)),
    ("PFIZER", r"BINIMETINIB|ENCORAFENIB|MEK162|LGX818", "Array BioPharma", D(2019, 7, 30)),
    (
        "ELI LILLY",
        r"CETUXIMAB|ERBITUX|RAMUCIRUMAB|IMC-|CIXUTUMUMAB",
        "ImClone Systems",
        D(2008, 11, 25),
    ),
    ("AMGEN", r"CARFILZOMIB", "Onyx Pharmaceuticals", D(2013, 10, 1)),
    ("JAZZ", r"CPX-351|VYXEOS", "Celator Pharmaceuticals", D(2016, 7, 12)),
    ("JAZZ", r"CANNABIDIOL|EPIDIOLEX|NABIXIMOLS|SATIVEX", None, D(2021, 5, 5)),  # GW
    ("ABBOTT MEDICAL DEVICES", r"", "St. Jude Medical", D(2017, 1, 4)),
    ("MEDTRONIC NEUROVASCULAR", r"", "ev3 Inc.", D(2010, 7, 12)),
    ("MEDTRONIC MITG|MEDTRONIC NEUROVASCULAR", r"", "Tyco Healthcare", D(2015, 1, 27)),
]


def _compiled(rows: list) -> list:
    """(sponsor, id pattern, text pattern or None, original, until) of ``OWNERS``."""
    return [
        (
            re.compile(rf"^(?:{s})\b"),
            re.compile(rf"^(?:{p})"),
            re.compile(t[0]) if t else None,
            o,
            d,
        )
        for s, p, o, d, *t in rows
    ]


_ROWS = _compiled(OWNERS)
_COLLAB = _compiled([(s, "", o, d, t) for s, t, o, d in COLLABORATORS])


def owner_then(
    sponsor: str, study_id: str | None, day: date | None, text: str = ""
) -> tuple[bool, str | None]:
    """(whether a row of ``OWNERS`` counts, the original company's name or None). ``text`` is the
    study's title and interventions; without it the rows that ask for a drug do not count."""
    return _then([r for r in _ROWS if r[0].match(norm(sponsor))], study_id, day, text)


def _then(rows: list, study_id: str | None, day: date | None, text: str | None):
    sid, words = (study_id or "").strip().upper(), (text or "").upper()
    for _, pattern, drug, original, until in rows:
        if day is None or day >= until or not pattern.match(sid):
            continue
        if drug is None or drug.search(words):
            return True, original
    return False, None


def names_then(
    df: pl.DataFrame,
    name: str,
    study_id: str,
    day: str,
    text: str | None = None,
    role: str | None = None,
) -> pl.DataFrame:
    """``df`` with ``sponsor_then``: the sponsor's name on ``day``, null where the original
    company is known to be none of ours. Rows whose ``role`` is "collaborator" go by the drug in
    ``text`` (``COLLABORATORS``), all others by the study id."""
    names = [(n, norm(n)) for n in df[name].unique() if n]
    lead = {n: [r for r in _ROWS if r[0].match(k)] for n, k in names}
    other = {n: [r for r in _COLLAB if r[0].match(k)] for n, k in names}
    cols = df.select(
        name,
        study_id,
        day,
        (pl.col(text) if text else pl.lit("")).alias("_text"),
        (pl.col(role) if role else pl.lit("lead")).alias("_role"),
    )
    out = []
    for n, sid, d, t, r in cols.iter_rows():
        rows = (other if r == "collaborator" else lead).get(n)
        found, original = _then(rows, sid, d, t) if rows else (False, None)
        out.append(original if found else n)
    return df.with_columns(pl.Series("sponsor_then", out, dtype=pl.String))


def unknown_owners(sponsors: pl.DataFrame, min_years: int = 5) -> pl.DataFrame:
    """Studies that look bought but have no row: mapped by the present name of a large sponsor
    (100 or more studies), with an id that starts with letters this sponsor used for less than
    ``min_years`` between its first and last study. Needs ``sponsor``, ``org_study_id``,
    ``first_post_date`` and ``security_id``, with ``text`` (title and interventions) if at hand,
    one row per study and sponsor, and leaves out the
    studies ``OWNERS`` covers. A count of the limit, not a list of errors: a sponsor's own
    short programme looks the same."""
    x = sponsors.with_columns(
        pl.col("org_study_id").str.to_uppercase().str.extract(r"^\s*([A-Z]{2,})").alias("mark"),
        pl.len().over("sponsor").alias("_all"),
    ).drop_nulls("mark")
    x = x.filter(pl.col("_all") >= 100, pl.col("security_id").is_not_null())
    span = pl.col("first_post_date").max() - pl.col("first_post_date").min()
    x = x.filter(span.over("sponsor", "mark").dt.total_days() < min_years * 365)
    text = pl.col("text") if "text" in x.columns else pl.lit("").alias("text")
    known = [
        owner_then(s, i, d, t)[0]
        for s, i, d, t in x.select("sponsor", "org_study_id", "first_post_date", text).iter_rows()
    ]
    return x.filter(~pl.Series(known, dtype=pl.Boolean)).drop("_all")
