"""Who held a device approval (PMA) or a drug application on the day of an FDA action.

openFDA gives every PMA and every drug application with its *present* holder, on all rows back
to the first: Guidant's defibrillator supplements of 2005 say "Boston Scientific", Celgene's
Revlimid of 2005 "BRISTOL MYERS SQUIBB". Mapped at their own date they would be news of the
buyer years before the deal: a look-ahead (``trial_owners`` is the same for trials).

The number stays with the product, so the lists go by number: a group of numbers and the chain
of their former holders, each with the first day of the next one (the closing of the deal). From
the last day on the present holder counts. ``None`` is a holder that was never in our universe
(private or foreign): the row is then nobody's. ``FOR_GOOD`` ends a chain whose last holder is
right today, where the present name does not lead to it.

Written 2026-12-24 from the snapshot of 2026-12: every number mapped to a company of the
universe was looked at (PMAs all; applications the NDAs and BLAs), against what is known of the
deals. **Limits.** (1) Generics (ANDAs) are hardly covered: whole portfolios changed hands
without a list. (2) A day in a comment marked "about" is not proven to the day. (3) What is
missing is missing where a deal was overlooked, so for bought companies: "this company has no
approvals" (or no PMAs) must not be used as a signal or a filter
(``docs/alpha_research/data_fixes/rebuild_runbook.md``, section 7). ``not_checked`` lists the
mapped numbers of a new download that no one has looked at.
"""

from __future__ import annotations

import re
from datetime import date

import polars as pl

D = date
FOR_GOOD = date(9999, 12, 31)

Chain = tuple[tuple[str | None, date], ...]

# --- chains used more than once
_GUIDANT: Chain = (("Guidant", D(2006, 4, 21)),)
_ST_JUDE: Chain = (("St. Jude Medical", D(2017, 1, 4)),)
_AGA: Chain = (("AGA Medical", D(2010, 11, 19)), *_ST_JUDE)
_AMS: Chain = (("American Medical Systems", D(2011, 6, 17)), ("Endo", D(2015, 8, 3)))
_EV3: Chain = (("ev3 Inc", D(2010, 7, 12)), ("Covidien", D(2015, 1, 27)))
_AMO: Chain = (("Advanced Medical Optics", D(2009, 2, 26)),)
_AMO_JNJ: Chain = (*_AMO, ("Abbott Laboratories", D(2017, 2, 27)))
_CYTYC: Chain = (("Cytyc", D(2007, 10, 22)),)
_AXONICS = ("Axonics", D(2024, 11, 15))
_APOLLO = ("Apollo Endosurgery", D(2023, 4, 4))
_DURASEAL: Chain = (
    (None, D(2006, 8, 1)),  # Confluent Surgical
    ("Tyco Healthcare", D(2007, 7, 2)),
    ("Covidien", D(2014, 1, 15)),
)

PMA_OWNERS: list[tuple[str, Chain]] = [
    # --- now Abbott
    (
        "P010032 P030035 P030054 P040021 P100029 P110016 P140009 P140033 P810002 P880086 P910023 "
        "P950022 P960013 P960030 P970013 P130026 P960016",
        _ST_JUDE,
    ),
    ("P000039 P020024 P040040", _AGA),  # Amplatzer
    ("P060040", (("Thoratec", D(2015, 10, 8)), *_ST_JUDE)),  # HeartMate II
    ("P100045", ((None, D(2014, 5, 30)), *_ST_JUDE)),  # CardioMEMS
    ("P020047 P040012 P970020 P910031 P890043 P810046", _GUIDANT),  # stents, not Abbott's own
    ("P880031 P880070 P960034", _AMO),
    # NMP22: Matritech, then Inverness (Alere)
    ("P940035", (("Matritech", D(2007, 12, 12)), ("Alere", D(2017, 10, 3)))),
    # --- now Boston Scientific
    (
        "P010012 P030005 P050046 P800019 P820022 P830026 P830060 P840068 P860007 P890061 P910020 "
        "P910073 P910077 P930035 P940008 P940031 P950001 P960004 P960006 P960040",
        _GUIDANT,
    ),
    ("P000053 P010020 P920023 N970012", _AMS),
    ("P000043", ((None, D(2004, 7, 15)), *_AMS)),  # TherMatrx
    # AngioJet: Possis, then Bayer's Medrad
    ("P980037", (("Possis Medical", D(2008, 4, 2)), (None, D(2014, 8, 29)))),
    ("P000020", (("C.R. Bard", D(2013, 11, 1)),)),  # Stinger, Bard's electrophysiology
    ("P050024", (("CryoCor", D(2008, 5, 28)),)),
    ("P050025", ((None, D(2007, 1, 3)),)),  # EndoTex; the day is about right
    ("P030017", ((None, D(2004, 6, 1)),)),  # Advanced Bionics, the nerve stimulators
    # the cochlear implants went back to their founders, then to Sonova
    ("P960058", ((None, D(2004, 6, 1)), ("Boston Scientific", D(2008, 1, 3)), (None, FOR_GOOD))),
    ("P080032", ((None, D(2010, 10, 26)),)),  # Asthmatx
    ("P110042", ((None, D(2012, 6, 8)),)),  # Cameron Health
    ("P140004", ((None, D(2019, 6, 12)),)),  # Vertiflex
    ("P140008", (_APOLLO,)),  # Orbera
    (
        "P140012",  # ReShape's balloon
        ((None, D(2017, 10, 2)), ("ReShape Lifesciences", D(2018, 12, 17)), _APOLLO),
    ),
    ("P140026", (("Silk Road Medical", D(2024, 9, 17)),)),
    ("P180046 P190006", (_AXONICS,)),
    ("P170023", ((None, D(2021, 2, 25)), _AXONICS)),  # Bulkamid, Contura
    ("P200036", ((None, D(2026, 7, 1)),)),  # eCoin, Valencia Technologies; about, first half 2026
    ("P050053", (("Medtronic", FOR_GOOD),)),  # Infuse; one supplement names another firm
    # --- now Medtronic
    ("P100047", (("HeartWare", D(2016, 8, 23)),)),
    ("P990046 P060025", (("ATS Medical", D(2010, 8, 12)),)),
    ("P020045", ((None, D(2008, 11, 11)),)),  # CryoCath; about
    ("P040001", ((None, D(2007, 1, 18)), ("Kyphon", D(2007, 11, 2)))),  # St. Francis Medical
    ("P000033 P030045 P060001 P110023", _EV3),
    # --- now Johnson & Johnson
    ("P810031 P960028 P980040 P990080 P080010 P110007 P880081", _AMO_JNJ),
    (
        "P990075 P030053 P060028 P850053",
        (("Mentor", D(2009, 1, 23)), ("Johnson & Johnson", FOR_GOOD)),
    ),
    ("P200039", (("Shockwave Medical", D(2024, 5, 31)),)),
    ("P140003 P170011", (("Abiomed", D(2022, 12, 22)),)),
    # Mynx: AccessClosure, bought by Cardinal, which bought Cordis a year later
    ("P040044", ((None, D(2014, 5, 9)), ("Cardinal Health", D(2021, 8, 2)))),
    # --- now Cooper
    ("P000032", (("American Medical Systems", D(2010, 2, 17)),)),  # Her Option
    ("P870024 P050031", ((None, D(2017, 12, 1)),)),  # Paragon Vision Sciences
    ("P160047", ((None, D(2021, 2, 1)),)),  # AEGEA; about
    # --- now Hologic
    ("P950039 P020002", _CYTYC),
    ("P010013", ((None, D(2004, 3, 24)), *_CYTYC)),  # Novacept
    ("P920048", (("Adeza Biomedical", D(2007, 4, 2)), *_CYTYC)),
    ("P970058 P030012", ((None, D(2006, 7, 13)),)),  # R2 Technology
    ("P010017", (("Fischer Imaging", D(2005, 9, 29)),)),
    ("P040052", ((None, D(2009, 1, 1)),)),  # MonoGen; about
    # --- now others
    ("P040034 P080013", _DURASEAL),  # Integra
    ("P170034", ((None, D(2022, 1, 7)),)),  # Ivantis, Alcon's
    ("P020050 P030008", ((None, D(2007, 11, 9)),)),  # WaveLight, Alcon's; about
    ("P950034", (("Genzyme", D(2011, 4, 8)), (None, D(2020, 2, 14)))),  # Seprafilm, Baxter's
    (
        "P100030",  # PreveLeak: Tenaxis, later Baxter's
        (
            (None, D(2014, 5, 1)),
            ("Medicines Company", D(2016, 2, 1)),
            ("Mallinckrodt", D(2018, 3, 16)),
        ),
    ),
    ("P050018", ((None, D(2014, 6, 30)), ("Spectranetics", D(2017, 8, 9)))),  # AngioScore
    ("P180034 P190027", ((None, D(2020, 9, 4)),)),  # Intact Vascular, Philips'
    ("P030002", ((None, D(2008, 2, 15)),)),  # Eyeonics, Bausch & Lomb's; about
    ("P050026", ((None, D(2012, 9, 24)),)),  # the lasers for Visudyne, QLT's
    ("P050044", (("Orthovita", D(2011, 6, 27)),)),  # Vitagel, Stryker's
    ("P960053", ((None, D(2014, 8, 1)),)),  # Small Bone Innovations, Stryker's
    ("P980052", ((None, D(2021, 8, 1)),)),  # TMJ Concepts, Stryker's; about, third quarter
    ("P130014", ((None, D(2018, 10, 1)),)),  # HyperBranch, Stryker's
    ("P800022 P990074 P900030 P020056", (("Inamed", D(2006, 3, 23)),)),  # Allergan's
    (
        "P000008",  # Lap-Band, now ReShape's
        (
            ("Inamed", D(2006, 3, 23)),
            ("Allergan", D(2013, 12, 2)),
            ("Apollo Endosurgery", D(2018, 12, 17)),
        ),
    ),
    ("P010033", ((None, D(2011, 8, 29)),)),  # Cellestis, Qiagen's
    ("P030044 P040011 P050045 P100024", ((None, D(2012, 6, 21)),)),  # Dako, Agilent's
    ("P970029", ((None, D(2011, 5, 17)),)),  # Cardiogenesis (over the counter), CryoLife's
    ("P110006", ((None, D(2012, 11, 8)),)),  # U-Systems, GE's
    ("N16837", ((None, D(2020, 6, 22)),)),  # Artegraft, LeMaitre's
    ("P020049", ((None, D(2016, 3, 18)),)),  # ProCol, Hancock Jaffe, LeMaitre's
    ("P200022", ((None, D(2021, 2, 24)), ("NuVasive", D(2023, 9, 1)))),  # Simplify, Globus'
    ("P120006", (("TriVascular", D(2016, 2, 3)),)),  # Ovation, Endologix'
    ("P210040", (("Agilent Technologies", D(2023, 9, 20)),)),  # Resolution Bioscience; about
    ("P010030", ((None, D(2006, 4, 10)),)),  # Lifecor, Zoll's
    (
        "P890057",  # the 3100B ventilator, Zoll's since the end of 2024
        (
            ("VIASYS Healthcare", D(2007, 6, 21)),
            ("Cardinal Health", D(2009, 9, 1)),
            ("CareFusion", D(2015, 3, 17)),
            ("Becton Dickinson", D(2016, 10, 3)),
            (None, D(2024, 12, 31)),
        ),
    ),
    ("P040025", ((None, D(2006, 10, 16)),)),  # Olympic Medical, Natus'
    ("P100025", ((None, D(2021, 7, 31)),)),  # BreathTek, Otsuka, Meridian's
]

# --- chains of the drug applications
_AGN_PLC: Chain = (("Actavis", D(2015, 3, 17)), ("Allergan", D(2020, 5, 8)))
_ALLERGAN: Chain = (("Allergan", D(2020, 5, 8)),)
_FOREST: Chain = (("Forest Laboratories", D(2014, 7, 1)), *_AGN_PLC)
_APTALIS: Chain = (("Axcan Pharma", D(2008, 2, 26)), (None, D(2014, 1, 31)), *_FOREST)
_WATSON: Chain = (("Watson Pharmaceuticals", D(2015, 3, 17)), ("Allergan", D(2020, 5, 8)))
_WARNER: Chain = (("Warner Chilcott", D(2013, 10, 1)), *_AGN_PLC)
_KOS: Chain = (("Kos Pharmaceuticals", D(2006, 12, 13)),)
_CELGENE: Chain = (("Celgene", D(2019, 11, 20)),)
_WYETH: Chain = (("Wyeth", D(2009, 10, 15)),)
_SCHERING: Chain = (("Schering-Plough", D(2009, 11, 4)),)
_MERCK: Chain = (("Merck Sharp & Dohme", D(2021, 6, 3)),)
_CUBIST = ("Cubist Pharmaceuticals", D(2015, 1, 21))
_BARR: Chain = (("Barr Laboratories", D(2008, 12, 23)),)
_IVAX: Chain = (("Ivax", D(2006, 1, 26)),)
_WATSON_TEVA: Chain = (("Watson Pharmaceuticals", D(2015, 3, 17)), ("Allergan", D(2016, 8, 2)))
_PFIZER: Chain = (("Pfizer", D(2020, 11, 16)),)
_SANTARUS: Chain = (("Santarus", D(2014, 1, 2)),)
_ISTA: Chain = (("ISTA Pharmaceuticals", D(2012, 6, 6)),)
_HYPERION: Chain = (("Hyperion Therapeutics", D(2015, 5, 7)),)
_MEDA: Chain = ((None, D(2016, 8, 5)),)
_BIONICHE: Chain = ((None, D(2010, 9, 7)),)
_ASTRAZENECA: Chain = (("AstraZeneca", D(2017, 12, 29)),)
_KING: Chain = (("King Pharmaceuticals", D(2011, 1, 31)),)

APPROVAL_OWNERS: list[tuple[str, Chain]] = [
    # --- now AbbVie: Allergan plc was Watson, then Actavis, with Forest and Warner Chilcott
    (  # Alphagan P, Lumigan, Restasis, Acular, FML, Pred, Combigan, Ozurdex, Latisse, ...
        "016851 017011 017100 019216 019700 021262 021275 021398 021528 021770 022134 022184 "
        "022315 022369 022427 022548 050790 074746 074747 021145",
        _ALLERGAN,
    ),
    (  # Celexa, Lexapro, Namenda (XR), Bystolic, Savella, Teflaro, Linzess, Fetzima, Thyrolar
        "020822 021323 021365 021487 021627 022525 021742 022256 200327 202811 204168 016807",
        _FOREST,
    ),
    ("022567", (("Clinical Data", D(2011, 4, 13)), *_FOREST)),  # Viibryd
    (  # Saphris
        "022117",
        (("Schering-Plough", D(2009, 11, 4)), ("Merck Sharp & Dohme", D(2014, 1, 10)), *_FOREST),
    ),
    ("008370 007409 018333 019183 020675 021252 021359", _APTALIS),  # Bentyl, Carafate, Canasa
    # Androderm, Alora, Gelnique, Rapaflo, INFeD, Fiorinal, Dilacor XR, Oxytrol
    ("020489 020655 022204 202513 022206 017441 017534 019429 020092 021351", _WATSON),
    ("020616", (("Alpharma", D(2008, 12, 29)), (None, D(2012, 10, 31)), *_WATSON)),  # Kadian
    ("020701", (("Columbia Laboratories", D(2010, 7, 2)), *_WATSON)),  # Crinone
    ("086069 204412", _WARNER),  # Estrace, Delzicol
    ("021513", ((None, D(2010, 10, 18)), *_WARNER)),  # Enablex, Novartis
    ("021830", (("Procter & Gamble", D(2009, 10, 30)), *_WARNER)),  # Asacol HD
    ("021595 022103", (("Indevus Pharmaceuticals", D(2007, 10, 16)), *_ALLERGAN)),  # Sanctura
    ("202211", (("Merck Sharp & Dohme", D(2014, 10, 1)), (None, D(2020, 5, 8)))),  # Oxytrol, women
    ("021883", (("Durata Therapeutics", D(2014, 11, 17)), *_AGN_PLC)),  # Dalvance
    ("206439 206494 204370 206302 206940 211765 211911", _AGN_PLC),
    ("206333", (("Kythera Biopharmaceuticals", D(2015, 10, 1)), *_ALLERGAN)),  # Kybella
    ("205552", (("Pharmacyclics", D(2015, 5, 26)),)),  # Imbruvica
    ("020381 018117 020738 021268", _KOS),  # Niaspan, Azmacort, Teveten
    ("020725", ((None, D(2010, 2, 15)),)),  # Creon, Solvay
    # --- now Bristol-Myers Squibb
    ("021880 020785 204026 209606 212327 206088 761136", _CELGENE),
    # Abraxane: American BioScience, Abraxis
    ("021660", ((None, D(2006, 4, 18)), ("Abraxis BioScience", D(2010, 10, 15)), *_CELGENE)),
    ("022393", ((None, D(2010, 1, 15)), *_CELGENE)),  # Istodax, Gloucester
    ("050794", (("Pharmion", D(2008, 3, 7)), *_CELGENE)),  # Vidaza
    ("216340", (("Mirati Therapeutics", D(2024, 1, 23)),)),  # Krazati
    # --- now Pfizer
    ("021083 021110 021821 021992 022088", _WYETH),  # Rapamune, Tygacil, Pristiq, Torisel
    ("020699", (("Wyeth", D(2009, 10, 15)), *_PFIZER)),  # Effexor XR, now Viatris'
    ("020859", (*_KING,)),  # Sonata
    ("050706", (("AstraZeneca", D(2016, 12, 23)),)),  # Merrem
    ("212728", (("Biohaven", D(2022, 10, 3)),)),  # Nurtec
    # --- now Merck & Co. or Organon. Organon's own came to Schering-Plough on 2007-11-19
    ("020010 014215 020903 021029 022277 021546", _SCHERING),
    ("020718", (("Millennium Pharmaceuticals", D(2005, 9, 1)), *_SCHERING)),  # Integrilin
    (  # Celestone, Diprolene, Lotrisone, Elocon, Nasonex, Asmanex, Clarinex
        "014602 018741 018827 019543 019555 019625 019716 019796 020762 021067 021165 021300 "
        "021312 021313 021605",
        (*_SCHERING, *_MERCK),
    ),
    (  # Sinemet, Zocor, Proscar, Cozaar, Hyzaar, Fosamax, Propecia, Singulair, Maxalt
        "017555 019766 019856 020180 020386 020387 020560 020788 020829 020830 020864 020865 "
        "021409 021762",
        _MERCK,
    ),
    # Zetia and Vytorin: the joint venture of Merck and Schering-Plough
    ("021445 021687", ((None, D(2009, 11, 4)), *_MERCK)),
    ("021572 205435 205436 206829", (_CUBIST,)),
    ("201699", (("Optimer Pharmaceuticals", D(2013, 10, 24)), _CUBIST)),  # Dificid
    ("021775", (("Adolor", D(2011, 12, 12)), _CUBIST)),  # Entereg
    ("215272", (("Roivant Sciences", D(2024, 10, 28)),)),  # Vtama, Dermavant
    ("215650", (("Dare Bioscience", D(2022, 6, 30)),)),  # Xaciato; about
    # --- now Amgen, Horizon's among them
    ("205437 210745", (("Celgene", D(2019, 11, 21)),)),  # Otezla
    ("202714", (("Onyx Pharmaceuticals", D(2013, 10, 1)),)),
    ("125293", (("Savient Pharmaceuticals", D(2014, 1, 10)), (None, D(2016, 1, 13)))),  # Krystexxa
    ("022511", (("AstraZeneca", D(2013, 11, 22)),)),  # Vimovo
    ("203389", (("Raptor Pharmaceutical", D(2016, 10, 25)),)),  # Procysbi
    ("204623", (("Mallinckrodt", D(2014, 10, 17)),)),  # Pennsaid 2%
    ("203284", _HYPERION),  # Ravicti
    (  # Buphenyl
        "020572 020573",
        (("Medicis", D(2012, 12, 11)), ("Valeant", D(2013, 5, 31)), *_HYPERION),
    ),
    ("103836", (("InterMune", D(2012, 6, 19)), (None, D(2014, 9, 19)))),  # Actimmune, Vidara
    # --- now Teva
    ("012945 019982 020186 021788 021840 022262", _BARR),
    ("011522", ((None, D(2006, 8, 14)), *_BARR)),  # Adderall, Shire
    ("016792", ((None, D(2006, 10, 24)), *_BARR)),  # Surmontil, Pliva
    ("021040", (("King Pharmaceuticals", D(2004, 11, 22)), *_BARR)),  # Prefest; about
    ("017453 020911 021457", _IVAX),  # Proglycem, Qvar, ProAir
    ("017060 019594 019795 020504 022573", _WATSON_TEVA),
    (  # Loestrin 24 Fe
        "021871",
        (
            ("Warner Chilcott", D(2013, 10, 1)),
            ("Actavis", D(2015, 3, 17)),
            ("Allergan", D(2016, 8, 2)),
        ),
    ),
    ("202278", (("NuPathe", D(2014, 2, 21)),)),  # Zecuity
    ("021777", ((None, D(2007, 8, 23)), ("Cephalon", D(2011, 10, 14)))),  # Amrix, ECR
    ("019941", (("AstraZeneca", D(2006, 6, 28)),)),  # Emla; whose it was later is not known
    (  # ParaGard, now Cooper's
        "018680",
        ((None, D(2005, 11, 10)), *_BARR, ("Teva", D(2017, 11, 1))),
    ),
    # --- now Bausch (Valeant)
    ("021640 021516 021664 022288", _ISTA),
    ("018086 019463 020330", (("Merck Sharp & Dohme", D(2007, 1, 1)),)),  # Timoptic; about
    (  # Macugen
        "021756",
        (
            ("Eyetech", D(2005, 11, 14)),
            ("OSI Pharmaceuticals", D(2008, 8, 1)),
            (None, D(2012, 2, 1)),
        ),
    ),
    ("021119", ((None, D(2012, 9, 24)),)),  # Visudyne, QLT
    ("020213", ((None, D(2010, 1, 1)),)),  # Miochol-E, Novartis; about
    ("208073", ((None, D(2023, 9, 29)),)),  # Xiidra, Shire, Novartis
    ("021022 020279 019568", ((None, D(2011, 12, 16)),)),  # Dermik
    ("019853", (("Merck Sharp & Dohme", D(2007, 1, 1)),)),  # Cuprimine; about
    ("021692", (("Biovail", D(2010, 9, 28)),)),  # Ultram ER
    ("020610 022205 021361 022554 022301 021881 021892", (("Salix", D(2015, 4, 1)),)),
    # --- now Salix, Santarus, Vivus
    ("021636 021849 203634", _SANTARUS),
    ("022118", ((None, D(2011, 12, 1)), *_SANTARUS)),  # Fenoglide; about
    ("011870 019527", (("Merck Sharp & Dohme", D(2007, 2, 22)),)),  # Diuril, Pepcid liquid
    ("021097", (("InKine Pharmaceutical", D(2005, 9, 30)),)),  # Visicol
    ("021964", (("Wyeth", D(2009, 10, 1)), ("Progenics", D(2011, 2, 3)))),  # Relistor
    ("021748", (("Depomed", D(2011, 8, 22)),)),  # Glumetza
    ("022523", (("Johnson & Johnson", D(2018, 6, 8)),)),  # Pancreaze
    # --- now Mylan (Viatris)
    (  # Zoloft, Neurontin, Viagra, Geodon, Cardura, Norvasc, Revatio, Nitrostat, Dilantin
        "019839 020990 020235 020882 021129 020895 020825 020919 019668 021269 019787 021845 "
        "022473 203109 021134 008762 084349",
        _PFIZER,
    ),
    ("019430", (*_KING, *_PFIZER)),  # EpiPen, Meridian
    ("022007", ((None, D(2007, 10, 2)), ("Mylan", D(2020, 11, 16)))),  # Perforomist, Dey
    ("019715 011792 019618 020189 202236 022203 017351 020700", _MEDA),
    ("017788 020615 020630 021624", _BIONICHE),
    ("020629", ((None, D(2016, 6, 15)),)),  # Denavir, Renaissance
    ("021026", (("Barrier Therapeutics", D(2008, 8, 6)), (None, D(2016, 6, 15)))),  # Vusion
    ("021345", ((None, D(2014, 9, 25)),)),  # Arixtra, GSK, Aspen
    # --- now Hospira, ICU Medical
    ("050679", ((None, D(2010, 9, 30)),)),  # Maxipime, Elan
    ("008809", ((None, D(2007, 2, 2)),)),  # M.V.I.-12, Mayne
    (  # Hospira's infusion business
        "017673 018876 019437 019916 019917",
        (("Hospira", D(2015, 9, 3)), ("Pfizer", D(2017, 2, 3))),
    ),
    # --- now ANI
    ("020498 020541 020838 021093", _ASTRAZENECA),  # Casodex, Arimidex, Atacand
    ("021438", ((None, D(2017, 2, 23)),)),  # InnoPran XL
    ("018553", ((None, D(2016, 4, 1)),)),  # Inderal LA; about
    ("020209 020453 021902", ((None, D(2021, 7, 16)),)),  # Oxistat, Pandel, Veregen, Sandoz
    # --- now others, by present holder
    ("021590", ((None, D(2012, 1, 18)),)),  # FazaClo, Azur, Jazz
    ("208944", (("Adamas Pharmaceuticals", D(2021, 11, 24)),)),  # Gocovri, Supernus
    (  # Osmolex ER
        "209410",
        (("Osmotica Pharmaceuticals", D(2021, 1, 4)), ("Adamas Pharmaceuticals", D(2021, 11, 24))),
    ),
    ("020800 017078 020666", ((None, D(2015, 3, 9)),)),  # Amedra, Impax
    ("020075", ((None, D(2022, 2, 9)),)),  # Lioresal, Saol, Amneal
    ("022327", ((None, D(2019, 10, 9)),)),  # Prevacid 24HR, GSK, Perrigo
    ("021259 021369", ((None, D(2015, 11, 25)),)),  # Kremers Urban, Lannett
    ("021260", (("Ligand Pharmaceuticals", D(2007, 2, 26)), *_KING)),  # Avinza
    ("009165", (("Indevus Pharmaceuticals", D(2009, 3, 23)),)),  # Delatestryl, Endo
    ("021066", ((None, D(2011, 4, 8)),)),  # Zaditor, Novartis
    ("210565 210933", (("Kala Pharmaceuticals", D(2022, 7, 8)),)),  # Alcon
    ("208254 208259", (("Aerie Pharmaceuticals", D(2022, 11, 22)),)),  # Alcon
    ("214755", (("Avadel Pharmaceuticals", D(2026, 2, 12)),)),  # Lumryz, Alkermes
    ("210134", (("Eli Lilly", D(2023, 6, 30)),)),  # Baqsimi, Amphastar
    ("021543", (("Columbia Laboratories", D(2011, 4, 26)), (None, D(2013, 4, 26)))),  # Striant
    ("207932", (("Endo", D(2017, 1, 6)),)),  # Belbuca, BDSI
    ("208854", ((None, D(2019, 4, 4)),)),  # Symproic, Shionogi, BDSI
    (  # Nucynta: Janssen, Depomed (Assertio), Collegium
        "022304 200533 203794",
        (("Johnson & Johnson", D(2015, 4, 2)), ("Depomed", D(2020, 2, 13))),
    ),
    (  # ChloraPrep: Medi-Flex, Cardinal, CareFusion, Becton Dickinson
        "020832 021555",
        (
            (None, D(2008, 5, 12)),
            ("Cardinal Health", D(2009, 9, 1)),
            ("CareFusion", D(2015, 3, 17)),
        ),
    ),
    ("202207", (("Navidea Biopharmaceuticals", D(2017, 3, 3)),)),  # Lymphoseek, Cardinal
    ("216718", (("Reata Pharmaceuticals", D(2023, 9, 26)),)),  # Skyclarys, Biogen
    ("202834 208277", ((None, D(2023, 1, 24)),)),  # Fycompa, Eisai, Catalyst
    ("204684", ((None, D(2024, 12, 1)),)),  # Impavido, Profounda, Eton; about
    ("020038", ((None, D(2009, 5, 29)),)),  # Fludara, Bayer, Genzyme
    ("103948", (("Ilex Oncology", D(2004, 12, 20)),)),  # Campath, Genzyme
    ("203324", (("Avedro", D(2019, 11, 21)),)),  # Photrexa, Glaukos
    ("022572", ((None, D(2022, 1, 1)),)),  # Mitosol, Mobius, Glaukos; about
    ("207988 209203", (("AstraZeneca", D(2016, 6, 2)),)),  # Zurampic, Ironwood
    ("203791", ((None, D(2023, 9, 27)),)),  # Sitavig, Ligand
    ("204677", ((None, D(2025, 7, 21)),)),  # Neuraceq, Life Molecular Imaging, Lantheus
    ("021338", (("Johnson & Johnson", D(2010, 6, 21)), (None, D(2013, 1, 4)))),  # Ionsys
    ("205750", (("Travere Therapeutics", D(2023, 8, 31)),)),  # Cholbam, Mirum
    ("208845", (("Flexion Therapeutics", D(2021, 11, 19)),)),  # Zilretta, Pacira
    ("209022", (("OptiNose", D(2025, 5, 21)),)),  # Xhance, Paratek
    ("202344", ((None, D(2022, 8, 15)),)),  # Binosto, Radius; about
    # Gavreto: Blueprint (to Genentech about the middle of 2021), Rigel
    ("213721", (("Blueprint Medicines", D(2021, 7, 1)), (None, D(2024, 2, 22)))),
    (  # Zevalin: Biogen Idec, Cell Therapeutics, Spectrum
        "125019",
        (("Biogen Idec", D(2007, 12, 21)), ("Cell Therapeutics", D(2008, 12, 15))),
    ),
    ("213498", (("Johnson & Johnson", D(2023, 12, 7)),)),  # Ponvory, Vanda
    ("022192", (("Vanda Pharmaceuticals", D(2009, 10, 12)), (None, D(2014, 12, 31)))),  # Fanapt
    ("021314", ((None, D(2020, 4, 30)),)),  # IDkit, Exalenz, Meridian
]


def _by_number(rows: list[tuple[str, Chain]]) -> dict[str, Chain]:
    out: dict[str, Chain] = {}
    for numbers, chain in rows:
        for n in numbers.split():
            if n in out:
                raise ValueError(f"{n} is listed twice")
            out[n] = chain
    return out


_PMA = _by_number(PMA_OWNERS)
_APPROVAL = _by_number(APPROVAL_OWNERS)


def holder_then(chain: Chain | None, present: str | None, day: date | None) -> str | None:
    """The holder's name on ``day``: the chain's first that had not yet passed it on, else the
    present one."""
    if chain and day is not None:
        for name, until in chain:
            if day < until:
                return name
    return present


def _then(df: pl.DataFrame, chains: dict[str, Chain], number: pl.Expr, name: str, day: str):
    out = [
        holder_then(chains.get(n), present, d)
        for n, present, d in df.select(number.alias("_n"), name, day).iter_rows()
    ]
    return df.with_columns(pl.Series("holder_then", out, dtype=pl.String))


def pma_then(df: pl.DataFrame) -> pl.DataFrame:
    """``df`` (``fda.parse_pma``) with ``holder_then``, null where it was none of ours."""
    return _then(df, _PMA, pl.col("pma_number"), "applicant", "decision_date")


def approvals_then(
    df: pl.DataFrame, name: str = "sponsor_name", day: str = "action_date"
) -> pl.DataFrame:
    """``df`` (``fda.parse_drugsfda``) with ``holder_then``, null where it was none of ours."""
    digits = pl.col("application_number").str.extract(r"(\d{6})$")
    return _then(df, _APPROVAL, digits, name, day)


def deal_days() -> list[date]:
    """The closing days in both lists (for a check against listings)."""
    return sorted({d for _, c in PMA_OWNERS + APPROVAL_OWNERS for _, d in c if d != FOR_GOOD})


def not_checked(df: pl.DataFrame, number: str, seen: pl.DataFrame) -> pl.DataFrame:
    """The mapped numbers of ``df`` that were not in ``seen`` (the table of the last check):
    look at these after a new download, and at new holders of old numbers."""
    key = [number, "security_id"]
    new = df.drop_nulls("security_id").select(key).unique()
    return new.join(seen.drop_nulls("security_id").select(key).unique(), on=key, how="anti")


def _digits_only() -> None:  # the numbers are typed by hand
    bad = [n for n in _APPROVAL if not re.fullmatch(r"\d{6}", n)]
    bad += [n for n in _PMA if not re.fullmatch(r"P\d{6}|N\d{5,6}", n)]
    if bad:
        raise ValueError(f"not application or PMA numbers: {bad}")


_digits_only()
