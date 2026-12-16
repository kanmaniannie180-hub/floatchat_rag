"""DRAFT relevance labels (stage 4). Status stays "draft" until the reviewer approves a batch.

Written by reading the corpus text. No retriever was run on any benchmark question.
Chunk IDs are written as prefixes `source:pNNN:sSECTION:II` and resolved against
data/text_corpus/manifest.json (the frozen corpus).

Roles:  "answers" = the chunk contains the answer (or a complete part of it);
        "part"    = the chunk carries a piece of the answer or necessary context.
Both count as relevant. Two-part questions have one entry per part.
"""
A, P = "answers", "part"

# question id -> list of (part label or None, [(chunk prefix, role, why), ...])
LABELS = {
    # ------------------------------------------------------------------ batch 1
    "c01": [(None, [
        ("qc:p108:s6.1:00", A, "Reference Table 2 lists flag '4' as 'Bad data'."),
        ("qc:p108:s6.1:01", A, "Real-time comment: flag 4 = bad data, not to be used; set when a relevant real-time test fails or the data are known not adjustable."),
        ("qc:p108:s6.1:02", P, "Delayed-mode comment: flag 4 = bad data, not adjustable, adjusted values replaced by FillValue."),
        ("um:p076:s3.2:02", A, "User's manual Reference Table 2, real-time comments: the meaning of bad data and when flag '4' is set."),
        ("um:p076:s3.2:01", P, "User's manual Reference Table 2: the flag rows, including '4 Bad data'."),
        ("um:p076:s3.2:03", P, "User's manual delayed-mode comments, including bad data, not adjustable."),
    ])],
    "c02": [(None, [
        ("qc:p108:s6.1:00", P, "The flag scale lists both '3' (probably bad, potentially adjustable) and '4' (bad data)."),
        ("qc:p108:s6.1:01", A, "Real-time meaning of 3 (not to be used without scientific adjustment) versus 4 (not to be used)."),
        ("qc:p108:s6.1:02", A, "Delayed-mode meaning: 3 may or may not have been adjusted, 4 is not adjustable and replaced by FillValue."),
        ("um:p076:s3.2:02", A, "User's manual real-time comments for probably bad (3) and bad (4) data."),
        ("um:p076:s3.2:01", P, "User's manual flag rows '3 Probably bad data that are potentially adjustable' and '4 Bad data'."),
        ("um:p076:s3.2:03", P, "User's manual delayed-mode comments for 3 and 4."),
    ])],
    "c03": [(None, [
        ("um:p016:s1.7:00", A, "Defines real-time (raw) data as DATA_MODE = 'R', issued within about 12 hours of surfacing."),
    ])],
    "c04": [
        ("D = delayed mode", [
            ("um:p016:s1.7:00", A, "Defines delayed-mode data as DATA_MODE = 'D' (additional checks and adjustments by the PIs)."),
        ]),
        ("availability, about 12 months", [
            ("um:p016:s1.7:00", A, "States the target: delayed-mode core CTD data available at the GDACs about 12 months after the raw data are transmitted."),
            ("um:p016:s1.7:01", P, "Explains why: CTD delayed-mode assessment needs a float record of about 12 months."),
            ("qc:p060:s3.5.8:00", P, "Salinity delayed-mode timeframe: default time series 12 months (6 before and 6 after a profile)."),
        ]),
    ],
    "c05": [
        ("what DATA_MODE = 'A' means", [
            ("um:p016:s1.7:02", A, "Real-time adjusted data are denoted DATA_MODE = 'A'; interim adjustments revised in delayed mode."),
            ("qc:p022:s2.2.3:00", A, "'A' means real-time adjustments are available for one or more parameters."),
        ]),
        ("which variables must be filled", [
            ("qc:p022:s2.2.3:00", A, "All PARAM_ADJUSTED variables (PRES, TEMP, PSAL) are filled; PARAM_ADJUSTED_QC = PARAM_QC; PARAM_ADJUSTED_ERROR = FillValue."),
            ("qc:p022:s2.2.3:01", P, "Notes the adjusted fields are automatic and not checked by delayed-mode operators."),
        ]),
    ],
    "c06": [
        ("JULD definition", [
            ("um:p021:s2.2.2:16", A, "JULD:units = 'days since 1950-01-01 00:00:00 UTC', relative Julian days with decimal part."),
            ("qc:p011:s2.1.2:00", A, "States 'JULD = number of days elapsed since 1st January 1950'."),
        ]),
        ("Impossible date test", [
            ("qc:p011:s2.1.2:00", A, "Test 2: JULD must be later than 1 January 1997 and earlier than the date of the check."),
            ("qc:p011:s2.1.2:01", A, "Gives the inequality 17167 <= JULD < UTC date of check and the action (flag 4, not put on the GTS)."),
        ]),
    ],
    "c07": [(None, [
        ("qc:p012:s2.1.2:04", A, "Test 5: drift speed should not exceed 3 m/s; above that, positions or times are bad."),
    ])],
    "c08": [(None, [
        ("qc:p012:s2.1.2:05", A, "Global range test: pressure in -5 to -2.4 dbar is 'probably bad'; below -5 dbar not allowed."),
        ("qc:p012:s2.1.2:06", P, "Action: -5 <= PRES <= -2.4 dbar gives QC flag 3."),
    ])],
    "c09": [(None, [
        ("qc:p015:s2.1.2:18", A, "Test 14: a threshold of 0.03 kg m-3 is allowed for small density inversions (top-to-bottom check)."),
        ("qc:p015:s2.1.2:19", P, "Bottom-to-top direction, same 0.03 kg m-3 threshold."),
    ])],
    "c10": [(None, [
        ("qc:p013:s2.1.2:09", A, "Test 8: defines the pressure-increasing check and when a measurement fails it (V1 >= min(Vpre) + PRES_reversal, and the shallow-to-deep version)."),
        ("qc:p013:s2.1.2:10", P, "PRES_reversal = 20 dbar, the flag (4) and in which direction the test is run."),
    ])],
    # ------------------------------------------------------------------ batch 2
    "c11": [(None, [
        ("qc:p013:s2.1.2:10", P, "Introduces Test 9, the Spike test (one measurement differing from adjacent ones in size and gradient)."),
        ("qc:p013:s2.1.2:11", A, "Gives the test value |V2 - (V3+V1)/2| - |(V3-V1)/2| and the temperature thresholds."),
        ("qc:p013:s2.1.2:12", P, "Salinity thresholds and the action (flag 4)."),
    ])],
    "c12": [(None, [
        ("qc:p052:s3.5.2:00", A, "Pointwise errors get PSAL_ADJUSTED_QC = '4'; whenever <PARAM>_ADJUSTED_QC = '4', the adjusted value and its error are FillValue."),
        ("qc:p108:s6.1:02", P, "Delayed-mode meaning of flag 4: not adjustable, adjusted data replaced by FillValue."),
        ("qc:p048:s3.3.2:11", P, "Repeats the rule that PARAM_ADJUSTED_QC = '4' means PARAM_ADJUSTED and PARAM_ADJUSTED_ERROR = FillValue."),
    ])],
    "c13": [(None, [
        ("qc:p020:s2.1.4:00", A, "Rule (b): because PSAL is computed from TEMP and CNDC, if temperature is flagged 4 (or 3), salinity is flagged 4 (or 3)."),
    ])],
    "c14": [(None, [
        ("qc:p111:s6.3:00", A, "Reference Table 11 pairs test numbers with binary IDs: test 19 has binary ID 524288."),
        ("um:p080:s3.11:00", P, "How HISTORY_QCTEST is computed from the binary IDs (added, then written in hexadecimal)."),
    ])],
    "c15": [(None, [
        ("qc:p110:s6.2:00", A, "Defines N (percentage of good levels) and starts the flag table (' ' and A)."),
        ("qc:p110:s6.2:01", A, "Completes the table: B 75-100%, C 50-75%, D 25-50%, E 0-25%, F no good levels."),
        ("um:p077:s3.2.2:00", A, "The User's manual's Reference Table 2a: definition of N and the first flags."),
        ("um:p077:s3.2.2:01", A, "Completes flags B to F and gives a worked example."),
    ])],
    "c16": [(None, [
        ("qc:p042:s3.2:00", A, "Estimated positions replacing erroneous or missing ones are marked POSITION_QC = '8' (and JULD_QC = '8' for dates)."),
        ("qc:p109:s6.1:04", P, "QC = '8' is used in POSITION_QC and JULD_QC to denote estimated locations and times."),
    ])],
    "c17": [(None, [
        ("qc:p045:s3.3.2:00", A, "APEX floats with Apf-5, -7, -8 controllers set negative surface pressure to zero (adding 5 dbar), losing the information needed to adjust pressure."),
        ("qc:p045:s3.3.2:01", P, "How TNPD is recognised: long periods of zero surface-pressure readings."),
        ("qc:p045:s3.3.2:02", P, "The continuous zero-reading period must span at least 6 months."),
        ("qc:p049:s3.3.2:13", P, "The standard label for such data: 'TNPD: APEX float that truncated negative pressure drift'."),
    ])],
    "c18": [(None, [
        ("qc:p114:s7:03", A, "Oil microleak past the seal causes volume loss, shown as an increasing negative offset at all pressures; early stages are still correctable."),
        ("qc:p045:s3.3.2:00", P, "Links the oil microleak defect to unknown negative pressure error in APEX floats."),
        ("qc:p047:s3.3.2:05", P, "How it shows up: positive salinity drift and other T/S anomalies."),
        ("qc:p047:s3.3.2:06", P, "Further signs: low dynamic height, shoaling isotherms, erratic telemetry."),
    ])],
    "c19": [(None, [
        ("qc:p113:s7:00", A, "About 4% of SBE41 CTDs made in late 2002 to 2003 had the Druck 'snowflakes' problem, caused by titanium oxide particles shorting the sensor."),
        ("qc:p113:s7:01", P, "Consequences: floats become surface drifters and sample at close-together levels."),
        ("qc:p113:s7:02", P, "Figure caption: sampling pressures become close together and erratic, measurements bad or missing."),
    ])],
    "c20": [(None, [
        ("um:p099:s7.6:00", A, "Defines the GDAC: it distributes the best copy of the data files, replacing a file when a higher quality one is available."),
    ])],
    # ------------------------------------------------------------------ batch 3
    "c21": [(None, [("um:p099:s7.7:00", A, "Defines the DAC: it assembles Argo files and delivers them to the two GDACs.")])],
    "c22": [(None, [("um:p099:s7.8:00", A, "Defines the GTS as WMO's communications and data management component.")])],
    "c23": [(None, [
        ("qc:p016:s2.1.2:25", A, "Frozen profile test: detects a float repeating the same profile; typical differences are about 0.001 psu and 0.01 degC."),
    ])],
    "c24": [(None, [
        ("qc:p014:s2.1.2:16", A, "Test 13: the Stuck value test looks for identical temperature or salinity measurements in a profile."),
        ("qc:p014:s2.1.2:17", A, "Action: all values of the affected parameter are flagged 4; if both are affected the whole profile is flagged 4."),
    ])],
    "c25": [(None, [
        ("qc:p017:s2.1.2:28", A, "PRESSURE_THRESHOLD = CONFIG_ProfilePressure_dbar + tolerance; tolerance falls from 150% at 10 dbar to 10% at 1000 dbar, 100 dbar above 1000."),
        ("qc:p017:s2.1.2:29", P, "Where the configuration value comes from and the action (flag 3); starts the threshold table."),
    ])],
    "c26": [(None, [
        ("qc:p061:s3.6.1:00", A, "Compare to reference data on deep isotherms and several water masses so natural variability is not mistaken for drift."),
        ("qc:p052:s3.5.3:01", P, "Drifts and offsets can be sensor-related or real ocean events; experts must distinguish them."),
        ("qc:p053:s3.5.3:05", A, "Inspect as long a float time series as possible and independent information so real ocean events are not confused with drift."),
        ("qc:p054:s3.5.3:06", P, "Diagnostic tools: trends that reverse or oscillate suggest ocean features, not sensor drift."),
    ])],
    "c27": [(None, [
        ("qc:p013:s2.1.2:10", P, "Introduces the Spike test: one measurement differing from its neighbours in size and gradient."),
        ("qc:p013:s2.1.2:11", A, "The test value and temperature thresholds by which a spike is decided."),
        ("qc:p013:s2.1.2:12", P, "Salinity thresholds and the action (flag 4)."),
    ])],
    "c28": [(None, [
        ("um:p016:s1.7:00", A, "Delayed-mode core CTD data are due about 12 months after the raw data are transmitted."),
        ("um:p016:s1.7:01", P, "Why it takes about 12 months for CTD data."),
        ("qc:p060:s3.5.8:00", A, "Delayed-mode salinity for a profile needs later profiles; default series of 12 months (6 before, 6 after)."),
    ])],
    "c29": [(None, [
        ("um:p015:s1.6:00", A, "Defines a cycle: descent, ascent (or both), optional drift, surface interval and transmission."),
        ("um:p015:s1.6:01", P, "Profile measurements are made during ascent, occasionally descent; parking measurements."),
    ])],
    "c30": [(None, [
        ("qc:p110:s6.2:00", A, "Flags 1, 2, 5, 8 are good data and 3, 4 bad when computing the overall profile flag."),
        ("um:p077:s3.2.2:00", A, "The User's manual states the same rule for the overall profile quality flag."),
    ])],
    # ------------------------------------------------------------------ batch 4
    "c31": [(None, [
        ("qc:p052:s3.5.1:00", A, "Thermal inertia of the conductivity cell gives salinity errors after crossing a strong temperature gradient (fresh spikes at the mixed-layer base)."),
        ("qc:p052:s3.5.1:01", P, "The correction needs the float ascent rate."),
    ])],
    "c32": [(None, [
        ("qc:p015:s2.1.2:18", A, "Density inversion test: lower density at greater pressure by more than 0.03 kg m-3 flags temperature and salinity 4."),
        ("qc:p015:s2.1.2:19", P, "Bottom-to-top direction of the same test."),
    ])],
    "c33": [(None, [
        ("qc:p020:s2.1.4:00", A, "Rule (a): the flag assigned by a test cannot override a higher value from a previous test (4 cannot become 3)."),
        ("qc:p109:s6.1:05", A, "Flag order '4' > '3' > '5' or '8' > '2' > '1'; a 4 cannot be decreased to a 3."),
    ])],
    "c34": [(None, [("qc:p012:s2.1.2:04", A, "Drift speed should not exceed 3 m/s.")])],
    "c35": [(None, [("qc:p016:s2.1.2:25", A, "Frozen profile test: catches a float that repeats the same profile.")])],
    "c36": [(None, [
        ("qc:p012:s2.1.2:05", A, "Global range test: pressure cannot be less than -5 dbar; -5 to -2.4 dbar is probably bad."),
        ("qc:p012:s2.1.2:06", P, "Action: PRES < -5 dbar gives flag 4; -5 to -2.4 dbar gives flag 3."),
    ])],
    "c37": [(None, [("um:p099:s7.5:00", A, "The PI maintains the platform and sensors and provides data and auxiliary information to a DAC.")])],
    "c38": [(None, [
        ("um:p097:s6.1:00", A, "Each DAC submits its new files to both the USGODAE and Coriolis GDACs."),
        ("um:p099:s7.7:00", P, "A DAC assembles Argo files and delivers them to the two GDACs."),
    ])],
    "c39": [(None, [
        ("um:p090:s4.1:01", A, "Profile files are named <R/D><FloatWmoID>_<XXX><D>.nc, with R or D for the data mode and XXX the cycle number."),
        ("um:p090:s4.1:02", P, "Cycle numbers above 999 use four digits."),
        ("um:p090:s4.1:03", P, "The R/D prefix follows DATA_MODE of the primary profile."),
    ])],
    "c40": [(None, [
        ("qc:p112:s6.4:00", A, "TBTO leakage onto conductivity cells gives fresh salinity offsets that return to normal after the first few profiles."),
        ("qc:p112:s6.4:01", P, "When the pollution washes off, the drift trend can reverse."),
    ])],
    # ------------------------------------------------------------------ batch 5
    "c41": [(None, [
        ("qc:p118:s6.8:00", A, "Ascent rate or elapsed time must be estimated when no timing information exists; methods per float type."),
        ("qc:p118:s6.8:01", P, "Estimating elapsed time from the CTD sampling frequency and sample counts."),
    ])],
    "c42": [(None, [
        ("qc:p028:s2.5:03", A, "Test 21: unpumped salinity from the primary CTD is flagged probably bad (flow rate is wrong with the pump off)."),
        ("qc:p027:s2.5:00", P, "The pump is normally switched off at about 5 dbar, so near-surface data are specialised."),
        ("qc:p029:s2.5:07", P, "Test 22: shallowest near-surface data may be mixed air and water and are flagged probably bad."),
    ])],
    "c43": [(None, [
        ("qc:p054:s3.5.4:00", A, "If the drift does not exceed the 0.01 uncertainty throughout the float's life, it is recommended not to adjust."),
        ("qc:p054:s3.5.4:01", P, "Special cases with reduced uncertainty where adjusting smaller drifts may be considered."),
    ])],
    "c44": [(None, [
        ("qc:p115:s6.5:00", A, "Criteria for CTD profiles kept in the CTD_for_DMQC reference database."),
        ("qc:p115:s6.5:01", P, "Further CTD criteria (value ranges, duplicates, residual analysis)."),
        ("qc:p116:s6.6:00", A, "Criteria for Argo profiles kept in the Argo_for_DMQC database (D-files only, no descent profiles...)."),
        ("qc:p116:s6.6:01", P, "Remaining Argo criteria (90% good salinity, no profiles near deployment or drift onset)."),
    ])],
    "c45": [(None, [
        ("qc:p052:s3.5.2:00", A, "Inspect profiles visually for spikes; flag them PSAL_QC and PSAL_ADJUSTED_QC = '4'."),
        ("qc:p042:s3.1:00", A, "Delayed-mode operators examine profiles for pointwise errors and set PARAM_QC and PARAM_ADJUSTED_QC to '4'."),
    ])],
    "c46": [(None, [
        ("um:p093:s5.1:00", A, "HISTORY_SOFTWARE, HISTORY_SOFTWARE_RELEASE and HISTORY_REFERENCE record the software, its version and the reference database."),
    ])],
    "c47": [(None, [
        ("um:p099:s7.4:00", A, "Calibration: verification of an operational measurement against independent measurements to derive a corrected value."),
        ("um:p025:s2.2.6:00", P, "Calibrations are applied to parameters to create adjusted parameters."),
    ])],
    "c48": [(None, [("um:p015:s1.6:00", A, "A typical Argo float drifts for four years or more in the ocean.")])],
    "c49": [(None, [
        ("um:p095:s5.4:00", A, "When values change (for example a recomputed position) the change is recorded in the history section."),
        ("um:p096:s5.4:03", P, "Notes: set POSITION_QC to 5 and record the previous value in the history entries."),
    ])],
    "c50": [(None, [
        ("qc:p120:s6.10:00", A, "Lists publicly available Argo QC software on Github (for example matlab_MEDD)."),
        ("qc:p120:s6.10:01", P, "More repositories (OWC output GUI, celltm) with contacts."),
    ])],
    # ------------------------------------------------------------------ mixed: concept parts
    "m01": [(None, [("um:p016:s1.7:00", A, "DATA_MODE = 'D' denotes delayed-mode data checked and adjusted by the PIs.")])],
    "m02": [(None, [("um:p016:s1.7:00", A, "Expert-reviewed and corrected data are the delayed-mode data, DATA_MODE = 'D'.")])],
    "m03": [(None, [("um:p016:s1.7:00", A, "DATA_MODE = 'R' denotes real-time (raw) data.")])],
    "m04": [(None, [("um:p016:s1.7:00", A, "Raw data are to reach the GTS and GDACs within 12 hours of surfacing.")])],
    "m05": [(None, [
        ("um:p016:s1.7:02", A, "DATA_MODE = 'A': real-time adjusted data, interim adjustments."),
        ("qc:p022:s2.2.3:00", A, "'A' means real-time adjustments are available for one or more parameters."),
    ])],
    "m06": [(None, [
        ("um:p016:s1.7:02", A, "DATA_MODE = 'A': real-time adjusted data."),
        ("qc:p022:s2.2.3:00", A, "'A' means real-time adjustments are available."),
    ])],
    "m07": [(None, [
        ("qc:p108:s6.1:00", A, "Reference Table 2 lists flag '2' as 'Probably good data'."),
        ("qc:p108:s6.1:01", A, "Real-time comment: probably good data are to be used with caution."),
        ("um:p076:s3.2:01", A, "User's manual Reference Table 2: '2 Probably good data ... to be used with caution'."),
        ("um:p076:s3.2:02", P, "Begins with the same 'probably good data, use with caution' comment."),
    ])],
    "m08": [(None, [
        ("qc:p108:s6.1:01", A, "Flag 1 good data (passed all real-time tests); flag 2 probably good, to be used with caution."),
        ("qc:p110:s6.2:00", A, "Flags 1, 2, 5 and 8 count as good data; 3 and 4 as bad."),
        ("um:p077:s3.2.2:00", A, "The User's manual states the same good and bad flag groups."),
        ("um:p076:s3.2:01", A, "User's manual Reference Table 2: flag 1 good data, flag 2 probably good, use with caution."),
    ])],
    "m09": [(None, [
        ("um:p021:s2.2.2:16", A, "JULD:units = 'days since 1950-01-01 00:00:00 UTC'."),
        ("qc:p011:s2.1.2:00", A, "States JULD = number of days elapsed since 1 January 1950."),
    ])],
    "m10": [(None, [
        ("um:p021:s2.2.2:16", A, "Dates are stored as JULD, days since 1950-01-01 UTC."),
        ("qc:p011:s2.1.2:00", A, "States JULD = number of days elapsed since 1 January 1950."),
    ])],
    "m11": [(None, [
        ("qc:p011:s2.1.2:00", A, "Impossible date test: JULD must be later than 1 January 1997 and earlier than the date of the check."),
        ("qc:p011:s2.1.2:01", A, "The inequality 17167 <= JULD < UTC date of check."),
    ])],
    "m12": [(None, [
        ("qc:p012:s2.1.2:05", A, "Global range test: temperature should be in -2.5 to 40.0 degC."),
        ("qc:p012:s2.1.2:06", P, "Action: TEMP outside -2.5 to 40.0 degC gets flag 4."),
    ])],
    "m13": [(None, [
        ("qc:p012:s2.1.2:05", A, "Global range test: salinity should be in 2 to 41.0 psu."),
        ("qc:p012:s2.1.2:06", P, "Action: PSAL outside 2 to 41.0 psu gets flag 4."),
    ])],
    "m14": [(None, [
        ("qc:p012:s2.1.2:05", A, "Global range test: temperature should be in -2.5 to 40.0 degC (coldest accepted -2.5)."),
        ("qc:p012:s2.1.2:06", P, "Action: values outside the range are flagged 4."),
    ])],
    "m15": [(None, [("qc:p031:s2.6:00", A, "The Deep-Argo program aims to sample temperature and salinity to 6000 dbar.")])],
    "m16": [(None, [("qc:p011:s2.1.2:01", A, "Impossible location test: latitude in -90 to 90 and longitude in -180 to 180 degrees.")])],
    "m17": [(None, [("qc:p011:s2.1.2:01", A, "A sensible position means latitude -90 to 90 and longitude -180 to 180 degrees; otherwise flag 4.")])],
    "m18": [(None, [
        ("um:p015:s1.6:00", A, "Defines a float cycle and says each cycle has a unique number."),
        ("um:p016:s1.6:02", P, "Cycle numbering convention: usually starts at 1; cycle 0 holds the first surface drift."),
    ])],
    "m19": [(None, [
        ("um:p015:s1.6:00", A, "A cycle comprises descent, ascent, optional drift and surface interval."),
        ("um:p015:s1.6:01", P, "Profile measurements are made during ascent, occasionally descent."),
    ])],
    "m20": [(None, [
        ("um:p060:s2.4.5:37", A, "'PSAL : practical salinity in psu' (with TEMP in Celsius and CNDC in mhos/m)."),
        ("um:p031:s2.3.2:12", P, "Parameter codes: 'PSAL': practical salinity."),
        ("um:p020:s2.2.2:13", P, "Core parameter list including practical salinity."),
    ])],
    "m21": [(None, [
        ("um:p090:s4.1:01", A, "Core-Argo profile files contain pressure, temperature, salinity, conductivity (PRES, TEMP, PSAL, CNDC)."),
        ("um:p067:s2.6:00", P, "Names temperature, salinity and conductivity as the core-Argo parameters (does not list pressure there)."),
    ])],
    "m22": [(None, [
        ("qc:p052:s3.5.3:01", A, "If dS = a + bt then a is the offset and b the drift rate; they can be sensor-related or real ocean events."),
        ("qc:p052:s3.5.3:00", P, "Salinity sensor drift and offset are checked against reference datasets by regression."),
        ("qc:p061:s3.6.1:00", P, "Sensor drift is diagnosed by comparing float time series with nearby reference data."),
    ])],
    "m23": [(None, [
        ("qc:p054:s3.5.4:00", A, "Adjust salinity when drift or offset has occurred; do not adjust if drift never exceeds the 0.01 uncertainty."),
        ("qc:p054:s3.5.4:01", P, "Special cases with reduced uncertainty where smaller drifts may be adjusted."),
        ("qc:p059:sfig59:01", P, "Flowchart: adjust when drift is significant (greater than the larger of 2 x uncertainty and instrument accuracy)."),
    ])],
    "m24": [(None, [("um:p081:s3.13:00", A, "Ocean codes: Atlantic/Indian boundary 20 E; Pacific/Indian boundary 145 E.")])],
    "m25": [(None, [("um:p099:s7.5:00", A, "The PI is responsible for providing the data and auxiliary information to a DAC.")])],
}

# (question id, chunk prefix, why it is NOT relevant)
NEAR_MISSES = {
    1: [("c01", "qc:p109:s6.1:03", "Notes on QC flags (character storage, 9 versus blank): about the flag scale but does not say what flag 4 means."),
        ("c10", "qc:p013:s2.1.2:11", "The neighbouring Spike test formula: another test, not the Pressure increasing test.")],
    2: [("c11", "qc:p014:s2.1.2:14", "The obsolete Gradient test uses |V2 - (V3+V1)/2| without the second term and different thresholds: not the Spike test."),
        ("c17", "qc:p043:s3.3.1:00", "Surface-pressure adjustment for APEX and NAVIS floats: same float family, but not TNPD.")],
    3: [("c23", "qc:p016:s2.1.2:24", "Gross sensor drift test compares the deepest 100 dbar of consecutive profiles: similar idea, but not the Frozen profile test."),
        ("c28", "qc:p060:s3.5.8:01", "Revisions of delayed-mode files and the DATE_UPDATE index: about updates, not about how long the wait is.")],
    4: [("c36", "qc:p013:s2.1.2:10", "PRES_reversal of 20 dbar in the Pressure increasing test: a pressure check, but not the lower pressure limit."),
        ("c40", "qc:p112:s6.4:02", "Salinity jumps from electrical malfunction: same section as TBTO leakage, different failure mode.")],
    5: [("c42", "qc:p028:s2.5:06", "States that Test 21 does not apply to APEX floats: mentions the unpumped test but says nothing about how data are checked."),
        ("c43", "qc:p053:s3.5.3:04", "Methods need an adequate reference database: about evaluating drift, not about when drift is too small.")],
    6: [("m04", "um:p016:s1.7:01", "Delayed-mode timing for BGC data (5 to 6 cycles): about timing, but not the release time of raw data."),
        ("m07", "um:p077:s3.2:04", "Footnote on empty space in netCDF files: near the flag table, but not the meaning of flag 2.")],
    7: [("m12", "qc:p012:s2.1.2:07", "Regional range test (Red Sea and Mediterranean limits): ranges, but not the Global range test."),
        ("m16", "qc:p011:s2.1.2:02", "Position on land test: a position check, but not the Impossible location ranges.")],
    8: [("m23", "qc:p052:s3.5.2:00", "Despiking: pointwise errors are not adjustable, but this is not about drift adjustment decisions."),
        ("m24", "um:p079:s3.5:00", "Location classes: a position-related table, not the ocean code boundaries.")],
}

# Questions with no supporting chunk, or only a weak one. None after corpus revision 2:
# c14 became answerable and m21's concept part was reworded (development question).
UNSUPPORTED = {}

# --- Reconciliation with the blind cross-check (eval/crosscheck_report.md) ---
# LABELS above is the first draft. The block below is applied to it, so that after
# import LABELS is the final set and DRAFT_LABELS is the first draft.
STATUS = "ai_checked"    # not approved: no person has accepted these labels
HUMAN_REVIEWED = False

# qid -> [(part index, chunk prefix, role, why)]
CROSSCHECK_ADD = {
    'c03': [
        (0, 'qc:p009:s1:01', 'answers', "States that DATA_MODE = 'R' means no evaluated or adjusted value is available."),
        (0, 'um:p020:s2.2.2:14', 'answers', 'Field definition: R means real time data.'),
        (0, 'um:p023:s2.2.2:30', 'answers', "With DATA_MODE = 'R' there is no adjusted data and the adjusted section is FillValue."),
    ],
    'c04': [
        (0, 'qc:p009:s1:01', 'answers', "Defines 'D' as evaluated or adjusted in delayed mode."),
        (0, 'um:p020:s2.2.2:14', 'answers', 'Field definition: D means delayed mode data.'),
    ],
    'c05': [
        (0, 'qc:p009:s1:01', 'answers', "Defines 'A' as evaluated or adjusted in real time."),
        (0, 'um:p020:s2.2.2:14', 'answers', 'Field definition: A means real time data with adjusted values.'),
        (1, 'qc:p023:s2.3:03', 'part', "In 'A' mode all _ADJUSTED_ variables of the core parameters are filled."),
    ],
    'c06': [
        (0, 'um:p019:s2.2.2:06', 'part', 'Gives the Julian day reference date, 1 January 1950.'),
        (0, 'um:p021:s2.2.2:15', 'answers', 'Declares JULD: Julian day (UTC) relative to REFERENCE_DATE_TIME.'),
        (0, 'um:p021:s2.2.2:19', 'answers', 'Explains JULD: integer part is the day, decimal part the time.'),
        (1, 'qc:p092:s4:00', 'answers', 'Trajectory form of the Impossible date test: after 1 January 1997 and before the current date.'),
        (1, 'qc:p092:s4:01', 'answers', 'Trajectory form of the test with the JULD limits.'),
    ],
    'c07': [
        (0, 'qc:p092:s4:02', 'answers', 'Trajectory Impossible speed test: drift speed should not exceed 3 m/s.'),
    ],
    'c08': [
        (0, 'qc:p093:s4:04', 'answers', 'Trajectory Global range test limits for pressure, temperature and salinity.'),
        (0, 'qc:p093:s4:05', 'answers', 'Flags applied for the trajectory Global range test limits.'),
    ],
    'c12': [
        (0, 'qc:p042:s3.3:01', 'answers', 'Rule: with adjusted QC 4, the adjusted value and its error are FillValue.'),
        (0, 'qc:p051:s3.4:00', 'answers', 'States the same FillValue rule for any parameter.'),
        (0, 'qc:p057:s3.5.6:02', 'answers', 'Unadjustable salinity: PSAL_ADJUSTED and error are FillValue, QC 4.'),
        (0, 'qc:p058:s3.5.6:06', 'answers', 'Large drift treated as unadjustable: the same FillValue settings.'),
        (0, 'qc:p059:sfig59:00', 'answers', 'Flowchart: anomalous data get FillValue for value and error, QC 4.'),
        (0, 'qc:p059:sfig59:02', 'answers', 'Flowchart: unadjustable data get FillValue for value and error, QC 4.'),
        (0, 'um:p076:s3.2:03', 'part', 'Bad data: adjusted data are replaced by FillValue.'),
    ],
    'c16': [
        (0, 'qc:p101:s5.3:01', 'answers', "Estimated positions are recorded with POSITION_QC = '8'."),
        (0, 'qc:p101:s5.3:02', 'answers', "Profile files with estimated positions use POSITION_QC = '8'."),
        (0, 'um:p022:s2.2.2:27', 'part', 'Gives POSITION_QC 8 as the estimated value, with examples.'),
    ],
    'c20': [
        (0, 'um:p090:s4:00', 'answers', 'The whole data set is available from the global data centres (GDACs).'),
    ],
    'c21': [
        (0, 'um:p097:s6.1:00', 'part', 'Each DAC regularly submits its new files to both GDACs.'),
    ],
    'c22': [
        (0, 'um:p092:s4.2:00', 'answers', 'GTS is a network operated by the WMO that also carries Argo data.'),
    ],
    'c23': [
        (0, 'qc:p017:s2.1.2:26', 'part', 'How the differences between successive profiles are computed.'),
        (0, 'qc:p017:s2.1.2:27', 'answers', 'Thresholds below which a profile counts as frozen, and the flag given.'),
    ],
    'c26': [
        (0, 'qc:p052:s3.5.3:00', 'answers', 'Drift and offset show up in the trend of the salinity difference over time.'),
    ],
    'c33': [
        (0, 'qc:p042:s3.1:00', 'answers', "Delayed-mode flags replace real-time ones; wrongly flagged good data are set back to '1'."),
    ],
    'c34': [
        (0, 'qc:p092:s4:02', 'answers', 'Trajectory Impossible speed test: drift speed should not exceed 3 m/s.'),
    ],
    'c35': [
        (0, 'qc:p017:s2.1.2:26', 'part', 'How the differences between successive profiles are computed.'),
        (0, 'qc:p017:s2.1.2:27', 'answers', 'Thresholds below which a profile counts as frozen, and the flag given.'),
    ],
    'c36': [
        (0, 'qc:p093:s4:04', 'answers', 'Trajectory Global range test limits for pressure, temperature and salinity.'),
        (0, 'qc:p093:s4:05', 'answers', 'Flags applied for the trajectory Global range test limits.'),
    ],
    'c38': [
        (0, 'um:p098:s6.3:00', 'part', 'A DAC can push a compressed batch of files to a GDAC.'),
    ],
    'c39': [
        (0, 'um:p091:s4.1.2:00', 'answers', 'B-Argo file naming pattern.'),
        (0, 'um:p091:s4.1.2:01', 'answers', 'B-Argo file name examples and the synthetic files.'),
        (0, 'um:p091:s4.1.2:02', 'answers', 'Synthetic profile file naming pattern.'),
        (0, 'um:p091:s4.1.2:03', 'answers', 'Trajectory file naming pattern.'),
    ],
    'c41': [
        (0, 'qc:p118:s6.8:02', 'part', 'Ascent rate and timing for SOLO floats.'),
        (0, 'qc:p118:s6.8:03', 'part', 'Timing from pressure-time pairs for Iridium SOLO floats.'),
        (0, 'qc:p118:s6.8:04', 'part', 'Where PROVOR floats store the timing used for ascent rates.'),
    ],
    'c42': [
        (0, 'qc:p028:s2.5:04', 'part', 'How unpumped data are identified in bin-averaged PROVOR/ARVOR floats.'),
        (0, 'qc:p028:s2.5:05', 'part', 'How unpumped data are identified in spot-sampled PROVOR/ARVOR and NOVA floats.'),
    ],
    'c43': [
        (0, 'qc:p059:sfig59:01', 'answers', 'Drift below the uncertainty: no adjustment, with the error and flags to record.'),
    ],
    'c44': [
        (0, 'qc:p056:s3.5.6:01', 'part', 'Which salinity data go into the Argo reference database.'),
    ],
    'c45': [
        (0, 'qc:p042:s3.3:00', 'answers', "Bad points found by eye are flagged '4'."),
        (0, 'qc:p042:s3.3:01', 'part', 'Adjusted value and error are then FillValue.'),
        (0, 'qc:p051:s3.4:00', 'answers', "Temperature points found by eye are flagged '4'."),
        (0, 'qc:p059:sfig59:00', 'part', 'Salinity flowchart: manually found anomalies are removed and flagged 4.'),
    ],
    'c46': [
        (0, 'qc:p072:s3.7.4:00', 'answers', 'HISTORY example recording the delayed-mode software.'),
        (0, 'qc:p072:s3.7.4:01', 'answers', 'HISTORY example recording the software release and reference database.'),
        (0, 'um:p027:s2.2.6:13', 'answers', 'Field definitions for software release and reference database.'),
        (0, 'um:p093:s5.1:01', 'part', 'Example row of delayed-mode history values.'),
        (0, 'um:p093:s5.1:02', 'answers', 'Explains the software, version and reference database entries.'),
    ],
    'c48': [
        (0, 'um:p016:s1.6:02', 'answers', 'A typical float cycles for 3 years or more.'),
    ],
    'c49': [
        (0, 'um:p027:s2.2.6:14', 'answers', 'Defines the previous-value and QC test history fields.'),
        (0, 'um:p095:s5.4:01', 'answers', 'Example of recording a changed latitude.'),
        (0, 'um:p095:s5.4:02', 'part', 'Explains the entries of the changed-latitude example.'),
        (0, 'um:p096:s5.4:04', 'answers', 'Example of recording changed flags.'),
        (0, 'um:p096:s5.4:05', 'part', 'Explains the entries of the changed-flags example.'),
    ],
    'c50': [
        (0, 'qc:p120:s6.10:02', 'answers', 'Lists further community QC tools on GitHub.'),
    ],
    'm01': [
        (0, 'qc:p009:s1:00', 'part', 'Delayed mode is evaluation and adjustment of the data by experts.'),
        (0, 'qc:p009:s1:01', 'answers', "Defines 'D' as evaluated or adjusted in delayed mode."),
        (0, 'um:p020:s2.2.2:14', 'answers', 'Field definition: D means delayed mode data.'),
    ],
    'm02': [
        (0, 'qc:p009:s1:00', 'part', 'Delayed mode is evaluation and adjustment of the data by experts.'),
        (0, 'qc:p009:s1:01', 'answers', "Defines 'D' as evaluated or adjusted in delayed mode."),
        (0, 'um:p020:s2.2.2:14', 'answers', 'Field definition: D means delayed mode data.'),
    ],
    'm03': [
        (0, 'qc:p009:s1:01', 'answers', "States that DATA_MODE = 'R' means no evaluated or adjusted value is available."),
        (0, 'um:p020:s2.2.2:14', 'answers', 'Field definition: R means real time data.'),
    ],
    'm04': [
        (0, 'qc:p009:s1:01', 'answers', "States that DATA_MODE = 'R' means no evaluated or adjusted value is available."),
        (0, 'um:p020:s2.2.2:14', 'answers', 'Field definition: R means real time data.'),
    ],
    'm05': [
        (0, 'qc:p009:s1:01', 'answers', "Defines 'A' as evaluated or adjusted in real time."),
        (0, 'um:p020:s2.2.2:14', 'answers', 'Field definition: A means real time data with adjusted values.'),
        (0, 'qc:p022:s2.2.3:01', 'part', "'A' mode adjustments are automatic and not checked by operators."),
    ],
    'm06': [
        (0, 'qc:p009:s1:01', 'answers', "Defines 'A' as evaluated or adjusted in real time."),
        (0, 'um:p020:s2.2.2:14', 'answers', 'Field definition: A means real time data with adjusted values.'),
        (0, 'qc:p022:s2.2.3:01', 'part', "'A' mode adjustments are automatic and not checked by operators."),
    ],
    'm07': [
        (0, 'qc:p108:s6.1:02', 'answers', "Delayed-mode comments, including 'probably good data'."),
        (0, 'um:p076:s3.2:03', 'answers', "User's manual delayed-mode comments, including 'probably good data'."),
    ],
    'm08': [
        (0, 'qc:p108:s6.1:00', 'answers', 'QC flag scale listing good and probably good data.'),
        (0, 'qc:p108:s6.1:02', 'answers', 'Delayed-mode meaning of the good flags.'),
        (0, 'um:p076:s3.2:02', 'answers', 'Real-time comments for probably good and the other flags.'),
        (0, 'um:p076:s3.2:03', 'answers', 'Delayed-mode meaning of the good flags.'),
    ],
    'm09': [
        (0, 'um:p019:s2.2.2:06', 'part', 'Gives the Julian day reference date, 1 January 1950.'),
        (0, 'um:p021:s2.2.2:15', 'answers', 'Declares JULD, the Julian day of the station.'),
        (0, 'um:p021:s2.2.2:19', 'answers', 'Explains how JULD counts days and time.'),
    ],
    'm10': [
        (0, 'um:p019:s2.2.2:06', 'part', 'Gives the Julian day reference date, 1 January 1950.'),
        (0, 'um:p021:s2.2.2:15', 'answers', 'Declares JULD, the Julian day of the station.'),
        (0, 'um:p021:s2.2.2:19', 'answers', 'Explains how JULD counts days and time.'),
    ],
    'm11': [
        (0, 'qc:p092:s4:00', 'answers', 'Trajectory form of the Impossible date test and its date range.'),
        (0, 'qc:p092:s4:01', 'answers', 'Trajectory form of the test with the JULD limits.'),
    ],
    'm12': [
        (0, 'qc:p093:s4:04', 'answers', 'Trajectory Global range test limits for pressure, temperature and salinity.'),
        (0, 'qc:p093:s4:05', 'answers', 'Flags applied for the trajectory Global range test limits.'),
    ],
    'm13': [
        (0, 'qc:p093:s4:04', 'answers', 'Trajectory Global range test limits for pressure, temperature and salinity.'),
        (0, 'qc:p093:s4:05', 'answers', 'Flags applied for the trajectory Global range test limits.'),
    ],
    'm14': [
        (0, 'qc:p093:s4:04', 'answers', 'Trajectory Global range test limits for pressure, temperature and salinity.'),
        (0, 'qc:p093:s4:05', 'answers', 'Flags applied for the trajectory Global range test limits.'),
    ],
    'm15': [
        (0, 'qc:p075:s3.10:00', 'answers', 'Deep-Argo aims to sample to 6000 dbar.'),
    ],
    'm16': [
        (0, 'qc:p092:s4:01', 'answers', 'Latitude and longitude ranges of the Impossible location test.'),
    ],
    'm17': [
        (0, 'qc:p092:s4:01', 'answers', 'Impossible location test: sensible latitude and longitude ranges.'),
        (0, 'qc:p011:s2.1.2:02', 'part', 'Position on land test: the position must be in an ocean.'),
    ],
    'm21': [
        (0, 'um:p017:s2.2:00', 'answers', 'Core-Argo profiles contain pressure, temperature, salinity and conductivity.'),
    ],
    'm22': [
        (0, 'qc:p061:s3.6:00', 'answers', 'Defines sensor drift.'),
    ],
    'm23': [
        (0, 'qc:p057:s3.5.6:02', 'answers', 'Which salinity errors are adjustable or not.'),
        (0, 'qc:p057:s3.5.6:03', 'answers', 'Cases that are adjusted and what is recorded.'),
        (0, 'qc:p070:sfig70:00', 'answers', 'Decision tree for when to adjust salinity.'),
    ],
}

CROSSCHECK_DROP = {
    'c14': ['um:p080:s3.11:00'],
    'c17': ['qc:p049:s3.3.2:13'],
    'c31': ['qc:p052:s3.5.1:01'],
    'c38': ['um:p099:s7.7:00'],
    'c40': ['qc:p112:s6.4:01'],
    'c42': ['qc:p029:s2.5:07'],
    'm18': ['um:p016:s1.6:02'],
    'm21': ['um:p067:s2.6:00'],
    'm22': ['qc:p061:s3.6.1:00'],
}

DRAFT_LABELS = LABELS


def _reconcile():
    out = {}
    for qid, parts in DRAFT_LABELS.items():
        drop = set(CROSSCHECK_DROP.get(qid, []))
        merged = [(name, [x for x in labels if x[0] not in drop]) for name, labels in parts]
        for index, prefix, role, why in CROSSCHECK_ADD.get(qid, []):
            merged[index][1].append((prefix, role, why))
        out[qid] = merged
    return out


LABELS = _reconcile()


def added_by_crosscheck(qid, prefix):
    return any(e[1] == prefix for e in CROSSCHECK_ADD.get(qid, []))


def records():
    """One record per question, with the review status fields."""
    for qid, parts in LABELS.items():
        yield {"id": qid,
               "parts": [{"part": name, "relevant": [x[0] for x in labels]} for name, labels in parts],
               "status": STATUS, "human_reviewed": HUMAN_REVIEWED}
