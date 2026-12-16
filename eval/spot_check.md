# Spot check: 10 questions

Status of every label: `ai_checked`, human_reviewed: false. About 10 minutes.

Each chunk shows only its opening two lines (line breaks collapsed). The full text is in `labels_review.md`. **[cross-check]** marks a chunk added by the cross-check. For mixed (m) questions, only the concept part is labelled.

## c01: What does QC flag 4 mean in Argo data?

- `qc:p108:s6.1:00` (QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale”)
  Why: Reference Table 2 lists flag '4' as 'Bad data'.
  > This table describes the Argo QC flag scale. Please note that this table is used for all measured  
  > parameters. This table is Reference Table 2 in the Argo User’s Manual. Flag Meaning '0' No QC is  
- `qc:p108:s6.1:01` (QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale”)
  Why: Real-time comment: flag 4 = bad data, not to be used; set when a relevant real-time test fails or the data are known not adjustable.
  > Good data. All Argo real-time QC tests passed. These measurements are good within the limits of the  
  > Argo real-time QC tests. Probably good data. These measurements are to be used with caution.  
- `qc:p108:s6.1:02` (QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale”)
  Why: Delayed-mode comment: flag 4 = bad data, not adjustable, adjusted values replaced by FillValue.
  > Good data. No adjustment is needed, or the adjusted value is statistically consistent with good  
  > quality reference data. An error estimate is supplied. Probably good data. Delayedmode evaluation is  
- `um:p076:s3.2:02` (User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale”)
  Why: User's manual Reference Table 2, real-time comments: the meaning of bad data and when flag '4' is set.
  > Probably good data. These measurements are to be used with caution. 3 Probably bad data that are  
  > potentially adjustable 4 Bad data 5 Value changed Probably bad data. These measurements are not to  
- `um:p076:s3.2:01` (User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale”)
  Why: User's manual Reference Table 2: the flag rows, including '4 Bad data'.
  > n Meaning 0 No QC is performed 1 Good data Real-time comment (applicable to <PARAM>_QC in 'R' mode  
  > and <PARAM>_ADJUSTED_QC in 'A' mode) No QC is performed. Good data. All Argo real-time QC tests  
- `um:p076:s3.2:03` (User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale”)
  Why: User's manual delayed-mode comments, including bad data, not adjustable.
  > Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed. Good data.  
  > No adjustment is needed, or the adjusted value is statistically consistent with good quality  

- [ ] labels look right   - [ ] problem: ______

## c04: What does DATA_MODE = 'D' mean, and how long after transmission is delayed-mode data meant to be available?

**Part: D = delayed mode**

- `um:p016:s1.7:00` (User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data”)
  Why: Defines delayed-mode data as DATA_MODE = 'D' (additional checks and adjustments by the PIs).
  > Data from Argo floats are transmitted from the float, passed through processing and automatic  
  > quality control procedures as quickly as possible after the float begins reporting at the surface.  
- `qc:p009:s1:01` (QC manual, p.9, section “1 Introduction”) **[cross-check]**
  Why: Defines 'D' as evaluated or adjusted in delayed mode.
  > In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED.  
  > The variable <PARAM> stores the raw data telemetered directly from the float, without any post-  
- `um:p020:s2.2.2:14` (User's manual, p.20, section “2.2.2 Dimensions”) **[cross-check]**
  Why: Field definition: D means delayed mode data.
  > Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D :  
  > delayed mode data A : real time data with adjusted values Type of float listed in reference table 23  
**Part: availability, about 12 months**

- `um:p016:s1.7:00` (User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data”)
  Why: States the target: delayed-mode core CTD data available at the GDACs about 12 months after the raw data are transmitted.
  > Data from Argo floats are transmitted from the float, passed through processing and automatic  
  > quality control procedures as quickly as possible after the float begins reporting at the surface.  
- `um:p016:s1.7:01` (User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data”)
  Why: Explains why: CTD delayed-mode assessment needs a float record of about 12 months.
  > For biogeochemical (BGC) data, their delayed-mode data can be available as early as 5 to 6 cycles  
  > after data transmission. The difference in timing of availability between delayed-mode CTD and BGC  
- `qc:p060:s3.5.8:00` (QC manual, p.60, section “3.5.8 Timeframe of availability for delayed-mode salinity data”)
  Why: Salinity delayed-mode timeframe: default time series 12 months (6 before and 6 after a profile).
  > The methods used in the Argo delayed-mode process for checking sensor drift and offset in salinity  
  > require the accumulation of a time series for reliable evaluation of the sensor trend. Timeframe for  

- [ ] labels look right   - [ ] problem: ______

## c11: How is the test value of the Spike test computed for temperature and salinity?

- `qc:p013:s2.1.2:10` (QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles”)
  Why: Introduces Test 9, the Spike test (one measurement differing from adjacent ones in size and gradient).
  > If a pressure value fails this test with PRES_reversal = 20 dbar, that pressure value should be  
  > flagged as bad with PRES_QC = ‘4’. For near-surface profiles, this test should be run from the  
- `qc:p013:s2.1.2:11` (QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles”)
  Why: Gives the test value |V2 - (V3+V1)/2| - |(V3-V1)/2| and the temperature thresholds.
  > This test does not consider differences in pressure, but assumes a sampling that adequately  
  > reproduces changes in temperature and salinity with pressure. The algorithm is used on vertical  
- `qc:p013:s2.1.2:12` (QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles”)
  Why: Salinity thresholds and the action (flag 4).
  > The V2 value is flagged when • the test value exceeds 0.9 psu for pressures less than 500 dbar, or •  
  > the test value exceeds 0.3 psu for pressures greater than or equal to 500 dbar. Action: If the value  

- [ ] labels look right   - [ ] problem: ______

## c25: How is PRESSURE_THRESHOLD defined in the Deepest pressure test?

- `qc:p017:s2.1.2:28` (QC manual, p.17, section “2.1.2 Quality control tests on vertical profiles”)
  Why: PRESSURE_THRESHOLD = CONFIG_ProfilePressure_dbar + tolerance; tolerance falls from 150% at 10 dbar to 10% at 1000 dbar, 100 dbar above 1000.
  > Test 19. Deepest pressure test This test requires that a profile has pressures that are not greater  
  > than a pressure threshold, where PRESSURE_THRESHOLD = CONFIG_ProfilePressure_dbar + tolerance. The  
- `qc:p017:s2.1.2:29` (QC manual, p.17, section “2.1.2 Quality control tests on vertical profiles”)
  Why: Where the configuration value comes from and the action (flag 3); starts the threshold table.
  > The value of CONFIG_ProfilePressure_dbar comes from the meta.nc file of the float. DACs are reminded  
  > to check that these records are correct; otherwise, profiles will fail or pass this test  

- [ ] labels look right   - [ ] problem: ______

## c27: Why would a float report one reading that jumps far out of line with the readings just above and below it, and how do the checks decide it is wrong?

- `qc:p013:s2.1.2:10` (QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles”)
  Why: Introduces the Spike test: one measurement differing from its neighbours in size and gradient.
  > If a pressure value fails this test with PRES_reversal = 20 dbar, that pressure value should be  
  > flagged as bad with PRES_QC = ‘4’. For near-surface profiles, this test should be run from the  
- `qc:p013:s2.1.2:11` (QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles”)
  Why: The test value and temperature thresholds by which a spike is decided.
  > This test does not consider differences in pressure, but assumes a sampling that adequately  
  > reproduces changes in temperature and salinity with pressure. The algorithm is used on vertical  
- `qc:p013:s2.1.2:12` (QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles”)
  Why: Salinity thresholds and the action (flag 4).
  > The V2 value is flagged when • the test value exceeds 0.9 psu for pressures less than 500 dbar, or •  
  > the test value exceeds 0.3 psu for pressures greater than or equal to 500 dbar. Action: If the value  

- [ ] labels look right   - [ ] problem: ______

## c42: How are readings taken close to the surface checked differently because the pump is off there?

- `qc:p028:s2.5:03` (QC manual, p.28, section “2.5 Real-time quality control tests on near-surface data”)
  Why: Test 21: unpumped salinity from the primary CTD is flagged probably bad (flow rate is wrong with the pump off).
  > Test 21. Near-surface unpumped data test While unpumped temperature data from the primary CTD are of  
  > good quality, unpumped salinity data from the primary CTD are of dubious quality because the flow  
- `qc:p027:s2.5:00` (QC manual, p.27, section “2.5 Real-time quality control tests on near-surface data”)
  Why: The pump is normally switched off at about 5 dbar, so near-surface data are specialised.
  > The near-surface data described in this section are specialised data that are collected with  
  > vertical sampling methods that are different from the primary CTD profiles. For most profiling  
- `qc:p028:s2.5:04` (QC manual, p.28, section “2.5 Real-time quality control tests on near-surface data”) **[cross-check]**
  Why: How unpumped data are identified in bin-averaged PROVOR/ARVOR floats.
  > PROVOR/ARVOR (bin-averaged data) Data returned by some PROVOR/ARVOR floats are bin-averaged and are  
  > not separated into pumped and unpumped types. This separation is done during data processing at the  
- `qc:p028:s2.5:05` (QC manual, p.28, section “2.5 Real-time quality control tests on near-surface data”) **[cross-check]**
  Why: How unpumped data are identified in spot-sampled PROVOR/ARVOR and NOVA floats.
  > PROVOR/ARVOR (spot-sampled data) Some PROVOR/ARVOR floats use the primary CTD to measure spot-  
  > sampled near-surface data in the umpumped mode. Spot-sampled near-surface data are identified as  

- [ ] labels look right   - [ ] problem: ______

## m03: What does DATA_MODE = 'R' denote, and how many profiles are in real-time mode?

- `um:p016:s1.7:00` (User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data”)
  Why: DATA_MODE = 'R' denotes real-time (raw) data.
  > Data from Argo floats are transmitted from the float, passed through processing and automatic  
  > quality control procedures as quickly as possible after the float begins reporting at the surface.  
- `qc:p009:s1:01` (QC manual, p.9, section “1 Introduction”) **[cross-check]**
  Why: States that DATA_MODE = 'R' means no evaluated or adjusted value is available.
  > In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED.  
  > The variable <PARAM> stores the raw data telemetered directly from the float, without any post-  
- `um:p020:s2.2.2:14` (User's manual, p.20, section “2.2.2 Dimensions”) **[cross-check]**
  Why: Field definition: R means real time data.
  > Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D :  
  > delayed mode data A : real time data with adjusted values Type of float listed in reference table 23  

- [ ] labels look right   - [ ] problem: ______

## m04: How soon after a float surfaces are its raw readings meant to be released, and how many profiles in this dataset are still in that raw state?

- `um:p016:s1.7:00` (User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data”)
  Why: Raw data are to reach the GTS and GDACs within 12 hours of surfacing.
  > Data from Argo floats are transmitted from the float, passed through processing and automatic  
  > quality control procedures as quickly as possible after the float begins reporting at the surface.  
- `qc:p009:s1:01` (QC manual, p.9, section “1 Introduction”) **[cross-check]**
  Why: States that DATA_MODE = 'R' means no evaluated or adjusted value is available.
  > In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED.  
  > The variable <PARAM> stores the raw data telemetered directly from the float, without any post-  
- `um:p020:s2.2.2:14` (User's manual, p.20, section “2.2.2 Dimensions”) **[cross-check]**
  Why: Field definition: R means real time data.
  > Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D :  
  > delayed mode data A : real time data with adjusted values Type of float listed in reference table 23  

- [ ] labels look right   - [ ] problem: ______

## m20: What is PSAL, and what is the average salinity between 200 and 1000 dbar for float 2900226, cycle 1?

- `um:p060:s2.4.5:37` (User's manual, p.60, section “2.4.5 Float deployment and mission information”)
  Why: 'PSAL : practical salinity in psu' (with TEMP in Celsius and CNDC in mhos/m).
  > Comment Names of the parameters measured by float sensors or derived from float measurements. The  
  > parameter names are listed in reference table 3 (https://vocab.nerc.ac.uk/collection/R03/). Examples  
- `um:p031:s2.3.2:12` (User's manual, p.31, section “2.3.2 Dimensions and definitions”)
  Why: Parameter codes: 'PSAL': practical salinity.
  > "PRES"," TEMP", "PSAL", "CNDC", "DOXY", etc "PRES": pressure "TEMP" : temperature "PSAL" : practical  
  > salinity "CNDC" :electrical conductivity "DOXY" : dissolved oxygen Code for the data centre in  
- `um:p020:s2.2.2:13` (User's manual, p.20, section “2.2.2 Dimensions”)
  Why: Core parameter list including practical salinity.
  > practical salinity CNDC : conductivity Float cycle number. See §1.6: float cycle definition. Type of  
  > profile on which measurement occurs. A : ascending profile D : descending profile Code for the data  

- [ ] labels look right   - [ ] problem: ______

## m21: Which parameters does a core Argo profile file contain, and how deep did float 1902673 go on cycle 15?

- `um:p090:s4.1:01` (User's manual, p.90, section “4.1 File naming convention on GDACs”)
  Why: Core-Argo profile files contain pressure, temperature, salinity, conductivity (PRES, TEMP, PSAL, CNDC).
  > 4.1.1 Core-Argo individual profile files The individual profile files are provided by the DACs (Data  
  > Assembly Centres). The core-Argo profile files contain the core parameters provided by a float:  
- `um:p017:s2.2:00` (User's manual, p.17, section “2.2 Core-Argo profile format version 3.1”) **[cross-check]**
  Why: Core-Argo profiles contain pressure, temperature, salinity and conductivity.
  > An Argo single-cycle profile file contains a set of profiles from a single cycle. The minimum number  
  > is one profile per cycle. There is no defined maximum number of profiles per cycle. Core-Argo  

- [ ] labels look right   - [ ] problem: ______

