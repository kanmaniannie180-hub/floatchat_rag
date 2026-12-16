# Relevance labels (stage 4)

**Status: `ai_checked`, human_reviewed: false. Nothing here is approved.** Drafted by Claude, re-derived blind by a Claude subagent and reconciled (see `eval/crosscheck_report.md`).
Labels were written by reading the corpus text. No retriever was run to make them (for c01 and c04, see `eval/README.md`).
Nothing is written to `eval/labels.jsonl` until you approve a batch.

75 questions are labelled, with 266 labels, in 8 batches of 10 (concept questions first, then the concept part of the mixed questions). 0 questions are unsupported or weak. Each batch has 2 deliberate near-miss chunks marked **NEAR-MISS**: they look relevant but are not. If you think a near-miss is relevant, or a label is too generous, say so.

**Roles.** `answers`: the chunk contains the answer, or a complete part of it. `part`: it carries a piece of the answer or necessary context. Both count as relevant. Two-part questions have a section per part.

**How to review.** Tick each label you accept, strike or comment on any you reject, and add chunk IDs I missed. Then tell me which batches are approved (with corrections). Approved batches are written to `eval/labels.jsonl` as:

```json
{"id": "c01", "parts": [{"part": null, "relevant": ["qc:p108:s6.1:00:2c6881cb", "..."]}], "status": "approved", "human_reviewed": true, "batch": 1}
```

**Corpus revision 2** (labels below refer to it): page numbers are dropped only when they are the first line of a page, so table cells are kept (this recovers the RTQC test-number table, see c14), and rows of the QC flag table are no longer read as section headings (see c01, c02, m07).

**Still imperfect, not changed:** a few numbered list items are read as headings (QC manual “2. Other ways to identify bad cycle numbers”, “3. Some examples”, “7. Druck pressure sensor snowflakes problem”), so c18 and c19 show that last section name; and on a few landscape pages the page number is not the first line and stays in the text.


---

## Batch 1: c01 to c10 (concept questions)

### c01 — concept · exact · held-out

**Question:** What does QC flag 4 mean in Argo data?

*Written from:* QC 6.1; UM 3.2

- [ ] `qc:p108:s6.1:00:2c6881cb` · **answers** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: Reference Table 2 lists flag '4' as 'Bad data'.
  > This table describes the Argo QC flag scale. Please note that this table is used for all measured parameters. This table is Reference Table 2 in the Argo User’s Manual.
  > Flag Meaning '0' No QC is performed '1' Good data '2' Probably good data '3' Probably bad data that are potentially adjustable '4' Bad data '5' Value changed '6' Not used '7' Not used '8' Estimated value '9' Missing value ' ' FillValue
  > Real-time comment (applicable to <PARAM>_QC in 'R' mode and <PARAM>_ADJUSTED_QC in 'A' mode) No QC is performed.
  > Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed.
- [ ] `qc:p108:s6.1:01:6f5245ef` · **answers** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: Real-time comment: flag 4 = bad data, not to be used; set when a relevant real-time test fails or the data are known not adjustable.
  > Good data. All Argo real-time QC tests passed. These measurements are good within the limits of the Argo real-time QC tests. Probably good data. These measurements are to be used with caution. Probably bad data. These measurements are not to be used without scientific adjustment, e.g. data affected by sensor drift but may be adjusted in delayed-mode. Bad data. These measurements are not to be used. A flag '4' indicates that a relevant realtime qc test has failed. A flag '4' may also be assigned for bad measurements that are known to be not adjustable, e.g. due to sensor failure. Value changed Not used Not used Estimated value (interpolated, extrapolated, or other estimation) Missing value. Data parameter will record FillValue. Empty space in netcdf file.
- [ ] `qc:p108:s6.1:02:93c273b6` · **part** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: Delayed-mode comment: flag 4 = bad data, not adjustable, adjusted values replaced by FillValue.
  > Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayedmode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated, or other estimation) Missing value. Data parameter will record FillValue. Empty space in netcdf file.
- [ ] `um:p076:s3.2:02:c5feb31f` · **answers** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: User's manual Reference Table 2, real-time comments: the meaning of bad data and when flag '4' is set.
  > Probably good data. These measurements are to be used with caution.
  > 3 Probably bad data that are potentially adjustable 4 Bad data 5 Value changed
  > Probably bad data. These measurements are not to be used without scientific adjustment, e.g. data affected by sensor drift but may be adjusted in delayed-mode. Bad data. These measurements are not to be used. A flag '4' indicates that a relevant real-time qc test has failed. A flag '4' may also be assigned for bad measurements that are known to be not adjustable, e.g. due to sensor failure. Value changed
  > 6 Not used
  > Not used
  > 7 Not used
  > Not used
  > 8 Estimated value Estimated value (interpolated, extrapolated or other
  > estimation).
  > 9 Missing value
  > Missing value. Data parameter will record FillValue.
  > ‘ ‘ FillValue
  > Empty space in NetCDF file.
- [ ] `um:p076:s3.2:01:b5a1ad9a` · **part** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: User's manual Reference Table 2: the flag rows, including '4 Bad data'.
  > n Meaning 0 No QC is performed 1 Good data
  > Real-time comment (applicable to <PARAM>_QC in 'R' mode and <PARAM>_ADJUSTED_QC in 'A' mode) No QC is performed. Good data. All Argo real-time QC tests passed. These measurements are good within the limits of the Argo real-time QC tests.
  > 2 Probably good data
  > Probably good data. These measurements are to be used with caution.
  > 3 Probably bad data that are potentially adjustable 4 Bad data 5 Value changed
- [ ] `um:p076:s3.2:03:fe892876` · **part** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: User's manual delayed-mode comments, including bad data, not adjustable.
  > Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed. Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayed-mode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated or other estimation). Missing value. Data parameter will record FillValue. Empty space in NetCDF file*.

Status: ai_checked · human_reviewed: false

### c02 — concept · exact · held-out

**Question:** What is the difference between QC flag 3 and QC flag 4?

*Written from:* QC 6.1; UM 3.2

- [ ] `qc:p108:s6.1:00:2c6881cb` · **part** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: The flag scale lists both '3' (probably bad, potentially adjustable) and '4' (bad data).
  (chunk text shown above, under c01)
- [ ] `qc:p108:s6.1:01:6f5245ef` · **answers** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: Real-time meaning of 3 (not to be used without scientific adjustment) versus 4 (not to be used).
  (chunk text shown above, under c01)
- [ ] `qc:p108:s6.1:02:93c273b6` · **answers** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: Delayed-mode meaning: 3 may or may not have been adjusted, 4 is not adjustable and replaced by FillValue.
  (chunk text shown above, under c01)
- [ ] `um:p076:s3.2:02:c5feb31f` · **answers** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: User's manual real-time comments for probably bad (3) and bad (4) data.
  (chunk text shown above, under c01)
- [ ] `um:p076:s3.2:01:b5a1ad9a` · **part** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: User's manual flag rows '3 Probably bad data that are potentially adjustable' and '4 Bad data'.
  (chunk text shown above, under c01)
- [ ] `um:p076:s3.2:03:fe892876` · **part** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: User's manual delayed-mode comments for 3 and 4.
  (chunk text shown above, under c01)

Status: ai_checked · human_reviewed: false

### c03 — concept · exact · development

**Question:** What does DATA_MODE = 'R' denote?

*Written from:* UM 1.7

- [ ] `um:p016:s1.7:00:50f3f840` · **answers** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: Defines real-time (raw) data as DATA_MODE = 'R', issued within about 12 hours of surfacing.
  > Data from Argo floats are transmitted from the float, passed through processing and automatic quality control procedures as quickly as possible after the float begins reporting at the surface. The target is to issue the data to the GTS and Global Data Assembly Centres (GDACs) within 12 hours of surfacing, or as quickly thereafter as possible. These are called real-time data or raw data. They are denoted by DATA_MODE = 'R'. The data are also sent to the Principal Investigators, the scientists who apply additional procedures to check data quality and apply adjustments where necessary. These constitute delayed-mode data and are denoted by DATA_MODE = 'D'. For the core CTD data, the target is for the delayed-mode data to be available at the GDACs about 12 months after the raw data are transmitted.
- [ ] `qc:p009:s1:01:18d2ace9` · **answers** · QC manual, p.9, section “1 Introduction” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: States that DATA_MODE = 'R' means no evaluated or adjusted value is available.
  > In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED. The variable <PARAM> stores the raw data telemetered directly from the float, without any post-deployment adjustment. The variable <PARAM>_ADJUSTED stores the data that have been evaluated/adjusted, either in real-time (DATA_MODE = 'A') or in delayed-mode (DATA_MODE = 'D'). When DATA_MODE = 'R', it means no evaluated/adjusted value is available. Each of these variables has an associated quality control flag, _QC. In addition, when available, <PARAM>_ADJUSTED_ERROR provides the uncertainty of the evaluated/adjusted values. Users are advised that the raw data can contain instrument errors.
- [ ] `um:p020:s2.2.2:14:900cbd05` · **answers** · User's manual, p.20, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Field definition: R means real time data.
  > Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D : delayed mode data A : real time data with adjusted values Type of float listed in reference table 23 (https://vocab.nerc.ac.uk/collection/R23/). Example: SOLO, APEX, PROVOR, ARVOR, NINJA Serial number of the float. Example 1679
  > FIRMWARE_VERSION WMO_INST_TYPE JULD JULD_QC JULD_LOCATION LATITUDE LONGITUDE POSITION_QC POSITIONING_SYSTEM
- [ ] `um:p023:s2.2.2:30:0bdbfeb1` · **answers** · User's manual, p.23, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: With DATA_MODE = 'R' there is no adjusted data and the adjusted section is FillValue.
  > Each parameter can be adjusted (in delayed-mode, but also in real-time if appropriate). In that case, <PARAM>_ADJUSTED contains the adjusted values, <PARAM>_ADJUSTED_QC contains the QC flags set by the adjustment process, and <PARAM>_ADJUSTED_ERROR contains the adjustment uncertainties. When a profile has DATA_MODE = ’R’, no adjusted data are available. Hence the adjusted section (<PARAM>_ADJUSTED, <PARAM>_ADJUSTED_QC and <PARAM>_ADJUSTED_ERROR) should be filled with FillValue. When N_PROF > 1, DATA_MODE for each profile can be assigned differently. This is because when there are multiple profiles, delayed-mode or near real-time adjustments can become available at different times.

Status: ai_checked · human_reviewed: false

### c04 — concept · exact · held-out

**Question:** What does DATA_MODE = 'D' mean, and how long after transmission is delayed-mode data meant to be available?

*Written from:* UM 1.7

**Part: D = delayed mode**

- [ ] `um:p016:s1.7:00:50f3f840` · **answers** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: Defines delayed-mode data as DATA_MODE = 'D' (additional checks and adjustments by the PIs).
  (chunk text shown above, under c03)
- [ ] `qc:p009:s1:01:18d2ace9` · **answers** · QC manual, p.9, section “1 Introduction” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Defines 'D' as evaluated or adjusted in delayed mode.
  (chunk text shown above, under c03)
- [ ] `um:p020:s2.2.2:14:900cbd05` · **answers** · User's manual, p.20, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Field definition: D means delayed mode data.
  (chunk text shown above, under c03)

**Part: availability, about 12 months**

- [ ] `um:p016:s1.7:00:50f3f840` · **answers** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: States the target: delayed-mode core CTD data available at the GDACs about 12 months after the raw data are transmitted.
  (chunk text shown above, under c03)
- [ ] `um:p016:s1.7:01:d14bfe82` · **part** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: Explains why: CTD delayed-mode assessment needs a float record of about 12 months.
  > For biogeochemical (BGC) data, their delayed-mode data can be available as early as 5 to 6 cycles after data transmission. The difference in timing of availability between delayed-mode CTD and BGC data are due to the difference in maturity of the sensors. CTD sensors are relatively mature sensors and their raw data are usually of good quality. Their delayed-mode assessment involves evaluation of the long-term sensor stability, which typically requires a float data record of about 12 months. On the other hand, BGC sensors are relatively new and their raw data are typically unfit for scientific usage. Therefore early adjustments (after the first 5 to 6 cycles) can increase the accuracy of the raw BGC data significantly. Re-assessment of delayed-mode BGC data is carried out when longer float data records become available.
- [ ] `qc:p060:s3.5.8:00:60e34f00` · **part** · QC manual, p.60, section “3.5.8 Timeframe of availability for delayed-mode salinity data” · `ai_checked` · human_reviewed: false
  Why relevant: Salinity delayed-mode timeframe: default time series 12 months (6 before and 6 after a profile).
  > The methods used in the Argo delayed-mode process for checking sensor drift and offset in salinity require the accumulation of a time series for reliable evaluation of the sensor trend. Timeframe for availability of delayed-mode salinity data is therefore dependent on the sensor trend. Some floats need a longer time series than others for stable calibration and evaluation. Thus delayed-mode salinity data for the most recent profile may not be available until sufficient subsequent profiles have been accumulated. The default length of time series for evaluating sensor drift is 12 months (6 months before and 6 months after the profile). This means that, in general, the timeframe of availability of drift-adjusted delayed-mode salinity data is 6+ months after a profile is sampled.

Status: ai_checked · human_reviewed: false

### c05 — concept · exact · development

**Question:** What does DATA_MODE = 'A' mean for a real-time file, and which variables must be filled?

*Written from:* QC 2.2.3

**Part: what DATA_MODE = 'A' means**

- [ ] `um:p016:s1.7:02:a925d599` · **answers** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: Real-time adjusted data are denoted DATA_MODE = 'A'; interim adjustments revised in delayed mode.
  > Some adjustments can be applied to the raw data automatically in real-time (such as adjustments based on previous delayed-mode corrections). These real-time adjusted data are denoted by DATA_MODE = 'A'. The real-time adjustment can improve the data quality for users who need to access data in real-time, but they are only an interim adjustment and are revised in delayed-mode.
- [ ] `qc:p022:s2.2.3:00:7205df69` · **answers** · QC manual, p.22, section “2.2.3 Real-time files with DATA_MODE = ‘A’” · `ai_checked` · human_reviewed: false
  Why relevant: 'A' means real-time adjustments are available for one or more parameters.
  > When real-time R-files have DATA_MODE = ‘A’, it means real-time adjustments are available for one or more parameters. Unfortunately, since there is not a separate variable to indicate which parameter has real-time adjustment, all PARAM_ADJUSTED variables should therefore be filled, where PARAM = PRES, TEMP, PSAL. (Note: in the B-files, a separate variable PARAMETER_DATE_MODE is available to indicate the data mode of each parameter.) PARAM_ADJUSTED = real-time adjusted values, or PARAM if no real-time adjustment is available. PARAM_ADJUSTED_QC = PARAM_QC. PARAM_ADJUSTED_ERROR = FillValue.
- [ ] `qc:p009:s1:01:18d2ace9` · **answers** · QC manual, p.9, section “1 Introduction” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Defines 'A' as evaluated or adjusted in real time.
  (chunk text shown above, under c03)
- [ ] `um:p020:s2.2.2:14:900cbd05` · **answers** · User's manual, p.20, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Field definition: A means real time data with adjusted values.
  (chunk text shown above, under c03)

**Part: which variables must be filled**

- [ ] `qc:p022:s2.2.3:00:7205df69` · **answers** · QC manual, p.22, section “2.2.3 Real-time files with DATA_MODE = ‘A’” · `ai_checked` · human_reviewed: false
  Why relevant: All PARAM_ADJUSTED variables (PRES, TEMP, PSAL) are filled; PARAM_ADJUSTED_QC = PARAM_QC; PARAM_ADJUSTED_ERROR = FillValue.
  (chunk text shown above, under c05)
- [ ] `qc:p022:s2.2.3:01:28dbe732` · **part** · QC manual, p.22, section “2.2.3 Real-time files with DATA_MODE = ‘A’” · `ai_checked` · human_reviewed: false
  Why relevant: Notes the adjusted fields are automatic and not checked by delayed-mode operators.
  > Users should be aware that even though the _ADJUSTED_ fields are filled in ‘A’ mode, the adjustments are applied in an automated manner in real-time and are not checked by delayed-mode operators.
- [ ] `qc:p023:s2.3:03:13b0371b` · **part** · QC manual, p.23, section “2.3 How to manage intermediate parameters in the R files” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: In 'A' mode all _ADJUSTED_ variables of the core parameters are filled.
  > = FillValue = FillValue = FillValue = FillValue
  > • When the R file has DATA_MODE = 'A', all the _ADJUSTED_ variables for the core parameters are filled. Hence none of the SCIENTIFIC_CALIB information should be set to FillValue (ie. empty). For the "ic" <PARAM>:
  > SCIENTIFIC_CALIB_EQUATION SCIENTIFIC_CALIB_COEFFICIENT SCIENTIFIC_CALIB_COMMENT SCIENTIFIC_CALIB_DATE
  > = 'not applicable' = 'not applicable' = 'not applicable' = YYYYMMDDHHMISS

Status: ai_checked · human_reviewed: false

### c06 — concept · exact · development

**Question:** How is JULD defined in the profile files, and what dates does the Impossible date test accept?

*Written from:* UM 2.2.2; QC 2.1.2

**Part: JULD definition**

- [ ] `um:p021:s2.2.2:16:6e550ea6` · **answers** · User's manual, p.21, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false
  Why relevant: JULD:units = 'days since 1950-01-01 00:00:00 UTC', relative Julian days with decimal part.
  > JULD:units = "days since 1950-01-01 00:00:00 UTC"; JULD:conventions = "Relative julian days with decimal part (as parts of day)"; JULD:resolution = X; JULD:_FillValue = 999999.; JULD:axis = "T"; char JULD_QC(N_PROF); JULD_QC:long_name = "Quality on date and time"; JULD_QC:conventions = "Argo reference table 2"; JULD_QC:_FillValue = " "; double JULD_LOCATION(N_PROF); JULD_LOCATION:long_name = "Julian day (UTC) of the location relative to REFERENCE_DATE_TIME";
- [ ] `qc:p011:s2.1.2:00:31ba2e1e` · **answers** · QC manual, p.11, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: States 'JULD = number of days elapsed since 1st January 1950'.
  > The following tests are applied in real-time on vertical profile data. Test 1. Platform identification test Every data centre handling float data and posting them on the GTS will need to prepare a metadata file for each float and in this is the WMO ID number that corresponds to each float ptt. There is no reason why, except because of a mistake, an unknown float ID should appear on the GTS. Action: If the correspondence between the float ptt cannot be matched to the correct WMO ID number, then none of the data from the float should be distributed on the GTS. Test 2. Impossible date test This test requires that the Julian day of a float profile be later than 1st January 1997 and earlier than the current date of the check (in UTC time). Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that:
- [ ] `um:p019:s2.2.2:06:5f4a0024` · **part** · User's manual, p.19, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Gives the Julian day reference date, 1 January 1950.
  > Comment This field contains the type of data contained in the file. The list of acceptable data types is in the reference table 1 (https://vocab.nerc.ac.uk/collection/R0 1/). Example : Argo profile File format version Example : “3.1” Version number of the data handbook. This field indicates that the data contained in this file are managed according to the policy described in the Argo data management handbook. Example : “1.0” Date of reference for Julian days. The recommended reference date time is “19500101000000” : January 1st 1950 00:00:00 Date and time (UTC) of creation of this file. Format : YYYYMMDDHHMISS Example : 20011229161700 :
- [ ] `um:p021:s2.2.2:15:81eaca1c` · **answers** · User's manual, p.21, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Declares JULD: Julian day (UTC) relative to REFERENCE_DATE_TIME.
  > number of the float"; FLOAT_SERIAL_NO:_FillValue = " "; char FIRMWARE_VERSION(N_PROF, STRING64); FIRMWARE_VERSION:long_name = "Instrument firmware version"; FIRMWARE_VERSION:_FillValue = " "; char WMO_INST_TYPE(N_PROF, STRING4); WMO_INST_TYPE:long_name = "Coded instrument type”; WMO_INST_TYPE:conventions = "Argo reference table 8"; WMO_INST_TYPE:_FillValue = " "; double JULD(N_PROF); JULD:long_name = "Julian day (UTC) of the station relative to REFERENCE_DATE_TIME"; JULD:standard_name = "time";
- [ ] `um:p021:s2.2.2:19:86b1f7a6` · **answers** · User's manual, p.21, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Explains JULD: integer part is the day, decimal part the time.
  > Firmware version of the float. Example : "013108" The dimension STRING32 instead of STRING64 remains accepted. Instrument type from WMO code table 1770. A subset of WMO table 1770 is documented in the reference table 8 (https://vocab.nerc.ac.uk/collection/R08/). Example : 846 : Webb Research float, Seabird sensor Julian day of the profile. The integer part represents the day, the decimal part represents the time of the profile. Date and time are in Universal Time. The Julian day is relative to REFERENCE_DATE_TIME. Example : 18833.8013889885 : July 25 2001 19:14:00 Quality flag on JULD date and time.

**Part: Impossible date test**

- [ ] `qc:p011:s2.1.2:00:31ba2e1e` · **answers** · QC manual, p.11, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Test 2: JULD must be later than 1 January 1997 and earlier than the date of the check.
  (chunk text shown above, under c06)
- [ ] `qc:p011:s2.1.2:01:29edf867` · **answers** · QC manual, p.11, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Gives the inequality 17167 <= JULD < UTC date of check and the action (flag 4, not put on the GTS).
  > 17167 <= JULD < UTC date of check Action: If JULD of a profile fails this test, the date of the profile should be flagged as bad data (‘4’), and none of the data from the profile should be distributed on the GTS. Test 3. Impossible location test This test requires that the observation latitude and longitude from a float profile be sensible. • Latitude in range −90° to 90° • Longitude in range −180° to 180° Action: If either latitude or longitude fails this test, the position should be flagged as bad data (‘4’). The data from the profile should be distributed on the GTS, because there is a QC flag in BUFR message to identify a bad location. Test 4.
- [ ] `qc:p092:s4:00:b78fbce2` · **answers** · QC manual, p.92, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Trajectory form of the Impossible date test: after 1 January 1997 and before the current date.
  > The following quality control tests are applied in real-time to data in the trajectory files. Test 1. Platform identification test (This test is not needed for traj files.) Every centre handling float data and posting them to the GTS will need to prepare a metadata file for each float and in this is the WMO number that corresponds to each float ptt. There is no reason why, except because of a mistake, an unknown float ID should appear on the GTS. Action: If the correspondence between the float ptt cannot be matched to the correct WMO number, then none of the data from the float should be distributed on the GTS. Test 2. Impossible date test This test requires that the Julian day of a float profile be later than 1st January 1997 and earlier than the current date of the check (in UTC time).
- [ ] `qc:p092:s4:01:00849797` · **answers** · QC manual, p.92, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Trajectory form of the test with the JULD limits.
  > Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that: 17167 <= JULD < UTC date of check. Action: If JULD of a profile fails this test, the date of the profile should be flagged as bad data (‘4’). Test 3. Impossible location test This test requires that the observation latitude and longitude from a float profile be sensible. • Latitude in range −90° to 90° • Longitude in range −180° to 180° Action: If either latitude or longitude fails this test, the position should be flagged as bad data (‘4’). Test 4. Position on land test This test requires that the observation latitude and longitude from a float profile be located in an ocean.

Status: ai_checked · human_reviewed: false

### c07 — concept · exact · development

**Question:** What drift speed makes a float fail the Impossible speed test?

*Written from:* QC 2.1.2

- [ ] `qc:p012:s2.1.2:04:7d25c5f4` · **answers** · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Test 5: drift speed should not exceed 3 m/s; above that, positions or times are bad.
  > Test 5. Impossible speed test Drift speeds for floats can be generated by using the positions and times of the floats when they are at the sea surface and between profiles. In all cases we would not expect the drift speed to exceed 3 ms−1. If it does, it means either the positions or times are bad data, or a float is mislabeled. Using the multiple positions that are normally available for a float while at the sea surface, it is often possible to isolate the one position or time that is in error. Action: If an acceptable position and time can be used from the available suite, then the data can be distributed on the GTS. Otherwise, the position, the time, or both, should be flagged as bad data (‘4’), and the data from the profile should be distributed on the GTS. (Note:
- [ ] `qc:p092:s4:02:49f1f949` · **answers** · QC manual, p.92, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Trajectory Impossible speed test: drift speed should not exceed 3 m/s.
  > Use can be made of any topography/bathymetry file that allows an automatic test to check if a position is located on land. We suggest the use of at least the 5-minute bathymetry file that is generally available. This is commonly called ETOPO5/TerrainBase and can be downloaded from: https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ngdc.mgg.dem:3141 Action: If a position cannot be located in an ocean, the position should be flagged as bad data (‘4’). Test 5. Impossible speed test Drift speeds for floats can be generated given the positions and times of the floats when they are at the surface and between profiles. In all cases we would not expect the drift speed to exceed 3 ms−1.

Status: ai_checked · human_reviewed: false

### c08 — concept · exact · held-out

**Question:** What pressure range does the Global range test treat as 'probably bad'?

*Written from:* QC 2.1.2

- [ ] `qc:p012:s2.1.2:05:4cbc556b` · **answers** · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Global range test: pressure in -5 to -2.4 dbar is 'probably bad'; below -5 dbar not allowed.
  > Floats that use the ARGOS system to obtain positions can use Test 20 in Section 4.) Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the ocean. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 psu. Action:
- [ ] `qc:p012:s2.1.2:06:3021c030` · **part** · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Action: -5 <= PRES <= -2.4 dbar gives QC flag 3.
  > If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'. If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 psu, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified.
- [ ] `qc:p093:s4:04:abe30eeb` · **answers** · QC manual, p.93, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Trajectory Global range test limits for pressure, temperature and salinity.
  > Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the oceans. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 PSU. Action: If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'.
- [ ] `qc:p093:s4:05:1f909b15` · **answers** · QC manual, p.93, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Flags applied for the trajectory Global range test limits.
  > If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 PSU, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified. In this case, specific ranges for observations from the Mediterranean Sea and the Red Sea further restrict what are considered sensible values. The Red Sea is defined by the region 10N, 40E; 20N, 50E; 30N, 30E; 10N, 40E.

Status: ai_checked · human_reviewed: false

### c09 — concept · exact · development

**Question:** What threshold does the Density inversion test use?

*Written from:* QC 2.1.2

- [ ] `qc:p015:s2.1.2:18:ca8a4fcb` · **answers** · QC manual, p.15, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Test 14: a threshold of 0.03 kg m-3 is allowed for small density inversions (top-to-bottom check).
  > Test 14. Density inversion test This test compares potential density between valid measurements in a profile, in both directions, ie. from top to bottom, and from bottom to top. Values of temperature and salinity at the same pressure level Pi should be used to compute potential density ρi (or σi = ρi − 1000) kg m−3, referenced to the mid-point between Pi and the next valid pressure level. A threshold of 0.03 kg m−3 should be allowed for small density inversions. Action: From top to bottom, if the potential density calculated at the greater pressure Pi+1 is less than that calculated at the lesser pressure Pi by more than 0.03 kg m−3, both the temperature and salinity values at Pi should be flagged as bad data (‘4’).
- [ ] `qc:p015:s2.1.2:19:e5fd9963` · **part** · QC manual, p.15, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Bottom-to-top direction, same 0.03 kg m-3 threshold.
  > From bottom to top, if the potential density calculated at the lesser pressure Pi-1 is greater than that calculated at the greater pressure Pi by more than 0.03 kg m−3, both the temperature and salinity values at Pi should be flagged as bad data (‘4’). Note: Test 14 is not performed in the Baltic Sea, defined by 2 rectangular zones, lon = [9.2, 9.2, 22.5, 22.5, 9.2] and lat = [53.5, 57, 57, 53.5, 53.5]; lon = [15.5, 15.5, 31, 31, 15.5] and lat = [56.5, 66.5, 66.5, 56.5, 56.5].

Status: ai_checked · human_reviewed: false

### c10 — concept · exact · held-out

**Question:** What does the Pressure increasing test check, and when does a measurement fail it?

*Written from:* QC 2.1.2

- [ ] `qc:p013:s2.1.2:09:6c216458` · **answers** · QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Test 8: defines the pressure-increasing check and when a measurement fails it (V1 >= min(Vpre) + PRES_reversal, and the shallow-to-deep version).
  > Test 8. Pressure increasing test This test checks PRES data sanity based on expected float behavior, taking into account expected behavior of higher resolution data. From deep to shallow, a measurement PRES fails the test if the pressure value V1 is the same or larger than any previous value Vpre plus a plausible pressure reversal threshold, PRES_reversal, i.e., if V1 >= min(Vpre) + PRES_reversal is true, then V1 fails the test. From shallow to deep, a measurement fails the test if the pressure value V1 is the same or smaller than any previous value Vpre minus a plausible pressure reversal threshold, PRES_reversal, i.e., if V1 <= max(Vpre) – PRES_reversal is true, then V1 fails the test.
- [ ] `qc:p013:s2.1.2:10:7e6108c3` · **part** · QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: PRES_reversal = 20 dbar, the flag (4) and in which direction the test is run.
  > If a pressure value fails this test with PRES_reversal = 20 dbar, that pressure value should be flagged as bad with PRES_QC = ‘4’. For near-surface profiles, this test should be run from the deepest pressure to the shallowest pressure. For all other profiles, this test should be run from the middle of the profile to the shallowest pressure, and from the middle of the profile to the deepest pressure. The middle of the profile is the pressure at length(profile)/2. Action: If a PRES value fails this test with PRES_reversal = 20 dbar, then that PRES value should be flagged as bad data (PRES_QC = ’4’). Test 9. Spike test The difference between sequential measurements, where one measurement is significantly different from adjacent ones, is a spike in both size and gradient.

Status: ai_checked · human_reviewed: false

### Batch 1 near-misses (deliberately NOT relevant)

- [ ] **NEAR-MISS for c01** `qc:p109:s6.1:03:23afc942` · QC manual, p.109, section “6.1 Reference Table 2: Argo quality control flag scale”
  Why it is not relevant: Notes on QC flags (character storage, 9 versus blank): about the flag scale but does not say what flag 4 means.
  > Notes on the Argo QC flags: (a). The QC flags are stored as a character variable, not a numeric variable, in the Argo netcdf files. Typically, a character variable will use ' ' as the FillValue, and a numeric variable will use 99999 as the FillValue. These are defined in the netcdf files. (b). Please distinguish between QC = '9' and QC = ' '. QC = '9' denotes missing values, or missing data, from a measurement, which can occur as a result of instrument problem or telemetry problem. QC = ' ' denotes empty spaces to pad the rectangular shapes of the variables in the netcdf files. (c). QC = '5' and '8' are only used in specific cases.

- [ ] **NEAR-MISS for c10** `qc:p013:s2.1.2:11:5e78895a` · QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles”
  Why it is not relevant: The neighbouring Spike test formula: another test, not the Pressure increasing test.
  > This test does not consider differences in pressure, but assumes a sampling that adequately reproduces changes in temperature and salinity with pressure. The algorithm is used on vertical profiles of temperature and salinity. Test value = | V2 − (V3 + V1)/2 | − | (V3 − V1) / 2 | where V2 is the measurement being tested, and V1 and V3 are the values above and below. Temperature: The V2 value is flagged when • the test value exceeds 6.0°C for pressures less than 500 dbar, or • the test value exceeds 2.0°C for pressures greater than or equal to 500 dbar. Salinity:

### Batch 1 decision

- [ ] approved as written
- [ ] approved with the corrections I have noted
- [ ] not approved


---

## Batch 2: c11 to c20 (concept questions)

### c11 — concept · exact · held-out

**Question:** How is the test value of the Spike test computed for temperature and salinity?

*Written from:* QC 2.1.2

- [ ] `qc:p013:s2.1.2:10:7e6108c3` · **part** · QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Introduces Test 9, the Spike test (one measurement differing from adjacent ones in size and gradient).
  > If a pressure value fails this test with PRES_reversal = 20 dbar, that pressure value should be flagged as bad with PRES_QC = ‘4’. For near-surface profiles, this test should be run from the deepest pressure to the shallowest pressure. For all other profiles, this test should be run from the middle of the profile to the shallowest pressure, and from the middle of the profile to the deepest pressure. The middle of the profile is the pressure at length(profile)/2. Action: If a PRES value fails this test with PRES_reversal = 20 dbar, then that PRES value should be flagged as bad data (PRES_QC = ’4’). Test 9. Spike test The difference between sequential measurements, where one measurement is significantly different from adjacent ones, is a spike in both size and gradient.
- [ ] `qc:p013:s2.1.2:11:5e78895a` · **answers** · QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Gives the test value |V2 - (V3+V1)/2| - |(V3-V1)/2| and the temperature thresholds.
  > This test does not consider differences in pressure, but assumes a sampling that adequately reproduces changes in temperature and salinity with pressure. The algorithm is used on vertical profiles of temperature and salinity. Test value = | V2 − (V3 + V1)/2 | − | (V3 − V1) / 2 | where V2 is the measurement being tested, and V1 and V3 are the values above and below. Temperature: The V2 value is flagged when • the test value exceeds 6.0°C for pressures less than 500 dbar, or • the test value exceeds 2.0°C for pressures greater than or equal to 500 dbar. Salinity:
- [ ] `qc:p013:s2.1.2:12:578ee91e` · **part** · QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Salinity thresholds and the action (flag 4).
  > The V2 value is flagged when • the test value exceeds 0.9 psu for pressures less than 500 dbar, or • the test value exceeds 0.3 psu for pressures greater than or equal to 500 dbar. Action: If the value V2 fails this test, it should be flagged as bad data (‘4’). If temperature and salinity values at the same pressure both fail this test, both values should be flagged as bad data (‘4’).

Status: ai_checked · human_reviewed: false

### c12 — concept · exact · held-out

**Question:** What values do PSAL_ADJUSTED and PSAL_ADJUSTED_ERROR take when PSAL_ADJUSTED_QC is 4?

*Written from:* QC 3.5.2

- [ ] `qc:p052:s3.5.2:00:79c48cd0` · **answers** · QC manual, p.52, section “3.5.2 Despiking the salinity profile” · `ai_checked` · human_reviewed: false
  Why relevant: Pointwise errors get PSAL_ADJUSTED_QC = '4'; whenever <PARAM>_ADJUSTED_QC = '4', the adjusted value and its error are FillValue.
  > Each salinity profile should be inspected visually for pointwise errors, such as spikes and other random irregularities. These pointwise errors are bad data points that are not adjustable in delayed-mode, and should be flagged with PSAL_ADJUSTED_QC = '4' and PSAL_QC = '4'. Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, <PARAM>_ADJUSTED = FillValue and <PARAM>_ADJUSTED_ERROR = FillValue.
- [ ] `qc:p108:s6.1:02:93c273b6` · **part** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: Delayed-mode meaning of flag 4: not adjustable, adjusted data replaced by FillValue.
  > Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayedmode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated, or other estimation) Missing value. Data parameter will record FillValue. Empty space in netcdf file.
- [ ] `qc:p048:s3.3.2:11:b6efef8a` · **part** · QC manual, p.48, section “3.3.2 Truncated Negative Pressure Drift (TNPD) in APEX floats” · `ai_checked` · human_reviewed: false
  Why relevant: Repeats the rule that PARAM_ADJUSTED_QC = '4' means PARAM_ADJUSTED and PARAM_ADJUSTED_ERROR = FillValue.
  > PRES_ADJUSTED_QC = ‘2’ TEMP_ADJUSTED_QC = ‘2’ PSAL_ADJUSTED_QC = ‘2’, while the pressure error should increase to 20 dbar: PRES_ADJUSTED_ERROR = 20 dbar. (b). For the severe part of the TNPD data after cycle-n, the adjusted variables should receive a dmqc flag of ‘4’: PRES_ADJUSTED_QC = ‘4’ TEMP_ADJUSTED_QC = ‘4’ PSAL_ADJUSTED_QC = ‘4’. Please note that whenever PARAM_ADJUSTED_QC = ‘4’, PARAM_ADJUSTED = FillValue, and PARAM_ADJUSTED_ERROR = FillValue.
- [ ] `qc:p042:s3.3:01:94c5740a` · **answers** · QC manual, p.42, section “3.3 Delayed-mode procedures for pressure” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Rule: with adjusted QC 4, the adjusted value and its error are FillValue.
  > Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, both <PARAM>_ADJUSTED and <PARAM>_ADJUSTED_ERROR should be set to FillValue.
- [ ] `qc:p051:s3.4:00:56739028` · **answers** · QC manual, p.51, section “3.4 Delayed-mode procedures for temperature” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: States the same FillValue rule for any parameter.
  > Delayed-mode QC for temperature is done by visual assessment of vertical profile plots of TEMP vs. PRES, and PSAL vs. TEMP. This assessment should be done in relation to measurements from the same float, as well as in relation to nearby floats and historical data. The assessment should aim to identify: (a) erroneous data points that cannot be detected by the real-time qc tests, and (b) vertical profiles that have the wrong shape. Bad data points identified by visual inspection in delayed-mode are recorded with TEMP_ADJUSTED_QC = ‘4’ and TEMP_QC = '4'. Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, <PARAM>_ADJUSTED = FillValue and <PARAM>_ADJUSTED_ERROR = FillValue.
- [ ] `qc:p057:s3.5.6:02:ab126cfd` · **answers** · QC manual, p.57, section “3.5.6 Assigning adjusted salinity, error estimates, and QC flags” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Unadjustable salinity: PSAL_ADJUSTED and error are FillValue, QC 4.
  > For float salinity that are considered bad and unadjustable in delayed-mode For example, large jumps in salinity from one cycle to another, salinity offset that has significant verical variation, or extreme behavior where the relative vertical T-S shape does not match good data. These measurements are bad and unadjustable: PSAL_ADJUSTED = FillValue; PSAL_ADJUSTED_QC = ‘4’; PSAL_QC = '4'; PSAL_ADJUSTED_ERROR = FillValue. For float salinity affected by instrument errors that are considered adjustable in delayed-mode These are measurements that are affected by instrument errors whose effects can be rectified by delayed-mode adjustments.
- [ ] `qc:p058:s3.5.6:06:623dcc13` · **answers** · QC manual, p.58, section “3.5.6 Assigning adjusted salinity, error estimates, and QC flags” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Large drift treated as unadjustable: the same FillValue settings.
  > If the magnitude of salinity sensor drift exceeds 0.05 psu, the delayed-mode operator should consider the following two options. (1). Salinity data are considered unadjustable in delayed-mode, because a pressureindependent offset adjustment is not sufficient. PSAL_ADJUSTED = FillValue; PSAL_ADJUSTED_QC = ‘4’; PSAL_QC = '4'; PSAL_ADJUSTED_ERROR = FillValue. PSAL should be put on the exclusion list with flag '4' and START_DATE that corresponds to the beginning of the sensor problem. (2). Salinity data are considered adjustable with a pressure-independent offset adjustment, but confidence in the adjustment is low. PSAL_ADJUSTED = original value + adjustment > 0.05;
- [ ] `qc:p059:sfig59:00:911688e0` · **answers** · QC manual, p.59, section “3.5.7 Summary flowchart of salinity delayed-mode procedures” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Flowchart: anomalous data get FillValue for value and error, QC 4.
  > Flowchart: Argo salinity sensor drift and offset QC procedures. Step 1: manual evaluation to detect anomalies on the relative profile, such as spikes, that are not detected in RT; remove anomalies that may skew the drift/offset correction. Anomalous data: do not use in least squares fit; set PSAL_ADJUSTED = FillValue, PSAL_ADJUSTED_ERROR = FillValue, PSAL_ADJUSTED_QC = 4. Other data: use in least squares fit. Next: use accepted methods and a reference database, split the series and select an appropriate length for the sliding window, to calculate recommended salinity adjustments. Next: PI evaluation: consider long time series and other supporting information to determine whether sensor malfunction has happened. Outcome A:
- [ ] `qc:p059:sfig59:02:3327d353` · **answers** · QC manual, p.59, section “3.5.7 Summary flowchart of salinity delayed-mode procedures” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Flowchart: unadjustable data get FillValue for value and error, QC 4.
  > PSAL_ADJUSTED = value recommended by statistical analyses or provided by the PI, PSAL_ADJUSTED_ERROR = max of the adjustment error term and 0.01 or uncertainty provided by the PI, PSAL_ADJUSTED_QC = 1, 2 or 3. If unadjustable: PSAL_ADJUSTED = FillValue, PSAL_ADJUSTED_ERROR = FillValue, PSAL_ADJUSTED_QC = 4.
- [ ] `um:p076:s3.2:03:fe892876` · **part** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Bad data: adjusted data are replaced by FillValue.
  > Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed. Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayed-mode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated or other estimation). Missing value. Data parameter will record FillValue. Empty space in NetCDF file*.

Status: ai_checked · human_reviewed: false

### c13 — concept · exact · held-out

**Question:** If TEMP is flagged 4, what flag should PSAL receive?

*Written from:* QC 2.1.4

- [ ] `qc:p020:s2.1.4:00:fc93a753` · **answers** · QC manual, p.20, section “2.1.4 Quality control flag application policy” · `ai_checked` · human_reviewed: false
  Why relevant: Rule (b): because PSAL is computed from TEMP and CNDC, if temperature is flagged 4 (or 3), salinity is flagged 4 (or 3).
  > The following are some general rules on how to apply QC flags. (a). The QC flag value assigned by a test cannot override a higher value from a previous test. Example: a QC flag ‘4’ (bad data) set by the Exclusion List Test cannot be decreased to QC flag ‘3’ (bad data that are potentially correctable) set by the Gross Salinity or Temperature Sensor Drift Test. (b). Because salinity (PSAL) is calculated from temperature (TEMP) and conductivity (CNDC), if temperature is flagged ‘4’ (or ‘3’), then salinity is flagged ‘4’ (or ‘3’). For floats where CNDC values are reported, CNDC_QC = PSAL_QC. (c).

Status: ai_checked · human_reviewed: false

### c14 — concept · exact · held-out

**Question:** What binary ID is recorded in HISTORY_QCTEST for RTQC test number 19?

*Written from:* QC 6.3; UM 3.11

- [ ] `qc:p111:s6.3:00:c8f736ac` · **answers** · QC manual, p.111, section “6.3 Reference Table 11: RTQC tests binary ID” · `ai_checked` · human_reviewed: false
  Why relevant: Reference Table 11 pairs test numbers with binary IDs: test 19 has binary ID 524288.
  > This table lists the binary ID of the RTQC tests. This table is Reference Table 11 in the Argo User’s Manual. Each RTQC test has a unique Test Number (n). The binary ID (2n) of the unique test number (n) is used to record rtqc tests performed and failed in the history variable HISTORY_QCTEST.
  > Test number (n) 1 2
  > Binary ID (2n) 2 4
  > 3
  > 8
  > 4
  > 16
  > 5
  > 32
  > 6
  > 64
  > 7
  > 128
  > 8
  > 256
  > 9
  > 512
  > 10
  > 1024
  > 11
  > 2048
  > 12
  > 4096
  > 13
  > 8192
  > 14
  > 16384
  > 15
  > 32768
  > 16
  > 65536
  > 17
  > 131072
  > 18
  > 262144
  > 19
  > 524288
  > 20
  > 1048576
  > 21
  > 2097152
  > 22
  > 4194304
  > 23
  > 8388608
  > 24
  > 16777216
  > 25
  > 33554432

*Removed by the cross-check:* `um:p080:s3.11:00:3e74d5f6`

Status: ai_checked · human_reviewed: false

### c15 — concept · exact · held-out

**Question:** What do the overall profile quality flags A to F in Reference Table 2a mean?

*Written from:* QC 6.2; UM 3.2.2

- [ ] `qc:p110:s6.2:00:f00066c9` · **answers** · QC manual, p.110, section “6.2 Reference Table 2a: overall profile quality flags” · `ai_checked` · human_reviewed: false
  Why relevant: Defines N (percentage of good levels) and starts the flag table (' ' and A).
  > This table is used for all measured parameters. This table is Reference Table 2a in the Argo User’s Manual. N is defined as the percentage of levels with good data where: • QC flag values of '1', '2', '5', '8' (only used in the S- files) are GOOD data • QC flag values of '0' (no QC), '9' (missing), ' ' (FillValue) are NOT USED in the computation • QC flag values of '3', '4' are BAD data The computation should be taken from <PARAM>_ADJUSTED_QC if available and from <PARAM>_QC otherwise. n Meaning ' ' No QC is perforrmed or no usable flag values are present A N = 100%;
- [ ] `qc:p110:s6.2:01:6ca651c7` · **answers** · QC manual, p.110, section “6.2 Reference Table 2a: overall profile quality flags” · `ai_checked` · human_reviewed: false
  Why relevant: Completes the table: B 75-100%, C 50-75%, D 25-50%, E 0-25%, F no good levels.
  > All profile levels contain good data B 75% <= N < 100% C 50% <= N < 75% D 25% <= N < 50% E 0% < N < 25% F N = 0%; No profile levels have good data
- [ ] `um:p077:s3.2.2:00:76597c18` · **answers** · User's manual, p.77, section “3.2.2 Reference table 2a: overall profile quality flag https://vocab.nerc.ac.uk/collection/RP2/current” · `ai_checked` · human_reviewed: false
  Why relevant: The User's manual's Reference Table 2a: definition of N and the first flags.
  > N is defined as the percentage of levels with good data where:
  > ● QC flag values of 1, 2, 5, 8 (only used in S-files) are GOOD data ● QC flag values of 0 (no QC), 9 (missing) or “ “ (FillValue) are NOT USED in the computation ● QC flag values of 3, 4 are BAD data
  > The computation should be taken from <PARAM_ADJUSTED>_QC if available and from <PARAM>_QC otherwise.
  > n Meaning
  > “ “ No QC is performed or no usable flag values are present
  > A
  > N = 100%; All profile levels contain good data.
  > B
  > 75% <= N < 100%
  > C
  > 50% <= N < 75%
  > D
- [ ] `um:p077:s3.2.2:01:49ccc691` · **answers** · User's manual, p.77, section “3.2.2 Reference table 2a: overall profile quality flag https://vocab.nerc.ac.uk/collection/RP2/current” · `ai_checked` · human_reviewed: false
  Why relevant: Completes flags B to F and gives a worked example.
  > B
  > 75% <= N < 100%
  > C
  > 50% <= N < 75%
  > D
  > 25% <= N < 50%
  > E
  > 0% < N < 25%
  > F
  > N = 0%; No profile levels have good data.
  > Example: a TEMP profile has 60 levels (3 levels contain missing values). ● 45 levels are flagged as 1 ● 5 levels are flagged as 2 ● 7 levels are flagged as 4 ● 3 levels are flagged as 9 (missing) Percentage of good levels = ( (45 + 5) / 57) * 100 = 87.7% PROFILE_TEMP_QC = “B”;

Status: ai_checked · human_reviewed: false

### c16 — concept · exact · held-out

**Question:** What does POSITION_QC = '8' signify in delayed-mode?

*Written from:* QC 3.2

- [ ] `qc:p042:s3.2:00:d75f25b9` · **answers** · QC manual, p.42, section “3.2 Delayed-mode procedures for JULD, LATITUDE, LONGITUDE” · `ai_checked` · human_reviewed: false
  Why relevant: Estimated positions replacing erroneous or missing ones are marked POSITION_QC = '8' (and JULD_QC = '8' for dates).
  > Delayed-mode operators should check that JULD in the profiles are in chronological order. Erroneous or missing JULD values should be replaced with another telemetered value if available, or replaced with interpolated values and marked with JULD_QC = ‘8’. Profile positions in LONGITUDE, LATITUDE should be checked for outliers. Erroneous or missing LONGITUDE, LATITTUDE values should be replaced with another telemetered value if available, or replaced with estimated values and marked with POSITION_QC = ‘8’. Two optional variables: POSITION_ERROR_ESTIMATED and POSITION_ERROR_ESTIMATED_COMMENT, can be filled.
- [ ] `qc:p109:s6.1:04:9342fdf9` · **part** · QC manual, p.109, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: QC = '8' is used in POSITION_QC and JULD_QC to denote estimated locations and times.
  > QC = '5' is only used in CHLA_ADJUSTED_QC to denote adjusted data that have value changed due to the NonPhotochemical Quenching (NPQ) correction. QC = '5' is not used in <PARAM>_QC because the raw values should never be altered. QC = '8' is used in POSITION_QC and JULD_QC, to denote estimated locations and times, for profiles whose positions and Julian days are missing. In vertical profile data, <PARAM>_QC = '8' and <PARAM>_ADJUSTED_QC = '8' are only used in the synthetic S- files; they are not used in any R-, D-, BR-, BD- files. (d).
- [ ] `qc:p101:s5.3:01:b40972d4` · **answers** · QC manual, p.101, section “5.3 Positions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Estimated positions are recorded with POSITION_QC = '8'.
  > How to estimate float positions
  > If positions are missing, or not available because floats are prevented from surfacing as a result of the ice-avoidance algorithm, or the reported positions are bad, then an estimated position can be added to the trajectory file. The most commonly used estimation method is linear interpolation between known positions. Other more involved methods that have been published in peer-reviewed publications can also be used.
  > If a position has been estimated, insert it into the trajectory file as follows:
  > LATITUDE
  > = estimated latitude
  > LONGITUDE
  > = estimated longitude
  > POSITION_ACCURACY = 'U' (unknown)
  > POSITION_QC
  > = '8' (estimated)
  > AXES_ERROR_ELLIPSE = estimate of error (optional)
- [ ] `qc:p101:s5.3:02:022a9b59` · **answers** · QC manual, p.101, section “5.3 Positions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Profile files with estimated positions use POSITION_QC = '8'.
  > POSITION_QC
  > = '8' (estimated)
  > AXES_ERROR_ELLIPSE = estimate of error (optional)
  > Update positions in the profile files: • If the first surface position is found to be bad, swap the next best surface position and time into LATITUDE, LONGITUDE and JULD_LOCATION in the corresponding profile file. If there is no good surface position, consider estimating a position. • If a position has been estimated, insert it into the corresponding profile file with POSITION_QC = '8'. Two optional variables: POSITION_ERROR_ESTIMATED and POSITION_ERROR_ESTIMATED_COMMENT, can be filled.
- [ ] `um:p022:s2.2.2:27:d1a63bad` · **part** · User's manual, p.22, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Gives POSITION_QC 8 as the estimated value, with examples.
  > See reference table 16 (https://vocab.nerc.ac.uk/collection/R16/). Unique number of the mission to which this profile belongs. See note on floats with multiple configurations §2.4.6.1. The number 0 (zero) can be used to denote the float’s mission prelude, if it exists.
  > Note: how to sort STATION_PARAMETERS variable The parameters listed in STATION_PARAMETERS should be sorted in the same order within a given float’s data file.
  > Examples with POSITION_QC is 8 (estimated value) Case 1: only one system has been used for the interpolation. That system is shown in POSITIONING_SYSTEM.

Status: ai_checked · human_reviewed: false

### c17 — concept · exact · held-out

**Question:** What is Truncated Negative Pressure Drift (TNPD) in APEX floats?

*Written from:* QC 3.3.2

- [ ] `qc:p045:s3.3.2:00:44e02c49` · **answers** · QC manual, p.45, section “3.3.2 Truncated Negative Pressure Drift (TNPD) in APEX floats” · `ai_checked` · human_reviewed: false
  Why relevant: APEX floats with Apf-5, -7, -8 controllers set negative surface pressure to zero (adding 5 dbar), losing the information needed to adjust pressure.
  > APEX floats with the Apf-5, Apf-7, or Apf-8 controllers that set negative SURFACE PRESSURE (SP) to zero (then add an artificial 5 dbar) present a challenge to delayed-mode qc because information from SP on any negative pressure offset is lost, thus making the pressure data unadjustable1. The problem with some of these APEX floats having unknown negative pressure error escalated with the discovery of the oil microleak defect in Druck pressure sensors. The Druck oil microleak defect manifests itself as increasingly negative offset at all pressures and will eventually end the useful life of the float.
- [ ] `qc:p045:s3.3.2:01:81ea705d` · **part** · QC manual, p.45, section “3.3.2 Truncated Negative Pressure Drift (TNPD) in APEX floats” · `ai_checked` · human_reviewed: false
  Why relevant: How TNPD is recognised: long periods of zero surface-pressure readings.
  > During delayed-mode qc of pressure measurements from APEX floats with the Apf-5, Apf-7, or Apf-8 controllers, operators should first remove erroneous SP values and any isolated spikes in the time series by following the procedure described in Section 3.2.1. The delayed-mode operator should then examine the resulting valid and despiked SP time series, and determine whether there are long periods of zero SP readings (after removing the artificial 5 dbar) that qualify as “Truncated Negative Pressure Drift”, which has the following definition: Truncated Negative Pressure Drift (TNPD) refers to the part of a float’s time series from which valid and despiked SP (after removing the artificial 5 dbar) reads continuously zero without reverting back to positive values or containing any occasional positive values.
- [ ] `qc:p045:s3.3.2:02:954fd956` · **part** · QC manual, p.45, section “3.3.2 Truncated Negative Pressure Drift (TNPD) in APEX floats” · `ai_checked` · human_reviewed: false
  Why relevant: The continuous zero-reading period must span at least 6 months.
  > The continuous valid zero-reading period needs to span at least 6 months, preferably longer. This captures the microleakers whose oil leak rates are fastest and allows for seasonal variability from half of an annual cycle when surface pressure values may read just below zero. For floats whose useful life is less than 6 months or when the continuous valid zero-reading period is shorter than 6 months, the qualifying time span is at the PI’s discretion. Examples (a) to (d) below illustrate some cases that should or should not be classified as TNPD. Please note that in all of the following schematic examples, SP represents valid and despiked values (after removing the artificial 5 dbar). Example (a). 100% of the time series is TNPD.

*Removed by the cross-check:* `qc:p049:s3.3.2:13:c9fd6c8b`

Status: ai_checked · human_reviewed: false

### c18 — concept · exact · held-out

**Question:** What is the Druck oil microleak defect and how does it show up in pressure data?

*Written from:* QC 3.3.2

- [ ] `qc:p114:s7:03:154def34` · **answers** · QC manual, p.114, section “7 Druck pressure sensor “snowflakes” problem” · `ai_checked` · human_reviewed: false
  Why relevant: Oil microleak past the seal causes volume loss, shown as an increasing negative offset at all pressures; early stages are still correctable.
  > 8. Druck pressure sensor “oil microleak” problem Another pathology in Druck pressure sensors is oil microleak past the glass/metal seal. This oil leak leads to an internal volume loss, which then exhibits itself as an increasing negative offset at all pressures. At the early stages of oil microleak, float measurements are still correctable and usable. However, as more and more oil is leaked, the flexible titanium diaphragm will dip so far down the oil chamber that it will short the electrical parts, causing erratic behaviour in float measurements. This is the end stage of oil microleak, and the data at this point are bad and unadjustable. 9. Incorrect pressure sensor coefficient Incorrect scaling coefficient in the pressure sensor will give anomalous T-S curves at depth.
- [ ] `qc:p045:s3.3.2:00:44e02c49` · **part** · QC manual, p.45, section “3.3.2 Truncated Negative Pressure Drift (TNPD) in APEX floats” · `ai_checked` · human_reviewed: false
  Why relevant: Links the oil microleak defect to unknown negative pressure error in APEX floats.
  (chunk text shown above, under c17)
- [ ] `qc:p047:s3.3.2:05:3029ee91` · **part** · QC manual, p.47, section “3.3.2 Truncated Negative Pressure Drift (TNPD) in APEX floats” · `ai_checked` · human_reviewed: false
  Why relevant: How it shows up: positive salinity drift and other T/S anomalies.
  > Since July 2009 SeaBird has begun screening Druck pressure sensors in order to identify those transducers that have microleaks. One way to identify affected floats is by T/S analysis, since severe pressure error will lead to observable T/S anomalies. Anomalies associated with severe negative pressure drift include: (a). Positive salinity drift; e.g. pressure error of −20 dbar will cause a positive salinity error of approximately 0.01 PSS-78. Comparison methods that are used to determine conductivity sensor drift (e.g. OWC) can be used as diagnostic tools for these cases. Please refer to Section 3.5 for descriptions of these comparison methods for salinity. (b). Cold temperature anomaly whose size depends on vertical temperature gradient. (c).
- [ ] `qc:p047:s3.3.2:06:3701dd88` · **part** · QC manual, p.47, section “3.3.2 Truncated Negative Pressure Drift (TNPD) in APEX floats” · `ai_checked` · human_reviewed: false
  Why relevant: Further signs: low dynamic height, shoaling isotherms, erratic telemetry.
  > Float-derived dynamic height anomalies significantly lower than satellite-derived sea level anomalies. (d). Shoaling of isotherm depths independent of time/space migration of the float. In addition to T/S analysis, delayed-mode operators should also observe when a float begins telemetering highly erratic data. This is a sign that it may be suffering from the Druck oil microleak problem, and that the pressure sensor may be about to fail completely. Note that symptoms of this failure are very similar to those of the Druck “snowflakes” problem, which affected floats that were manufactured in 2002 and 2003. Please refer to Appendix 6.3 for a brief description of the Druck “snowflakes” problem.

Status: ai_checked · human_reviewed: false

### c19 — concept · exact · development

**Question:** What is the Druck pressure sensor 'snowflakes' problem in SBE41 CTDs?

*Written from:* QC 7

- [ ] `qc:p113:s7:00:d55eff5b` · **answers** · QC manual, p.113, section “7 Druck pressure sensor “snowflakes” problem” · `ai_checked` · human_reviewed: false
  Why relevant: About 4% of SBE41 CTDs made in late 2002 to 2003 had the Druck 'snowflakes' problem, caused by titanium oxide particles shorting the sensor.
  > About 4% of SBE41 CTDs that were manufactured in late 2002 through end of 2003 have experienced the Druck pressure sensor “snowflakes” problem. SeaBird has fixed this problem in 2004, so this feature is only included in this section for identifying the historical profiles that have been affected. The Druck pressure sensor “snowflakes” problem is due to internal electrical shorting by the growth of titanium oxide particles (‘snowflakes’) in the oil-filled cavity in the pressure sensor, causing the pressure sensor to report erratic pressure measurements, or going to full scale, i.e. either report PRES ~ 3000 dbar or −3000 dbar. These erratic pressure measurements will preferentially report deeper than correct. The firmware tries to adjust the piston according to the erroneous deeper pressures, causing the float to park shallower.
- [ ] `qc:p113:s7:01:cdaecaae` · **part** · QC manual, p.113, section “7 Druck pressure sensor “snowflakes” problem” · `ai_checked` · human_reviewed: false
  Why relevant: Consequences: floats become surface drifters and sample at close-together levels.
  > The float will thus progressively become a surface drifter. Erroneous deeper pressures will also result in the firmware placing the pointer at the deeper nominal sampling levels in the lookup table, thus causing the float to take a sample everytime the firmware performs a lookup (every 6 seconds). The result is a series of measurements from very close-together depth levels. Progressively shallower profiles and close-together measurements are therefore two ways to identify whether the Druck pressure sensor has been contaminated. When the Druck pressure sensor has been contaminated, pressure measurements become suspect and should be considered bad. The corresponding temperature and salinity measurements are therefore also suspect and should be considered bad.
- [ ] `qc:p113:s7:02:e7654171` · **part** · QC manual, p.113, section “7 Druck pressure sensor “snowflakes” problem” · `ai_checked` · human_reviewed: false
  Why relevant: Figure caption: sampling pressures become close together and erratic, measurements bad or missing.
  > This plot shows the sampling pressures of a float affected by the Druck "snowflakes" problem. Starting from profile #54, the sampling pressures become increasingly close together and erratic. The float CTD measurements also become erratic, bad, or missing.

Status: ai_checked · human_reviewed: false

### c20 — concept · exact · held-out

**Question:** What is a GDAC and what does it distribute?

*Written from:* UM 7.6

- [ ] `um:p099:s7.6:00:a8a43d8c` · **answers** · User's manual, p.99, section “7.6 Global Data Assembly Centre (GDAC)” · `ai_checked` · human_reviewed: false
  Why relevant: Defines the GDAC: it distributes the best copy of the data files, replacing a file when a higher quality one is available.
  > The GDAC distributes the best copy of the data files. When a higher quality data file (e.g. calibrated data) is available, it replaces the previous version of the data file.
- [ ] `um:p090:s4:00:0be4cf1e` · **answers** · User's manual, p.90, section “4 Data access” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: The whole data set is available from the global data centres (GDACs).
  > The whole Argo data set is available in real time and delayed mode from the global data centres (GDACs). The FTP addresses are: ● ftp://ftp.ifremer.fr/ifremer/argo The whole Argo dataset is available in a one click download from Argo DOI (monthly updated) ● https://doi.org/10.17882/42182 The GDACs internet addresses are: ● http://www.usgodae.org/argo/argo.html ● http://www.argodatamgt.org The 2 GDACs offer the same data set that is mirrored in real time. More on GDACs organization:

Status: ai_checked · human_reviewed: false

### Batch 2 near-misses (deliberately NOT relevant)

- [ ] **NEAR-MISS for c11** `qc:p014:s2.1.2:14:f8dbaff0` · QC manual, p.14, section “2.1.2 Quality control tests on vertical profiles”
  Why it is not relevant: The obsolete Gradient test uses |V2 - (V3+V1)/2| without the second term and different thresholds: not the Spike test.
  > The test does not consider differences in pressure but assumes a sampling that adequately reproduces changes in temperature and salinity with pressure. The algorithm is used on vertical profiles of temperature and salinity. Test value = | V2 − (V3 + V1)/2 | where V2 is the measurement being tested, and V1 and V3 are the values above and below. Temperature: The V2 value is flagged when • the test value exceeds 9.0°C for pressures less than 500 dbar, or • the test value exceeds 3.0°C for pressures greater than or equal to 500 dbar. Salinity:

- [ ] **NEAR-MISS for c17** `qc:p043:s3.3.1:00:e814fccc` · QC manual, p.43, section “3.3.1 Delayed-mode pressure adjustment for APEX and NAVIS floats”
  Why it is not relevant: Surface-pressure adjustment for APEX and NAVIS floats: same float family, but not TNPD.
  > Similar to the real-time procedure, pressures from APEX and NAVIS floats should be adjusted for offsets by using SURFACE PRESSURE (SP) values in delayed-mode. These SP values are stored in the Argo technical files, depending on the type of controller, as: • PRES_SurfaceOffsetNotTruncated_dbar, or • PRES_SurfaceOffsetTruncatedPlus5dbar_dbar. The SP time series is examined and treated in delayed-mode as follows: (1). Subtract 5 dbar from PRES_SurfaceOffsetTruncatedPlus5dbar_dbar. SP values in PRES_SurfaceOffsetNotTruncated_dbar are used as they are, without needing to subtract 5dbar. (2).

### Batch 2 decision

- [ ] approved as written
- [ ] approved with the corrections I have noted
- [ ] not approved


---

## Batch 3: c21 to c30 (concept questions)

### c21 — concept · exact · development

**Question:** What does a DAC do in Argo data management?

*Written from:* UM 7.7

- [ ] `um:p099:s7.7:00:f2c7af0d` · **answers** · User's manual, p.99, section “7.7 Data Assembly Centre (DAC)” · `ai_checked` · human_reviewed: false
  Why relevant: Defines the DAC: it assembles Argo files and delivers them to the two GDACs.
  > The DAC assembles Argo files and delivers these to the two Global Data Assembly Centers (GDACs).
- [ ] `um:p097:s6.1:00:c5d2de28` · **part** · User's manual, p.97, section “6.1 File submission from DAC to GDACs” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Each DAC regularly submits its new files to both GDACs.
  > Each DAC regularly submits all its new files to both USGODAE and Coriolis GDACs. On both GDACs, each DAC has an ftp account with: ● a submit directory to submit files; ● a reject directory that contains the submitted files that were rejected by GDACs files format checker. Seven types of files are accepted on GDAC: ● A float metadata file ● A float trajectory file ● A float technical data file ● A float’s cycle file ● The DAC’s geylist ● A removal file ● A compressed file containing a series of above files Each GDAC checks the file format. If agreed, the file is pushed on the GDAC ftp server or processed. Otherwise, the file is moved in the reject directory, an error message is sent to the DAC contact point.

Status: ai_checked · human_reviewed: false

### c22 — concept · exact · development

**Question:** What is the WMO Global Telecommunication System (GTS)?

*Written from:* UM 7.8

- [ ] `um:p099:s7.8:00:65b85f2d` · **answers** · User's manual, p.99, section “7.8 GTS” · `ai_checked` · human_reviewed: false
  Why relevant: Defines the GTS as WMO's communications and data management component.
  > WMO's Global Telecommunication System (GTS) is the communications and data management component that allows the World Weather Watch (WWW) to operate through the collection and distribution of information critical to its processes. WMO: World Meteorological Organization
- [ ] `um:p092:s4.2:00:43e6f72e` · **answers** · User's manual, p.92, section “4.2 Other data sources” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: GTS is a network operated by the WMO that also carries Argo data.
  > All Argo data are available from Argo GDACs (Global data centres). Most Argo data are also available from GTS (Global Telecommunication System), a network operated by WMO (World Meteorological Organization). Argo profiles data are distributed on GTS as BUFR messages with template n° 3-15-003. The description of these format is available from the WMO web site (https://public.wmo.int)

Status: ai_checked · human_reviewed: false

### c23 — concept · exact · held-out

**Question:** What does the Frozen profile test detect, and what typical differences between profiles does it assume?

*Written from:* QC 2.1.2

- [ ] `qc:p016:s2.1.2:25:49d29538` · **answers** · QC manual, p.16, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Frozen profile test: detects a float repeating the same profile; typical differences are about 0.001 psu and 0.01 degC.
  > Frozen profile test This test is used to detect a float that reproduces the same profile (with very small deviations) repeatedly. Typically, the differences between two profiles are of the order of 0.001 psu for salinity and of the order of 0.01°C for temperature. A). Derive temperature and salinity profiles by averaging the original profiles to get mean values for each profile in 50 dbar slabs (T_prof, T_previous_prof; S_prof, S_previous_prof). This is necessary because the floats do not sample at the same level for each profile.
- [ ] `qc:p017:s2.1.2:26:9d0b89b3` · **part** · QC manual, p.17, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: How the differences between successive profiles are computed.
  > B). Obtain absolute values of the difference between the averaged temperature and salinity profiles as follows: • deltaT = abs(T_prof − T_previous_prof) • deltaS = abs(S_prof − S_previous_prof) C). Find the maximum, minimum and mean of the absolute values of the averaged differences between profiles for temperature and salinity: • mean(deltaT), max(deltaT), min(deltaT) • mean(deltaS), max(deltaS), min(deltaS) D). To fail the test, require that:
- [ ] `qc:p017:s2.1.2:27:a7714419` · **answers** · QC manual, p.17, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Thresholds below which a profile counts as frozen, and the flag given.
  > • max(deltaT) < 0.3°C • min(deltaT) < 0.001°C • mean(deltaT) < 0.02°C • max(deltaS) < 0.3 psu • min(deltaS) < 0.001 psu • mean(deltaS) < 0.004 psu Action: If a profile fails this test, all measurements from the profile are flagged as bad data (‘4’). If a float fails this test on 5 consecutive cycles, it is inserted in the exclusion list.

Status: ai_checked · human_reviewed: false

### c24 — concept · exact · development

**Question:** What is the Stuck value test and which QC flag results when it fails?

*Written from:* QC 2.1.2

- [ ] `qc:p014:s2.1.2:16:530e3254` · **answers** · QC manual, p.14, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Test 13: the Stuck value test looks for identical temperature or salinity measurements in a profile.
  > This range is not always large enough to accommodate conditions that are encountered in the ocean. When the range is exceeded, stored values rollover to the lower end of the range. This rollover should be detected and compensated for when profiles are constructed from the data stream from the float. This test is used to make sure the rollover is properly detected. • Temperature difference between adjacent pressures > 10°C • Salinity difference between adjacent pressures > 5 psu Action: Values that fail the test should be flagged as bad data (‘4’). If temperature and salinity values at the same pressure both fail this test, both values should be flagged as bad data (‘4’). Test 13. Stuck value test This test looks for measurements of temperature and salinity in a profile being identical. Action:
- [ ] `qc:p014:s2.1.2:17:3206d0da` · **answers** · QC manual, p.14, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Action: all values of the affected parameter are flagged 4; if both are affected the whole profile is flagged 4.
  > If this occurs, all the values of the affected parameter should be flagged as bad data (‘4’). If both temperature and salinity are affected, then all observed values from the profile should be flagged as bad data (‘4’).

Status: ai_checked · human_reviewed: false

### c25 — concept · exact · held-out

**Question:** How is PRESSURE_THRESHOLD defined in the Deepest pressure test?

*Written from:* QC 2.1.2

- [ ] `qc:p017:s2.1.2:28:d28ebd45` · **answers** · QC manual, p.17, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: PRESSURE_THRESHOLD = CONFIG_ProfilePressure_dbar + tolerance; tolerance falls from 150% at 10 dbar to 10% at 1000 dbar, 100 dbar above 1000.
  > Test 19. Deepest pressure test This test requires that a profile has pressures that are not greater than a pressure threshold, where PRESSURE_THRESHOLD = CONFIG_ProfilePressure_dbar + tolerance. The tolerance is a percentage of CONFIG_ProfilePressure_dbar, where the percentage decreases linearly from 150% at CONFIG_ProfilePressure_dbar = 10 dbar, to 10% at CONFIG_ProfilePressure_dbar = 1000 dbar. For CONFIG_ProfilePressure_dbar > 1000 dbar, the tolerance is 100 dbar. The varying threshold is to allow for floats having difficulties to stabilize precisely at shallower pressures.
- [ ] `qc:p017:s2.1.2:29:9fe001d9` · **part** · QC manual, p.17, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Where the configuration value comes from and the action (flag 3); starts the threshold table.
  > The value of CONFIG_ProfilePressure_dbar comes from the meta.nc file of the float. DACs are reminded to check that these records are correct; otherwise, profiles will fail or pass this test erroneously.
  > Action: When PRES > PRESSURE_THRESHOLD, those pressures and their corresponding temperature and salinity measurements should be flagged with PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'.
  > The following table provides the various pressure threshold values.
  > CONFIG_ProfilePressure_dbar 10 20 30 40 50
  > percentage (%) 150.00 148.59 147.17 145.76 144.34
  > tolerance (dbar) 15.00 29.72 44.15 58.30 72.17

Status: ai_checked · human_reviewed: false

### c26 — concept · everyday · held-out

**Question:** How do the scientists tell that a sensor has slowly gone off over time rather than the ocean simply changing?

*Written from:* QC 3.6.1

- [ ] `qc:p061:s3.6.1:00:b556f6b6` · **answers** · QC manual, p.61, section “3.6.1 Do not confuse natural variability with sensor drift” · `ai_checked` · human_reviewed: false
  Why relevant: Compare to reference data on deep isotherms and several water masses so natural variability is not mistaken for drift.
  > Salinity sensor drift in profiling float data is diagnosed by comparing time series of float data to nearby reference data. The comparisons are best done on isotherms that have the least salinity variability. These are usually deep isotherms where water masses have relatively uniform salinity ranges that are stable over time. Ideally (even though this is not always possible), sensor drift should be diagnosed by examining multiple water masses, or multiple isotherms, so that natural variability in one water mass is not misinterpreted as sensor drift. Natural variability can include floats moving to another area with different water masses, or floats crossing oceanic fronts and eddies, or temporal variability in the reference data, etc. Tips:
- [ ] `qc:p052:s3.5.3:01:e6e5390e` · **part** · QC manual, p.52, section “3.5.3 Evaluating salinity sensor drift and offset” · `ai_checked` · human_reviewed: false
  Why relevant: Drifts and offsets can be sensor-related or real ocean events; experts must distinguish them.
  > If ΔS = a + bt, where t is time, then a is the offset and b is the drift rate. Note that these drifts and offsets can be sensor-related, or they can be real ocean events that appear like sensor drifts and offsets. Evaluation by ocean salinity experts is needed to distinguish between sensor errors and real ocean events.
- [ ] `qc:p053:s3.5.3:05:ed73f799` · **answers** · QC manual, p.53, section “3.5.3 Evaluating salinity sensor drift and offset” · `ai_checked` · human_reviewed: false
  Why relevant: Inspect as long a float time series as possible and independent information so real ocean events are not confused with drift.
  > An estimate of DS is also computed by least squares fit. Delayed-mode operators should determine if the differences are due to sensor problems or real ocean features such as eddies, fronts, water mass boundaries, and natural ocean changes. Care should be taken to not confuse real ocean events with sensor drift and offset. This is done by inspecting as long a float time series as possible, and by evaluating other independent information.
- [ ] `qc:p054:s3.5.3:06:b316bf87` · **part** · QC manual, p.54, section “3.5.3 Evaluating salinity sensor drift and offset” · `ai_checked` · human_reviewed: false
  Why relevant: Diagnostic tools: trends that reverse or oscillate suggest ocean features, not sensor drift.
  > Some of the diagnostic tools are: • Inspecting the trend of DS over time. Trends that reverse directions, or oscillate, are difficult to explain in terms of systematic sensor malfunction. These are often caused by the float sampling oceanographic features (e.g. eddies, fronts, etc.) that are not adequately described in the reference database. • Visually checking the float migration path with reference to oceanographic features such as eddies and fronts that can introduce complications to the objective maps. • Inspecting contour plots of float salinity anomaly time series versus pressure. Systematic sensor malfunction should show up as salinity anomalies over several water masses. • Using other independent oceanographic atlases to anticipate water mass changes along the float migration path that can be misinterpreted as sensor drift.
- [ ] `qc:p052:s3.5.3:00:86065709` · **answers** · QC manual, p.52, section “3.5.3 Evaluating salinity sensor drift and offset” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Drift and offset show up in the trend of the salinity difference over time.
  > The free-moving nature of profiling floats means that most float salinity measurements are without accompanying in-situ “ground truth” data for absolute calibration (such as those afforded by shipboard CTD measurements). Therefore, Argo delayed-mode procedures for checking salinity sensor calibration drift and offset rely on reference datasets and linear regression analysis. However, since the ocean has inherent spatial and temporal variabilities, these adjustments are subject to uncertainties. Users should include the supplied error estimates in their usage of Argo delayed-mode salinity data. Sensor calibration drift and offset can be identified in the trend of DS over time, where DS is the difference in salinity between float-measured values and objective estimates.

Status: ai_checked · human_reviewed: false

### c27 — concept · everyday · held-out

**Question:** Why would a float report one reading that jumps far out of line with the readings just above and below it, and how do the checks decide it is wrong?

*Written from:* QC 2.1.2

- [ ] `qc:p013:s2.1.2:10:7e6108c3` · **part** · QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Introduces the Spike test: one measurement differing from its neighbours in size and gradient.
  > If a pressure value fails this test with PRES_reversal = 20 dbar, that pressure value should be flagged as bad with PRES_QC = ‘4’. For near-surface profiles, this test should be run from the deepest pressure to the shallowest pressure. For all other profiles, this test should be run from the middle of the profile to the shallowest pressure, and from the middle of the profile to the deepest pressure. The middle of the profile is the pressure at length(profile)/2. Action: If a PRES value fails this test with PRES_reversal = 20 dbar, then that PRES value should be flagged as bad data (PRES_QC = ’4’). Test 9. Spike test The difference between sequential measurements, where one measurement is significantly different from adjacent ones, is a spike in both size and gradient.
- [ ] `qc:p013:s2.1.2:11:5e78895a` · **answers** · QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: The test value and temperature thresholds by which a spike is decided.
  > This test does not consider differences in pressure, but assumes a sampling that adequately reproduces changes in temperature and salinity with pressure. The algorithm is used on vertical profiles of temperature and salinity. Test value = | V2 − (V3 + V1)/2 | − | (V3 − V1) / 2 | where V2 is the measurement being tested, and V1 and V3 are the values above and below. Temperature: The V2 value is flagged when • the test value exceeds 6.0°C for pressures less than 500 dbar, or • the test value exceeds 2.0°C for pressures greater than or equal to 500 dbar. Salinity:
- [ ] `qc:p013:s2.1.2:12:578ee91e` · **part** · QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Salinity thresholds and the action (flag 4).
  > The V2 value is flagged when • the test value exceeds 0.9 psu for pressures less than 500 dbar, or • the test value exceeds 0.3 psu for pressures greater than or equal to 500 dbar. Action: If the value V2 fails this test, it should be flagged as bad data (‘4’). If temperature and salinity values at the same pressure both fail this test, both values should be flagged as bad data (‘4’).

Status: ai_checked · human_reviewed: false

### c28 — concept · everyday · held-out

**Question:** How long do you have to wait before the expert-reviewed, corrected data appear?

*Written from:* UM 1.7; QC 3.5.8

- [ ] `um:p016:s1.7:00:50f3f840` · **answers** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: Delayed-mode core CTD data are due about 12 months after the raw data are transmitted.
  > Data from Argo floats are transmitted from the float, passed through processing and automatic quality control procedures as quickly as possible after the float begins reporting at the surface. The target is to issue the data to the GTS and Global Data Assembly Centres (GDACs) within 12 hours of surfacing, or as quickly thereafter as possible. These are called real-time data or raw data. They are denoted by DATA_MODE = 'R'. The data are also sent to the Principal Investigators, the scientists who apply additional procedures to check data quality and apply adjustments where necessary. These constitute delayed-mode data and are denoted by DATA_MODE = 'D'. For the core CTD data, the target is for the delayed-mode data to be available at the GDACs about 12 months after the raw data are transmitted.
- [ ] `um:p016:s1.7:01:d14bfe82` · **part** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: Why it takes about 12 months for CTD data.
  > For biogeochemical (BGC) data, their delayed-mode data can be available as early as 5 to 6 cycles after data transmission. The difference in timing of availability between delayed-mode CTD and BGC data are due to the difference in maturity of the sensors. CTD sensors are relatively mature sensors and their raw data are usually of good quality. Their delayed-mode assessment involves evaluation of the long-term sensor stability, which typically requires a float data record of about 12 months. On the other hand, BGC sensors are relatively new and their raw data are typically unfit for scientific usage. Therefore early adjustments (after the first 5 to 6 cycles) can increase the accuracy of the raw BGC data significantly. Re-assessment of delayed-mode BGC data is carried out when longer float data records become available.
- [ ] `qc:p060:s3.5.8:00:60e34f00` · **answers** · QC manual, p.60, section “3.5.8 Timeframe of availability for delayed-mode salinity data” · `ai_checked` · human_reviewed: false
  Why relevant: Delayed-mode salinity for a profile needs later profiles; default series of 12 months (6 before, 6 after).
  > The methods used in the Argo delayed-mode process for checking sensor drift and offset in salinity require the accumulation of a time series for reliable evaluation of the sensor trend. Timeframe for availability of delayed-mode salinity data is therefore dependent on the sensor trend. Some floats need a longer time series than others for stable calibration and evaluation. Thus delayed-mode salinity data for the most recent profile may not be available until sufficient subsequent profiles have been accumulated. The default length of time series for evaluating sensor drift is 12 months (6 months before and 6 months after the profile). This means that, in general, the timeframe of availability of drift-adjusted delayed-mode salinity data is 6+ months after a profile is sampled.

Status: ai_checked · human_reviewed: false

### c29 — concept · everyday · development

**Question:** What does a float do during one full trip from going down to coming back up?

*Written from:* UM 1.6

- [ ] `um:p015:s1.6:00:b86dd302` · **answers** · User's manual, p.15, section “1.6 Argo float cycles” · `ai_checked` · human_reviewed: false
  Why relevant: Defines a cycle: descent, ascent (or both), optional drift, surface interval and transmission.
  > A typical Argo float drifts for four years or more in the ocean. It continuously performs measurement cycles. A cycle is defined as a series of actions made by a float and includes either a descending profile or an ascending profile (or, rarely, both); it may also include immersion drift or surface drift. An Argo cycle starts with a descent toward deep water, usually from the surface. It ends after the next programmed ascent to the surface, and if begun, after the full surface interval has been completed. During the surface interval, data transmission typically occurs but it is not a requirement for a cycle to have occurred Each cycle of a float has a unique number, increased by one after each ascent to shallow water. For most floats, this will be the cycle number transmitted by the float. In some cases, this number will need to be calculated by the operator.
- [ ] `um:p015:s1.6:01:10704f83` · **part** · User's manual, p.15, section “1.6 Argo float cycles” · `ai_checked` · human_reviewed: false
  Why relevant: Profile measurements are made during ascent, occasionally descent; parking measurements.
  > Profile measurements (e.g. pressure, temperature, salinity) are performed during ascent, occasionally during descent. Subsurface measurements during parking are sometimes performed (e.g. every 12 hours).

Status: ai_checked · human_reviewed: false

### c30 — concept · everyday · held-out

**Question:** Which quality marks count as good when the whole profile is given a single grade?

*Written from:* QC 6.2; UM 3.2.2

- [ ] `qc:p110:s6.2:00:f00066c9` · **answers** · QC manual, p.110, section “6.2 Reference Table 2a: overall profile quality flags” · `ai_checked` · human_reviewed: false
  Why relevant: Flags 1, 2, 5, 8 are good data and 3, 4 bad when computing the overall profile flag.
  > This table is used for all measured parameters. This table is Reference Table 2a in the Argo User’s Manual. N is defined as the percentage of levels with good data where: • QC flag values of '1', '2', '5', '8' (only used in the S- files) are GOOD data • QC flag values of '0' (no QC), '9' (missing), ' ' (FillValue) are NOT USED in the computation • QC flag values of '3', '4' are BAD data The computation should be taken from <PARAM>_ADJUSTED_QC if available and from <PARAM>_QC otherwise. n Meaning ' ' No QC is perforrmed or no usable flag values are present A N = 100%;
- [ ] `um:p077:s3.2.2:00:76597c18` · **answers** · User's manual, p.77, section “3.2.2 Reference table 2a: overall profile quality flag https://vocab.nerc.ac.uk/collection/RP2/current” · `ai_checked` · human_reviewed: false
  Why relevant: The User's manual states the same rule for the overall profile quality flag.
  > N is defined as the percentage of levels with good data where:
  > ● QC flag values of 1, 2, 5, 8 (only used in S-files) are GOOD data ● QC flag values of 0 (no QC), 9 (missing) or “ “ (FillValue) are NOT USED in the computation ● QC flag values of 3, 4 are BAD data
  > The computation should be taken from <PARAM_ADJUSTED>_QC if available and from <PARAM>_QC otherwise.
  > n Meaning
  > “ “ No QC is performed or no usable flag values are present
  > A
  > N = 100%; All profile levels contain good data.
  > B
  > 75% <= N < 100%
  > C
  > 50% <= N < 75%
  > D

Status: ai_checked · human_reviewed: false

### Batch 3 near-misses (deliberately NOT relevant)

- [ ] **NEAR-MISS for c23** `qc:p016:s2.1.2:24:22573365` · QC manual, p.16, section “2.1.2 Quality control tests on vertical profiles”
  Why it is not relevant: Gross sensor drift test compares the deepest 100 dbar of consecutive profiles: similar idea, but not the Frozen profile test.
  > Gross sensor drift test This test is implemented to detect a sudden and significant sensor drift. For temperature and salinity, it calculates the average temperature and salinity from the deepest 100 dbar of a profile and the previous good profile. Only measurements with good QC flags are used. Action: For salinity, if the difference between the two average values is more than 0.5 psu, then all salinity values from the profile are flagged as probably bad data (‘3’). For temperature, if the difference between the two average values is more than 1°C, then all temperature values from the profile are flagged as probably bad data (‘3’). Test 17. Visual QC test This is subjective visual inspection of float measurements by an operator. To avoid delays, this test is not mandatory before real-time distribution. Test 18.

- [ ] **NEAR-MISS for c28** `qc:p060:s3.5.8:01:476ced0d` · QC manual, p.60, section “3.5.8 Timeframe of availability for delayed-mode salinity data”
  Why it is not relevant: Revisions of delayed-mode files and the DATE_UPDATE index: about updates, not about how long the wait is.
  > However, in instances of known sensor stability or known adjustment stability, the delayed-mode operator can decide how recent a profile to send out. Users should also be aware that changes may be made to delayed-mode files at any time by DACs and delayed-mode operators. For example, delayed-mode files may be revised when new CTD or float data become available after the original delayed-mode assessment and adjustment. The date of latest adjustment of a parameter can be found in SCIENTIFIC_CALIB_DATE. Anytime an Argo file is updated for any reason, the DATE_UPDATE variable will reflect the date of the update. The "profile index file" on the GDACs contains the DATE_UPDATE information (along with other information) for every file on the GDACs and can be used to monitor updates.

### Batch 3 decision

- [ ] approved as written
- [ ] approved with the corrections I have noted
- [ ] not approved


---

## Batch 4: c31 to c40 (concept questions)

### c31 — concept · everyday · held-out

**Question:** What goes wrong with the saltiness readings when a float passes through a sharp change in water temperature?

*Written from:* QC 3.5.1

- [ ] `qc:p052:s3.5.1:00:0c598dde` · **answers** · QC manual, p.52, section “3.5.1 Conductivity cell thermal inertia correction” · `ai_checked` · human_reviewed: false
  Why relevant: Thermal inertia of the conductivity cell gives salinity errors after crossing a strong temperature gradient (fresh spikes at the mixed-layer base).
  > The conductivity cell thermal inertia error is a dynamic error that is due to the CTD sampling through a temperature gradient. Salinity reported immediately after a float has crossed a strong temperature gradient can be in error, as the thermal inertia in the flow duct can alter the temperature of water entering the conductivity cell, thus inducing a conductivity error. This salinity error can exceed 0.01 (PSS-78) for strong thermal gradients, and can result in unstable fresh spikes at the base of the mixed layer. This salinity error can be corrected if the ascent rate of the float is known. A correction algorithm for Sea-Bird CTDs, based on Johnson et al. (2007), is available at http://github.com/ArgoDMQC/celltm. Please refer questions to Dr.

*Removed by the cross-check:* `qc:p052:s3.5.1:01:3a67de7f`

Status: ai_checked · human_reviewed: false

### c32 — concept · everyday · development

**Question:** What should be flagged when the water deeper down appears lighter than the water above it?

*Written from:* QC 2.1.2

- [ ] `qc:p015:s2.1.2:18:ca8a4fcb` · **answers** · QC manual, p.15, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Density inversion test: lower density at greater pressure by more than 0.03 kg m-3 flags temperature and salinity 4.
  > Test 14. Density inversion test This test compares potential density between valid measurements in a profile, in both directions, ie. from top to bottom, and from bottom to top. Values of temperature and salinity at the same pressure level Pi should be used to compute potential density ρi (or σi = ρi − 1000) kg m−3, referenced to the mid-point between Pi and the next valid pressure level. A threshold of 0.03 kg m−3 should be allowed for small density inversions. Action: From top to bottom, if the potential density calculated at the greater pressure Pi+1 is less than that calculated at the lesser pressure Pi by more than 0.03 kg m−3, both the temperature and salinity values at Pi should be flagged as bad data (‘4’).
- [ ] `qc:p015:s2.1.2:19:e5fd9963` · **part** · QC manual, p.15, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Bottom-to-top direction of the same test.
  > From bottom to top, if the potential density calculated at the lesser pressure Pi-1 is greater than that calculated at the greater pressure Pi by more than 0.03 kg m−3, both the temperature and salinity values at Pi should be flagged as bad data (‘4’). Note: Test 14 is not performed in the Baltic Sea, defined by 2 rectangular zones, lon = [9.2, 9.2, 22.5, 22.5, 9.2] and lat = [53.5, 57, 57, 53.5, 53.5]; lon = [15.5, 15.5, 31, 31, 15.5] and lat = [56.5, 66.5, 66.5, 56.5, 56.5].

Status: ai_checked · human_reviewed: false

### c33 — concept · everyday · held-out

**Question:** Can a later check make a bad-data mark less severe than an earlier check set it?

*Written from:* QC 2.1.4

- [ ] `qc:p020:s2.1.4:00:fc93a753` · **answers** · QC manual, p.20, section “2.1.4 Quality control flag application policy” · `ai_checked` · human_reviewed: false
  Why relevant: Rule (a): the flag assigned by a test cannot override a higher value from a previous test (4 cannot become 3).
  > The following are some general rules on how to apply QC flags. (a). The QC flag value assigned by a test cannot override a higher value from a previous test. Example: a QC flag ‘4’ (bad data) set by the Exclusion List Test cannot be decreased to QC flag ‘3’ (bad data that are potentially correctable) set by the Gross Salinity or Temperature Sensor Drift Test. (b). Because salinity (PSAL) is calculated from temperature (TEMP) and conductivity (CNDC), if temperature is flagged ‘4’ (or ‘3’), then salinity is flagged ‘4’ (or ‘3’). For floats where CNDC values are reported, CNDC_QC = PSAL_QC. (c).
- [ ] `qc:p109:s6.1:05:9f1c7f7c` · **answers** · QC manual, p.109, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: Flag order '4' > '3' > '5' or '8' > '2' > '1'; a 4 cannot be decreased to a 3.
  > During real-time processing, when multiple QC tests are applied to the data, the QC flag assigned by a QC test cannot override a higher order flag. For example, a QC flag '4' assigned by a QC test cannot be decreased to '3' by another QC test. The QC flag order is: '4' > '3' > '5' or '8' > '2' > '1'. (e). For error estimates of the adjusted data, please refer to the parameter's <PARAM>_ADJUSTED_ERROR in the profile files. For error estimates of the unadjusted raw data, please refer to PARAMETER_ACCURACY in the meta files, or the relevant BGCArgo DAC processing cookbooks.
- [ ] `qc:p042:s3.1:00:66e02cfa` · **answers** · QC manual, p.42, section “3.1 Editing raw QC flags in delayed-mode” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Delayed-mode flags replace real-time ones; wrongly flagged good data are set back to '1'.
  > The QC flags determined in delayed-mode should replace those determined in real-time. This is because some bad data cannot be detected by the real-time tests, and some good data can be identified wrongly as bad by the real-time tests. For vertical profile data in PARAM, where PARAM = PRES, TEMP, PSAL and CNDC, delayed-mode operators should examine them for pointwise errors (such as spikes) and flag them appropriately. If an error is identified, both PARAM_QC and PARAM_ADJUSTED_QC should record ‘4’. Conversely, if good data have been identified wrongly as bad by the real-time tests, then both PARAM_QC and PARAM_ADJUSTED_QC should record ‘1’.

Status: ai_checked · human_reviewed: false

### c34 — concept · everyday · development

**Question:** How fast is too fast for a drifting float to plausibly have moved between two fixes?

*Written from:* QC 2.1.2

- [ ] `qc:p012:s2.1.2:04:7d25c5f4` · **answers** · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Drift speed should not exceed 3 m/s.
  > Test 5. Impossible speed test Drift speeds for floats can be generated by using the positions and times of the floats when they are at the sea surface and between profiles. In all cases we would not expect the drift speed to exceed 3 ms−1. If it does, it means either the positions or times are bad data, or a float is mislabeled. Using the multiple positions that are normally available for a float while at the sea surface, it is often possible to isolate the one position or time that is in error. Action: If an acceptable position and time can be used from the available suite, then the data can be distributed on the GTS. Otherwise, the position, the time, or both, should be flagged as bad data (‘4’), and the data from the profile should be distributed on the GTS. (Note:
- [ ] `qc:p092:s4:02:49f1f949` · **answers** · QC manual, p.92, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Trajectory Impossible speed test: drift speed should not exceed 3 m/s.
  > Use can be made of any topography/bathymetry file that allows an automatic test to check if a position is located on land. We suggest the use of at least the 5-minute bathymetry file that is generally available. This is commonly called ETOPO5/TerrainBase and can be downloaded from: https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ngdc.mgg.dem:3141 Action: If a position cannot be located in an ocean, the position should be flagged as bad data (‘4’). Test 5. Impossible speed test Drift speeds for floats can be generated given the positions and times of the floats when they are at the surface and between profiles. In all cases we would not expect the drift speed to exceed 3 ms−1.

Status: ai_checked · human_reviewed: false

### c35 — concept · everyday · held-out

**Question:** What check catches a float that keeps sending back the same profile over and over?

*Written from:* QC 2.1.2

- [ ] `qc:p016:s2.1.2:25:49d29538` · **answers** · QC manual, p.16, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Frozen profile test: catches a float that repeats the same profile.
  > Frozen profile test This test is used to detect a float that reproduces the same profile (with very small deviations) repeatedly. Typically, the differences between two profiles are of the order of 0.001 psu for salinity and of the order of 0.01°C for temperature. A). Derive temperature and salinity profiles by averaging the original profiles to get mean values for each profile in 50 dbar slabs (T_prof, T_previous_prof; S_prof, S_previous_prof). This is necessary because the floats do not sample at the same level for each profile.
- [ ] `qc:p017:s2.1.2:26:9d0b89b3` · **part** · QC manual, p.17, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: How the differences between successive profiles are computed.
  > B). Obtain absolute values of the difference between the averaged temperature and salinity profiles as follows: • deltaT = abs(T_prof − T_previous_prof) • deltaS = abs(S_prof − S_previous_prof) C). Find the maximum, minimum and mean of the absolute values of the averaged differences between profiles for temperature and salinity: • mean(deltaT), max(deltaT), min(deltaT) • mean(deltaS), max(deltaS), min(deltaS) D). To fail the test, require that:
- [ ] `qc:p017:s2.1.2:27:a7714419` · **answers** · QC manual, p.17, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Thresholds below which a profile counts as frozen, and the flag given.
  > • max(deltaT) < 0.3°C • min(deltaT) < 0.001°C • mean(deltaT) < 0.02°C • max(deltaS) < 0.3 psu • min(deltaS) < 0.001 psu • mean(deltaS) < 0.004 psu Action: If a profile fails this test, all measurements from the profile are flagged as bad data (‘4’). If a float fails this test on 5 consecutive cycles, it is inserted in the exclusion list.

Status: ai_checked · human_reviewed: false

### c36 — concept · everyday · held-out

**Question:** How far above the sea surface can a pressure reading be before it is thrown out?

*Written from:* QC 2.1.2

- [ ] `qc:p012:s2.1.2:05:4cbc556b` · **answers** · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Global range test: pressure cannot be less than -5 dbar; -5 to -2.4 dbar is probably bad.
  > Floats that use the ARGOS system to obtain positions can use Test 20 in Section 4.) Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the ocean. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 psu. Action:
- [ ] `qc:p012:s2.1.2:06:3021c030` · **part** · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Action: PRES < -5 dbar gives flag 4; -5 to -2.4 dbar gives flag 3.
  > If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'. If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 psu, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified.
- [ ] `qc:p093:s4:04:abe30eeb` · **answers** · QC manual, p.93, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Trajectory Global range test limits for pressure, temperature and salinity.
  > Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the oceans. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 PSU. Action: If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'.
- [ ] `qc:p093:s4:05:1f909b15` · **answers** · QC manual, p.93, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Flags applied for the trajectory Global range test limits.
  > If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 PSU, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified. In this case, specific ranges for observations from the Mediterranean Sea and the Red Sea further restrict what are considered sensible values. The Red Sea is defined by the region 10N, 40E; 20N, 50E; 30N, 30E; 10N, 40E.

Status: ai_checked · human_reviewed: false

### c37 — concept · everyday · held-out

**Question:** Who is responsible for supplying the data and background information about a float to the data centre?

*Written from:* UM 7.5

- [ ] `um:p099:s7.5:00:c0c67a1f` · **answers** · User's manual, p.99, section “7.5 Principal Investigator (PI)” · `ai_checked` · human_reviewed: false
  Why relevant: The PI maintains the platform and sensors and provides data and auxiliary information to a DAC.
  > The Principal Investigator (PI), typically a scientist at a research institution, maintains the observing platform and the sensors that deliver the data. He or she is responsible for providing the data and all auxiliary information to a Data Assembly Center (DAC).

Status: ai_checked · human_reviewed: false

### c38 — concept · everyday · development

**Question:** How do the data files get from the national centres to the two worldwide archives?

*Written from:* UM 6.1; 7.7

- [ ] `um:p097:s6.1:00:c5d2de28` · **answers** · User's manual, p.97, section “6.1 File submission from DAC to GDACs” · `ai_checked` · human_reviewed: false
  Why relevant: Each DAC submits its new files to both the USGODAE and Coriolis GDACs.
  > Each DAC regularly submits all its new files to both USGODAE and Coriolis GDACs. On both GDACs, each DAC has an ftp account with: ● a submit directory to submit files; ● a reject directory that contains the submitted files that were rejected by GDACs files format checker. Seven types of files are accepted on GDAC: ● A float metadata file ● A float trajectory file ● A float technical data file ● A float’s cycle file ● The DAC’s geylist ● A removal file ● A compressed file containing a series of above files Each GDAC checks the file format. If agreed, the file is pushed on the GDAC ftp server or processed. Otherwise, the file is moved in the reject directory, an error message is sent to the DAC contact point.
- [ ] `um:p098:s6.3:00:e74cb77b` · **part** · User's manual, p.98, section “6.3 Compressed files data submission” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: A DAC can push a compressed batch of files to a GDAC.
  > A DAC can push to GDAC a compressed file containing a series of files. The GDAC will process all its content. This is useful to submit an important batch of files (example : delayed mode data). The compressed file is a tar-ed file or directory compressed with gzip. Compressed file naming convention XXX.tar.gz ● XXX : the compressed file name, with no specific requirement ● tar : tar suffix ● gz : gzip suffix Example: coriolis-201210-DelayedMode.tar.gz

*Removed by the cross-check:* `um:p099:s7.7:00:f2c7af0d`

Status: ai_checked · human_reviewed: false

### c39 — concept · everyday · held-out

**Question:** What naming pattern do the files on the public servers follow?

*Written from:* UM 4.1

- [ ] `um:p090:s4.1:01:5c8e46d8` · **answers** · User's manual, p.90, section “4.1 File naming convention on GDACs” · `ai_checked` · human_reviewed: false
  Why relevant: Profile files are named <R/D><FloatWmoID>_<XXX><D>.nc, with R or D for the data mode and XXX the cycle number.
  > 4.1.1 Core-Argo individual profile files The individual profile files are provided by the DACs (Data Assembly Centres). The core-Argo profile files contain the core parameters provided by a float: pressure, temperature, salinity, conductivity (PRES, TEMP, PSAL, CNDC). All additional parameters are managed in B-Argo data files (see §0). For floats that collect no more than 1 ascending and 1 descending profile per cycle the file names for individual profiles are <R/D><FloatWmoID>_<XXX><D>.nc where : ● The initial R indicates Real-Time data, the initial D indicates Delayed-Mode data ● XXX is the cycle number ● The second D indicates a descending profile (profiles without this D are collected during ascent).
- [ ] `um:p090:s4.1:02:1e965037` · **part** · User's manual, p.90, section “4.1 File naming convention on GDACs” · `ai_checked` · human_reviewed: false
  Why relevant: Cycle numbers above 999 use four digits.
  > Note on <XXX> cycle numbers greater than 999 When float reports a cycle greater than 999, the cycle number appears as 4 digits in the file name. Examples: R5902319_999.nc, R5902319_1000.nc
  > Note on <R/D> in profile file name
- [ ] `um:p090:s4.1:03:271d8c41` · **part** · User's manual, p.90, section “4.1 File naming convention on GDACs” · `ai_checked` · human_reviewed: false
  Why relevant: The R/D prefix follows DATA_MODE of the primary profile.
  > Note on <R/D> in profile file name
  > ● For core-files, the file name mode follows DATA_MODE in N_PROF = 1, which is the primary Argo CTD profile. Hence a 'R'-core file becomes a 'D'-core file only when DATA_MODE(1) = 'D'. This file naming rule ensures that the integrity of the core Argo program is not affected by various miscellaneous secondary samplings. ● For b-files and GDAC merged-files, when any DATA_MODE(N_PROF) changes to 'D', the file name mode changes to 'D'. This is because b-files and GDAC merged-files contain biogeochemical data, which can receive delayed-mode adjustments at different times.
- [ ] `um:p091:s4.1.2:00:eafaa363` · **answers** · User's manual, p.91, section “4.1.2 B-Argo data file” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: B-Argo file naming pattern.
  > 4.1.2.1 4.1.2.1 B-Argo individual profile file A B-Argo profile file contains all the parameters from a float, except the core-Argo parameters temperature, salinity, conductivity (TEMP, PSAL, CNDC). A float that performs only CTD measurements does not have B-Argo data files. File naming convention B<R/D><FloatWmoID>_<XXX><D>.nc ● B : B-Argo file prefix ● <R/D><FloatWmoID>_<XXX><D>.nc : identical to Core-Argo file naming convention Examples:
- [ ] `um:p091:s4.1.2:01:68f904ad` · **answers** · User's manual, p.91, section “4.1.2 B-Argo data file” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: B-Argo file name examples and the synthetic files.
  > BR1900045_083.nc, BR1900045_083D.nc, BD1900045_003.nc When float reports a cycle greater than 999, the cycle number appears as 4 digits in the file name. 4.1.2.2 4.1.2.2 BGC-Argo individual synthetic profile file To facilitate the use of BGC-Argo data, the GDAC merges each BGC-Argo file with its corresponding Core-Argo data file.
- [ ] `um:p091:s4.1.2:02:83025142` · **answers** · User's manual, p.91, section “4.1.2 B-Argo data file” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Synthetic profile file naming pattern.
  > The BGC-Argo synthetic profiles are documented in http://dx.doi.org/10.13155/55637 The synthetic file contains the core-Argo and BGC-Argo parameters listed on reference table 3 (https://vocab.nerc.ac.uk/collection/R03/). The intermediate parameters are ignored by the synthetic files. File naming convention S<R/D><FloatWmoID>_<XXX><D>.nc ● S: synthetic BGC-Argo file prefix ● <R/D><FloatWmoID>_<XXX><D>.nc : identical to Core-Argo file naming convention Examples:
- [ ] `um:p091:s4.1.2:03:aea6acdd` · **answers** · User's manual, p.91, section “4.1.2 B-Argo data file” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Trajectory file naming pattern.
  > SR1900045_083.nc, SR1900045_083D.nc, SD1900045_003.nc
  > 4.1.3 Argo trajectory data file The Argo trajectory files contain the core and BGC parameters provided by a float. <FloatWmoID>_<R/D>traj.nc ● R: real-time data ● D: delayed-mode data Examples 1900045_Rtraj.nc: real-time trajectory from float 1900045 1900045_Dtraj.nc: delayed-mode trajectory from float 1900045

Status: ai_checked · human_reviewed: false

### c40 — concept · everyday · held-out

**Question:** Why does a poison used to keep the sensors clean sometimes make the first few profiles read too fresh?

*Written from:* QC 6.4

- [ ] `qc:p112:s6.4:00:a59804f6` · **answers** · QC manual, p.112, section “6.4 Common instrument errors and failure modes” · `ai_checked` · human_reviewed: false
  Why relevant: TBTO leakage onto conductivity cells gives fresh salinity offsets that return to normal after the first few profiles.
  > This section describes some common instrument errors and failure modes that will cause error in float measurements. 1. TBTO leakage TBTO (tributyltinoxide) is a wide spectrum poison that is used to protect conductivity cells from biofouling. However, accidental leakage of TBTO onto the conductivity cells can occur, but it usually gets washed off within the first few profiles. This will result in fresh salinity offsets in float data that gradually return to normal. Delayed-mode analysts should pay special attention to salinity data at the beginning of the float’s life because TBTO leakage usually affects the first few CTD profiles after deployment before the contamination gets washed off. 2. Pollution/contamination events Any pollution or contamination on the conductivity cell will result in erroneously fresh salinity measurements.

*Removed by the cross-check:* `qc:p112:s6.4:01:b77fb5c7`

Status: ai_checked · human_reviewed: false

### Batch 4 near-misses (deliberately NOT relevant)

- [ ] **NEAR-MISS for c36** `qc:p013:s2.1.2:10:7e6108c3` · QC manual, p.13, section “2.1.2 Quality control tests on vertical profiles”
  Why it is not relevant: PRES_reversal of 20 dbar in the Pressure increasing test: a pressure check, but not the lower pressure limit.
  > If a pressure value fails this test with PRES_reversal = 20 dbar, that pressure value should be flagged as bad with PRES_QC = ‘4’. For near-surface profiles, this test should be run from the deepest pressure to the shallowest pressure. For all other profiles, this test should be run from the middle of the profile to the shallowest pressure, and from the middle of the profile to the deepest pressure. The middle of the profile is the pressure at length(profile)/2. Action: If a PRES value fails this test with PRES_reversal = 20 dbar, then that PRES value should be flagged as bad data (PRES_QC = ’4’). Test 9. Spike test The difference between sequential measurements, where one measurement is significantly different from adjacent ones, is a spike in both size and gradient.

- [ ] **NEAR-MISS for c40** `qc:p112:s6.4:02:028a4657` · QC manual, p.112, section “6.4 Common instrument errors and failure modes”
  Why it is not relevant: Salinity jumps from electrical malfunction: same section as TBTO leakage, different failure mode.
  > drift rates can change from slow and linear to exponential). Usually jumps in salinity measurements are an indication of electrical malfunction. If electrical complication is suspected, delayed-mode analysts should check the shape of the vertical salinity profiles for adjustability. Usually the vertical profiles after a measurement jump are wrong and so are unadjustable. 6. Low voltage at end of float life, and “Energy Flu” Some floats experience a sudden rapid decrease in available battery energy reserves. This premature exhaustion of battery, known as “Energy Flu”, usually starts about 2 years after deployment. The sharp drop in battery voltage related to “Energy Flu”, as well as the low voltage towards the end of a float’s natural life, will produce low-of-correct salinity values. Towards the end of float life, low voltage will result in large drift, followed by death.

### Batch 4 decision

- [ ] approved as written
- [ ] approved with the corrections I have noted
- [ ] not approved


---

## Batch 5: c41 to c50 (concept questions)

### c41 — concept · everyday · development

**Question:** How are the rising speeds of floats worked out for correcting the readings?

*Written from:* QC 6.8

- [ ] `qc:p118:s6.8:00:313c6b19` · **answers** · QC manual, p.118, section “6.8 How to estimate float ascent rates” · `ai_checked` · human_reviewed: false
  Why relevant: Ascent rate or elapsed time must be estimated when no timing information exists; methods per float type.
  > For various sensor response corrections (e.g. the conductivity cell thermal inertia correction), the float ascent rate, or the elapsed time at each measurement since the start of the vertical profile (elptime, in seconds), needs to be estimated for different models of floats. When timing information is available, elptime can be obtained directly, or via interpolation. When timing information is not available, elptime will need to be estimated by other means. Here are some methods to estimate elptime per float type.
  > APEX and NAVIS floats
  > Most APEX and NAVIS floats do not return timing information with their vertical profiles,
  > but those that return bin-averaged data also report the number of samples in each pressure bin.
  > These are stored as an intermediate parameter NB_SAMPLE_CTD in the core R and D files.
- [ ] `qc:p118:s6.8:01:42daafee` · **part** · QC manual, p.118, section “6.8 How to estimate float ascent rates” · `ai_checked` · human_reviewed: false
  Why relevant: Estimating elapsed time from the CTD sampling frequency and sample counts.
  > These are stored as an intermediate parameter NB_SAMPLE_CTD in the core R and D files.
  > If the CTD samples at f Hz, then elptime (in seconds), at each pressure bin k can be estimated
  > as:
  > elptimek
  > =
  > ∑./ 1
  > 2
  > !"_$%&'()_*+,! -
  > The sampling frequency of a CTD is hardcoded in the CTD firmware and is not documented anywhere. All SBE41cp CTDs sample at 1 Hz when in CP mode (f = 1 Hz). Sbe41cp with STS samples at either 1 sample per 1.1sec or 1 sample per 1.2sec (depending on hardware). Sbe41n on NAVIS floats sample at 1 Hz.
  > SOLO floats
- [ ] `qc:p118:s6.8:02:1c6963cd` · **part** · QC manual, p.118, section “6.8 How to estimate float ascent rates” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Ascent rate and timing for SOLO floats.
  > SOLO floats
  > a) SIO SOLO with Argos: The SIO SOLO pumps all oil into the external bladder at the base of the profile. Thus, the rise rate is high at the base of the profile and decreases through the thermocline and to the surface. There are no mid-depth buoyancy adjustments keeping the rise rate within a range. Timing data are not returned by the float and must be estimated by using the estimated float buoyancy and the total time that the CTD is sampling during the profile phase. Part of DMQC of the float is to estimate the primary and secondary measurement code timing. When an estimate is possible, it can be found in the Dtraj file.
- [ ] `qc:p118:s6.8:03:da497ac7` · **part** · QC manual, p.118, section “6.8 How to estimate float ascent rates” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Timing from pressure-time pairs for Iridium SOLO floats.
  > b) SIO SOLO, SOLOII with Iridium: The SIO SOLOII and MRV S2A models are similar. During profile, these floats attempt to maintain a rise rate range, adding buoyancy at the start of profile and mid-depth when the rise rate falls below a threshold value. The floats sample pressure-time pairs occasionally during the profile to estimate whether a buoyancy increase is needed. Thus, the rise rate for these floats can be a saw-tooth pattern. The pressure-time data can be found in the Rtraj and Dtraj files (identified with a MEASUREMENT_CODE of 589 or 590). Timing for individual profile levels can be interpolated from these pressure-time pairs, and difference from the start of profile (MEASUREMENT_CODE=500).
  > PROVOR floats
- [ ] `qc:p118:s6.8:04:a8eb24e7` · **part** · QC manual, p.118, section “6.8 How to estimate float ascent rates” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Where PROVOR floats store the timing used for ascent rates.
  > PROVOR floats
  > Some PROVOR floats send back sparse timing information at only a few levels of the vertical profile, and these are stored in the Rtraj and Dtraj files. Other PROVOR floats send back full timing information for all profile observations, and these are stored as an intermediate parameter MTIME. For details, please refer to "Processing BGC-Argo measurement timing information at the DAC level", http://dx.doi.org/10.13155/47998.

Status: ai_checked · human_reviewed: false

### c42 — concept · everyday · held-out

**Question:** How are readings taken close to the surface checked differently because the pump is off there?

*Written from:* QC 2.5

- [ ] `qc:p028:s2.5:03:ff6db12a` · **answers** · QC manual, p.28, section “2.5 Real-time quality control tests on near-surface data” · `ai_checked` · human_reviewed: false
  Why relevant: Test 21: unpumped salinity from the primary CTD is flagged probably bad (flow rate is wrong with the pump off).
  > Test 21. Near-surface unpumped data test While unpumped temperature data from the primary CTD are of good quality, unpumped salinity data from the primary CTD are of dubious quality because the flow rate through the conductivity cell is wrong when the pump is switched off. This test specifies that unpumped (or partially pumped) salinity data returned by the primary CTD should be flagged as “probably bad data” in real-time. Action: Unpumped (or partially pumped) salinity data returned by the primary CTD are flagged as “probably bad data” in real-time. That is, PSAL_QC = ‘3’. (a).
- [ ] `qc:p027:s2.5:00:6965e434` · **part** · QC manual, p.27, section “2.5 Real-time quality control tests on near-surface data” · `ai_checked` · human_reviewed: false
  Why relevant: The pump is normally switched off at about 5 dbar, so near-surface data are specialised.
  > The near-surface data described in this section are specialised data that are collected with vertical sampling methods that are different from the primary CTD profiles. For most profiling floats, the CTD pump is normally switched off at around 5 dbar during ascent to avoid contamination of the conductivity cell. Several float types continue to sample up to the sea surface (with the pump off, or with the pump on closer to the sea surface) or carry auxiliary modules for high-resolution near-surface sampling. These specialised near-surface data are focused on the top 5 dbar of the ocean. They may extend deeper than 5 dbar so as to overlap with the primary CTD profiles for the purpose of cross-calibration.
- [ ] `qc:p028:s2.5:04:57981cf0` · **part** · QC manual, p.28, section “2.5 Real-time quality control tests on near-surface data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: How unpumped data are identified in bin-averaged PROVOR/ARVOR floats.
  > PROVOR/ARVOR (bin-averaged data) Data returned by some PROVOR/ARVOR floats are bin-averaged and are not separated into pumped and unpumped types. This separation is done during data processing at the DACs by checking when the CTD pump is switched off. In addition, for some older versions of PROVOR/ARVOR floats, some bin-averaged data can contain a mixture of pumped and unpumped measurements if the pump cut-off pressure falls in the middle of the bin. Please refer to the document “Argo DAC profile cookbook” on how to identify unpumped or partially pumped near-surface data from PROVOR/ARVOR floats. (b).
- [ ] `qc:p028:s2.5:05:8bcbfe29` · **part** · QC manual, p.28, section “2.5 Real-time quality control tests on near-surface data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: How unpumped data are identified in spot-sampled PROVOR/ARVOR and NOVA floats.
  > PROVOR/ARVOR (spot-sampled data) Some PROVOR/ARVOR floats use the primary CTD to measure spot-sampled near-surface data in the umpumped mode. Spot-sampled near-surface data are identified as unpumped when PRES<=Pcutoff, where Pcutoff is the pressure at which the CTD pump is switched off. (c). NOVA Some NOVA floats collect near-surface data by using the primary CTD in the unpumped mode, with the CTD pump switched off at 4 dbar. Near-surface data from NOVA floats are bin-averaged and are identified as unpumped when PRES <= 4 dbar. (d).

*Removed by the cross-check:* `qc:p029:s2.5:07:fb89c892`

Status: ai_checked · human_reviewed: false

### c43 — concept · everyday · held-out

**Question:** What should a reviewer do when a drift in saltiness is too small for the reference data to resolve?

*Written from:* QC 3.5.4

- [ ] `qc:p054:s3.5.4:00:219bb9de` · **answers** · QC manual, p.54, section “3.5.4 When to adjust float salinity for sensor drift and offset” · `ai_checked` · human_reviewed: false
  Why relevant: If the drift does not exceed the 0.01 uncertainty throughout the float's life, it is recommended not to adjust.
  > If the delayed-mode operator determines that salinity sensor drift and/or offset has occurred, then DS should be used to adjust float salinity, starting from when DS = 0 (or from cycle 0 for offsets), so as to model the continous nature of sensor drift. In general, the CTD_for_DMQC reference data can resolve sensor drift above background variability to 2000 dbar when the magnitude of sensor drift eventually exceeds 0.01 at some time in the float's life. For these general cases, if the sensor drift does not exceed the 0.01 uncertainty throughout the float's life, then it is recommended to not adjust float salinity. Please note that there are special cases where this uncertainty can be reduced; for example:
- [ ] `qc:p054:s3.5.4:01:630fccfe` · **part** · QC manual, p.54, section “3.5.4 When to adjust float salinity for sensor drift and offset” · `ai_checked` · human_reviewed: false
  Why relevant: Special cases with reduced uncertainty where adjusting smaller drifts may be considered.
  > if there are nearby high-quality contemporaneous CTD casts that can be used to check float salinity, or if the float is in an area of the world's oceans with very little T-S variability. For these special cases with reduced uncertainty, the decision to apply salinity adjustment can be refined and the delayed-mode operator may consider adjusting for salinity sensor drift of magnitude < 0.01. More examples on how to treat salinity sensor drift in delayed-mode can be found in Section 3.6. Additional resources can be found in "DMQC Cookbook for core Argo parameters" (http://doi.org/10.13155/78994).
- [ ] `qc:p059:sfig59:01:1ef87dcb` · **answers** · QC manual, p.59, section “3.5.7 Summary flowchart of salinity delayed-mode procedures” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Drift below the uncertainty: no adjustment, with the error and flags to record.
  > no sensor error has been detected, or sensor drift and/or offset is not significant (less than max of 2 x statistical uncertainty and instrument accuracy): no adjustment needed; PSAL_ADJUSTED = PSAL (original value), PSAL_ADJUSTED_ERROR = max of the adjustment error term and 0.01, or uncertainty provided by the PI, PSAL_ADJUSTED_QC = 1, 2 or 3. Outcome B: sensor drift and/or offset has been detected and is significant (greater than max of 2 x statistical uncertainty and instrument accuracy): apply adjustment, or declare unadjustable. If adjusted:

Status: ai_checked · human_reviewed: false

### c44 — concept · everyday · held-out

**Question:** Which profiles are good enough to be kept in the collection used to check other floats?

*Written from:* QC 6.5; 6.6

- [ ] `qc:p115:s6.5:00:e3ec5c55` · **answers** · QC manual, p.115, section “6.5 Criteria for CTD profiles to be retained in the reference database” · `ai_checked` · human_reviewed: false
  Why relevant: Criteria for CTD profiles kept in the CTD_for_DMQC reference database.
  > The following criteria are used to select CTD data to be included in the reference database CTD_for_DMQC, which is used in Argo delayed-mode qc for salinity. 1). For data from the Ocean Climate Library (WOD), use only data that have passed all NODC quality control tests for observed level data. For data from other sources, they are put through a Coriolis quality control. 2). Use all country codes. 3). Use only profiles that sampled deeper than 900 dbar, except for the Mediterranean Sea, where all profiles are kept even if they are shallower than 900 dbar. 4). Weed out all data points outside these ranges:
- [ ] `qc:p115:s6.5:01:0d83ade5` · **part** · QC manual, p.115, section “6.5 Criteria for CTD profiles to be retained in the reference database” · `ai_checked` · human_reviewed: false
  Why relevant: Further CTD criteria (value ranges, duplicates, residual analysis).
  > 24 < S < 41, 0.01 < P < 9999, 0°C < T < 40°C, except for WMO boxes with latitudes north of 60°N or south of 50°S, where –2.5°C < T < 40°C. 5). For WMO boxes that contain more than 10,000 profiles, only select profiles that are post1995. 6). Eliminate nearby duplicates. 7). Do objective residual analysis using previously qc’d reference data to identify anomalies. Then do visual inspection of anomalies. An additional visual quality control step is done on sets of profiles.
- [ ] `qc:p116:s6.6:00:515b7bc3` · **answers** · QC manual, p.116, section “6.6 Criteria for Argo profiles to be retained in the reference database” · `ai_checked` · human_reviewed: false
  Why relevant: Criteria for Argo profiles kept in the Argo_for_DMQC database (D-files only, no descent profiles...).
  > The following criteria are used to select Argo data to be included in the reference database Argo_for_DMQC, which is used in Argo delayed-mode qc for salinity. 1). No real-time data. Profiles must be from D-files. 2). Exclude all profiles that sample on descent. 3). Exclude floats that fail within 1 year of deployment. 4). No profiles within 12 months of end of record (death). 5). No profiles that have salinity drift adjustment (∆S > .001 in bottom data to distinguish from thermal lag adjustment at shallower levels). 6). Profiles must contain data deeper than 800 dbar. 7).
- [ ] `qc:p116:s6.6:01:7bc93456` · **part** · QC manual, p.116, section “6.6 Criteria for Argo profiles to be retained in the reference database” · `ai_checked` · human_reviewed: false
  Why relevant: Remaining Argo criteria (90% good salinity, no profiles near deployment or drift onset).
  > Profiles must contain 90% good salinity values (PRES_ADJUSTED_QC = ‘1’, TEMP_ADJUSTED_QC = ‘1’, PSAL_ADJUSTED_QC = ‘1’). 8). No profiles within 2 months of deployment (due to the propensity of some floats to acquire TBTO contamination). 9). No profiles within 12 months of the onset of salinity drift (∆S > .001 in bottom data). 10). No profiles whose bottom data have PSAL_ADJUSTED_ERROR > 0.015.
- [ ] `qc:p056:s3.5.6:01:5d1f5e57` · **part** · QC manual, p.56, section “3.5.6 Assigning adjusted salinity, error estimates, and QC flags” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Which salinity data go into the Argo reference database.
  > Note that a subset of these good salinity data is selected for inclusion in an Argo-based reference database. In cases where a float is considered to need no salinity adjustment in delayed-mode, but that the data may not be suitable for use as reference because uncertainty is high, PSAL_ADJUSTED_ERROR should increase to > 0.015. Please refer to Section 6.6 for the list of selection criteria used in compiling the Argo reference database.

Status: ai_checked · human_reviewed: false

### c45 — concept · everyday · held-out

**Question:** What do reviewers do with a bad point they spot by eye on a plot of a profile?

*Written from:* QC 3.5.2; 3.1

- [ ] `qc:p052:s3.5.2:00:79c48cd0` · **answers** · QC manual, p.52, section “3.5.2 Despiking the salinity profile” · `ai_checked` · human_reviewed: false
  Why relevant: Inspect profiles visually for spikes; flag them PSAL_QC and PSAL_ADJUSTED_QC = '4'.
  > Each salinity profile should be inspected visually for pointwise errors, such as spikes and other random irregularities. These pointwise errors are bad data points that are not adjustable in delayed-mode, and should be flagged with PSAL_ADJUSTED_QC = '4' and PSAL_QC = '4'. Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, <PARAM>_ADJUSTED = FillValue and <PARAM>_ADJUSTED_ERROR = FillValue.
- [ ] `qc:p042:s3.1:00:66e02cfa` · **answers** · QC manual, p.42, section “3.1 Editing raw QC flags in delayed-mode” · `ai_checked` · human_reviewed: false
  Why relevant: Delayed-mode operators examine profiles for pointwise errors and set PARAM_QC and PARAM_ADJUSTED_QC to '4'.
  > The QC flags determined in delayed-mode should replace those determined in real-time. This is because some bad data cannot be detected by the real-time tests, and some good data can be identified wrongly as bad by the real-time tests. For vertical profile data in PARAM, where PARAM = PRES, TEMP, PSAL and CNDC, delayed-mode operators should examine them for pointwise errors (such as spikes) and flag them appropriately. If an error is identified, both PARAM_QC and PARAM_ADJUSTED_QC should record ‘4’. Conversely, if good data have been identified wrongly as bad by the real-time tests, then both PARAM_QC and PARAM_ADJUSTED_QC should record ‘1’.
- [ ] `qc:p042:s3.3:00:97ed5257` · **answers** · QC manual, p.42, section “3.3 Delayed-mode procedures for pressure” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Bad points found by eye are flagged '4'.
  > Delayed-mode QC for pressure is done by visual assessment of vertical profile plots of TEMP vs. PRES, and PSAL vs. PRES. This assessment should be done in relation to measurements from the same float, as well as in relation to nearby floats and historical data. The assessment should aim to identify: (a) erroneous data points that cannot be detected by the real-time qc tests, and (b) vertical profiles that have the wrong shape, which could indicate erroneous pressure measurements. Bad data points identified by visual inspection in delayed-mode are recorded with PRES_ADJUSTED_QC = ‘4’ and PRES_QC = '4'. For these bad data points, TEMP_QC, TEMP_ADJUSTED_QC, PSAL_QC, PSAL_ADJUSTED_QC should also be set to ‘4’.
- [ ] `qc:p042:s3.3:01:94c5740a` · **part** · QC manual, p.42, section “3.3 Delayed-mode procedures for pressure” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Adjusted value and error are then FillValue.
  > Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, both <PARAM>_ADJUSTED and <PARAM>_ADJUSTED_ERROR should be set to FillValue.
- [ ] `qc:p051:s3.4:00:56739028` · **answers** · QC manual, p.51, section “3.4 Delayed-mode procedures for temperature” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Temperature points found by eye are flagged '4'.
  > Delayed-mode QC for temperature is done by visual assessment of vertical profile plots of TEMP vs. PRES, and PSAL vs. TEMP. This assessment should be done in relation to measurements from the same float, as well as in relation to nearby floats and historical data. The assessment should aim to identify: (a) erroneous data points that cannot be detected by the real-time qc tests, and (b) vertical profiles that have the wrong shape. Bad data points identified by visual inspection in delayed-mode are recorded with TEMP_ADJUSTED_QC = ‘4’ and TEMP_QC = '4'. Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, <PARAM>_ADJUSTED = FillValue and <PARAM>_ADJUSTED_ERROR = FillValue.
- [ ] `qc:p059:sfig59:00:911688e0` · **part** · QC manual, p.59, section “3.5.7 Summary flowchart of salinity delayed-mode procedures” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Salinity flowchart: manually found anomalies are removed and flagged 4.
  > Flowchart: Argo salinity sensor drift and offset QC procedures. Step 1: manual evaluation to detect anomalies on the relative profile, such as spikes, that are not detected in RT; remove anomalies that may skew the drift/offset correction. Anomalous data: do not use in least squares fit; set PSAL_ADJUSTED = FillValue, PSAL_ADJUSTED_ERROR = FillValue, PSAL_ADJUSTED_QC = 4. Other data: use in least squares fit. Next: use accepted methods and a reference database, split the series and select an appropriate length for the sliding window, to calculate recommended salinity adjustments. Next: PI evaluation: consider long time series and other supporting information to determine whether sensor malfunction has happened. Outcome A:

Status: ai_checked · human_reviewed: false

### c46 — concept · everyday · held-out

**Question:** How should the software and reference data used for a correction be written down in the file?

*Written from:* UM 5.1

- [ ] `um:p093:s5.1:00:0c480572` · **answers** · User's manual, p.93, section “5.1 Recording information about the Delayed Mode QC process” · `ai_checked` · human_reviewed: false
  Why relevant: HISTORY_SOFTWARE, HISTORY_SOFTWARE_RELEASE and HISTORY_REFERENCE record the software, its version and the reference database.
  > The process of carrying out delayed mode QC may result in adjustments being made to observed variables. The table below shows how to record that the delayed mode QC has been done. Note that the fields HISTORY_SOFTWARE, HISTORY_SOFTWARE_RELEASE and HISTORY_REFERENCE are used together to document the name and version of software used to carry out the delayed QC, and the reference database used in the process. The contents of these three fields are defined locally by the person carrying out the QC.
  > Example: History entry to record that delayed mode QC has been carried out
  > Field HISTORY_INSTITUTION HISTORY_STEP HISTORY_SOFTWARE HISTORY_SOFTWARE_RELEASE HISTORY_REFERENCE HISTORY_DATE HISTORY_ACTION HISTORY_PARAMETER HISTORY_START_PRES HISTORY_STOP_PRES HISTORY_PREVIOUS_VALUE HISTORY_QCTEST
- [ ] `qc:p072:s3.7.4:00:540cf60e` · **answers** · QC manual, p.72, section “3.7.4 HISTORY section” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: HISTORY example recording the delayed-mode software.
  > A history record should be appended to the HISTORY section of a D file to indicate that the file has been through the delayed-mode process. Please refer to the Argo User’s Manual (§5 “Using the History section of the Argo netCDF Structure”) on usage of the History section. An example to record the completion of delayed-mode QC is here.
  > HISTORY_INSTITUTION(N_HISTORY, N_PROF, STRING4) "UW "
  > HISTORY_STEP(N_HISTORY, N_PROF, STRING4)
  > "ARSQ"
  > HISTORY_SOFTWARE(N_HISTORY, N_PROF, STRING4)
  > "UWQC" (locally defined char string)
  > HISTORY_SOFTWARE_RELEASE(N_HISTORY, N_PROF, STRING4) "V1.0" (locally defined char string)
- [ ] `qc:p072:s3.7.4:01:8709e2e2` · **answers** · QC manual, p.72, section “3.7.4 HISTORY section” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: HISTORY example recording the software release and reference database.
  > HISTORY_SOFTWARE_RELEASE(N_HISTORY, N_PROF, STRING4) "V1.0" (locally defined char string)
  > HISTORY_REFERENCE(N_HISTORY, N_PROF, STRING64) "CTD & Argo " (locally defined char string)
  > HISTORY_DATE(N_HISTORY, N_PROF, DATE_TIME)
  > "20200910155005"
  > HISTORY_ACTION(N_HISTORY, N_PROF, STRING4)
  > "IP "
- [ ] `um:p027:s2.2.6:13:7b93b051` · **answers** · User's manual, p.27, section “2.2.6 Calibration information for each profile” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Field definitions for software release and reference database.
  > This name is institution dependent. Example : «1.0» Code of the reference database used for quality control in conjunction with the software. This code is institution dependent. Example : WOD2001 Date of the action. Example : 20011217160057 Name of the action. The action codes are described in reference table 7 (https://vocab.nerc.ac.uk/collection/R07/). Example : QCF$ for QC failed Name of the parameter on which the action is performed. The parameters are described in reference table 3 (https://vocab.nerc.ac.uk/collection/R03/). Example : PSAL Start pressure the action is applied to. Example : 1500.0 Stop pressure the action is applied to.
- [ ] `um:p093:s5.1:01:3dc1a064` · **part** · User's manual, p.93, section “5.1 Recording information about the Delayed Mode QC process” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Example row of delayed-mode history values.
  > Example CI ARSQ WJO 1 WOD2001 2003080500000 0 IP FillValue FillValue FillValue FillValue FillValue
- [ ] `um:p093:s5.1:02:fa7ad367` · **answers** · User's manual, p.93, section “5.1 Recording information about the Delayed Mode QC process” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Explains the software, version and reference database entries.
  > Explanation Selected from the list in reference table 4 (https://vocab.nerc.ac.uk/collection/R04/) Selected from the list in reference table 12 (https://vocab.nerc.ac.uk/collection/R12/). This is a locally defined name for the delayed mode QC process employed. This is a locally defined indicator that identifies what version of the QC software is being used. This is a locally defined name for the reference database used for the delayed mode QC process. The year, month, day, hour, minute, second that the process ran Selected from the list in reference table 7 (https://vocab.nerc.ac.uk/collection/R07/).

Status: ai_checked · human_reviewed: false

### c47 — concept · everyday · development

**Question:** What does it mean to calibrate a measured quantity?

*Written from:* UM 7.4

- [ ] `um:p099:s7.4:00:e12444d4` · **answers** · User's manual, p.99, section “7.4 Calibration of the parameter measured by the sensor” · `ai_checked` · human_reviewed: false
  Why relevant: Calibration: verification of an operational measurement against independent measurements to derive a corrected value.
  > Verification of any operation measurement against independent measurements to derive a corrected value or a new parameter.
- [ ] `um:p025:s2.2.6:00:5c12ece7` · **part** · User's manual, p.25, section “2.2.6 Calibration information for each profile” · `ai_checked` · human_reviewed: false
  Why relevant: Calibrations are applied to parameters to create adjusted parameters.
  > Calibrations are applied to parameters to create adjusted parameters. Different calibration methods will be used by groups processing Argo data. When a method is applied, its description is stored in the following fields.
  > This section contains calibration information for each parameter of each profile.
  > Each item of this section has a N_PROF (number of profiles), N_CALIB (number of calibrations), N_PARAM (number of parameters) dimension.
  > If no calibration is available, N_CALIB is set to 1, PARAMETER is filled with the list of parameter names, and all values of the calibration section are set to fill values.
  > Name PARAMETER SCIENTIFIC_CALIB_EQUATION

Status: ai_checked · human_reviewed: false

### c48 — concept · everyday · development

**Question:** For how long does one of these instruments typically keep drifting and measuring in the ocean?

*Written from:* UM 1.6

- [ ] `um:p015:s1.6:00:b86dd302` · **answers** · User's manual, p.15, section “1.6 Argo float cycles” · `ai_checked` · human_reviewed: false
  Why relevant: A typical Argo float drifts for four years or more in the ocean.
  > A typical Argo float drifts for four years or more in the ocean. It continuously performs measurement cycles. A cycle is defined as a series of actions made by a float and includes either a descending profile or an ascending profile (or, rarely, both); it may also include immersion drift or surface drift. An Argo cycle starts with a descent toward deep water, usually from the surface. It ends after the next programmed ascent to the surface, and if begun, after the full surface interval has been completed. During the surface interval, data transmission typically occurs but it is not a requirement for a cycle to have occurred Each cycle of a float has a unique number, increased by one after each ascent to shallow water. For most floats, this will be the cycle number transmitted by the float. In some cases, this number will need to be calculated by the operator.
- [ ] `um:p016:s1.6:02:3d28d88a` · **answers** · User's manual, p.16, section “1.6 Argo float cycles” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: A typical float cycles for 3 years or more.
  > A typical Argo float cycle during 3 years or more in the ocean. A more detailed cycle description is available in reference table 15 (https://vocab.nerc.ac.uk/collection/R15/), chapter §3.15. Cycle naming convention Float cycle numbers usually start at 1. The next cycles are increasing numbers (e.g. 2, 3,…N). If the float reports cycle number, this is what should be used in all Argo files. Very conveniently some floats transmit their configuration during the transmissions before they descend for profile 1. Cycle 0 contains the first surface drift with technical data transmission or configuration information. This data is reported in the technical data files. Cycle 0 may contain subsurface measurements if a descending/ascending profile is performed before any data transmission.

Status: ai_checked · human_reviewed: false

### c49 — concept · everyday · held-out

**Question:** How is it recorded when a check or a person changes a stored value?

*Written from:* UM 5.4

- [ ] `um:p095:s5.4:00:121e7097` · **answers** · User's manual, p.95, section “5.4 Recording changes in values” · `ai_checked` · human_reviewed: false
  Why relevant: When values change (for example a recomputed position) the change is recorded in the history section.
  > The PIs have the final word on the content of the data files in the Argo data system. In comparing their data to others there may arise occasions when changes may be required in the data.
  > We will use the example of recomputation of where the float first surfaced as an example. This computation process can be carried out once all of the messages from a float have been received. Not all real-time processing centres make this computation, but it can be made later on and added to the delayed mode data. If this is the case, we would insert the new position of the profile into the latitude and longitude fields in the profile and we would record the previous values in two history entries. Recording these allows us to return to the original value if we have made an error in the newly computed position. The two history entries would look as follows.
  > Example: Changed latitude
- [ ] `um:p096:s5.4:03:3252a1f9` · **part** · User's manual, p.96, section “5.4 Recording changes in values” · `ai_checked` · human_reviewed: false
  Why relevant: Notes: set POSITION_QC to 5 and record the previous value in the history entries.
  > HISTORY_QCTEST
  > FillValue
  > This field does not apply
  > Notes 1. Be sure that the new value is recorded in the latitude and longitude of the profile section. 2. Be sure that the POSITION_QC flag is set to “5” to indicate to a user that the value now in the position has been changed from the original one that was there. 3. Be sure to record the previous value in history entries.
  > It is also sometimes desirable to record changes in quality flags that may arise from reprocessing data through some QC procedures. In this example, assume that whereas prior to the analysis, all temperature values from 75 to 105 dbar were considered correct, after the analysis, they are considered wrong. The history entry to record this would look as follows.
  > Example: Changed flags
- [ ] `um:p027:s2.2.6:14:f650471a` · **answers** · User's manual, p.27, section “2.2.6 Calibration information for each profile” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Defines the previous-value and QC test history fields.
  > This should be greater than or equal to START_PRES. Example : 1757.0 Parameter or flag of the previous value before action. Example : 2 (probably good) for a flag that was changed to 1 (good) This field records the tests performed when ACTION is set to QCP$ (QC performed), the test failed when ACTION is set to QCF$ (QC failed). The QCTEST codes are described in reference table 11 (https://vocab.nerc.ac.uk/collection/R11/). Example : 0A (in hexadecimal form)
- [ ] `um:p095:s5.4:01:f606cdcb` · **answers** · User's manual, p.95, section “5.4 Recording changes in values” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Example of recording a changed latitude.
  > Example: Changed latitude
  > Field HISTORY_INSTITUTION HISTORY_STEP HISTORY_SOFTWARE HISTORY_SOFTWARE_RELEASE HISTORY_REFERENCE HISTORY_DATE HISTORY_ACTION HISTORY_PARAMETER HISTORY_START_PRES HISTORY_STOP_PRES HISTORY_PREVIOUS_VALUE
  > Example CI
  > Explanation Selected from the list in reference table 4 (https://vocab.nerc.ac.uk/collection/R04/).
  > ARGQ FillValue FillValue FillValue 2003080500000 0 CV LAT$ FillValue FillValue 23.456
- [ ] `um:p095:s5.4:02:81cb5fa9` · **part** · User's manual, p.95, section “5.4 Recording changes in values” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Explains the entries of the changed-latitude example.
  > Selected from the list in reference table 12 (https://vocab.nerc.ac.uk/collection/R12/). This field does not apply This field does not apply This field does not apply The year, month, day, hour, minute, second that the process ran Selected from the list in reference table 7 (https://vocab.nerc.ac.uk/collection/R07/). A new entry for reference table 3 (https://vocab.nerc.ac.uk/collection/R03/) created by institution CI to indicate changes have been made in the latitude. This field does not apply This field does not apply This is the value of the latitude before the change was made.
  > HISTORY_QCTEST
  > FillValue
  > This field does not apply
- [ ] `um:p096:s5.4:04:f3575352` · **answers** · User's manual, p.96, section “5.4 Recording changes in values” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Example of recording changed flags.
  > Example: Changed flags
  > Field HISTORY_INSTITUTION HISTORY_STEP HISTORY_SOFTWARE HISTORY_SOFTWARE_RELEASE HISTORY_REFERENCE HISTORY_DATE HISTORY_ACTION HISTORY_PARAMETER HISTORY_START_PRES HISTORY_STOP_PRES HISTORY_PREVIOUS_VALUE HISTORY_QCTEST
  > Example CI
  > Explanation Selected from the list in reference table 4 (https://vocab.nerc.ac.uk/collection/R04/).
  > ARGQ FillValue FillValue FillValue 2003080500000 0 CF TEMP 75 105 1 FillValue
- [ ] `um:p096:s5.4:05:d5c188a8` · **part** · User's manual, p.96, section “5.4 Recording changes in values” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Explains the entries of the changed-flags example.
  > Selected from the list in reference table 12 (https://vocab.nerc.ac.uk/collection/R12/). This field does not apply This field does not apply This field does not apply The year, month, day, hour, minute, second that the process ran Selected from the list in reference table 7 (https://vocab.nerc.ac.uk/collection/R07/). Selected from the list in reference table 3 (https://vocab.nerc.ac.uk/collection/R03/). Shallowest pressure of action. Deepest pressure of action. This is the value of the quality flag on temperature readings before the change was made. This field does not apply

Status: ai_checked · human_reviewed: false

### c50 — concept · everyday · development

**Question:** Where can I find the programs the community uses to check data quality?

*Written from:* QC 6.10

- [ ] `qc:p120:s6.10:00:34c37ea0` · **answers** · QC manual, p.120, section “6.10 Argo QC tools on Github” · `ai_checked` · human_reviewed: false
  Why relevant: Lists publicly available Argo QC software on Github (for example matlab_MEDD).
  > Many Argo QC softwares are publicly available on Github. Here is a list of Argo QC and QC-related repositories on Github. github.com/ArgoRTQC matlab_MEDD Matlab codes for implementing the MEDD test. The MEDD test is a spike detection test that aims to detect simple spikes and vertically short burst of spiky points. MEDD stands for MEDian with a Distance. Please send questions to Delphine Dobler (delphine.dobler@euroargo.eu). github.com/ArgoDMQC matlab_owc Matlab codes for implementing the OWC float salinity calibration system.
- [ ] `qc:p120:s6.10:01:e496107c` · **part** · QC manual, p.120, section “6.10 Argo QC tools on Github” · `ai_checked` · human_reviewed: false
  Why relevant: More repositories (OWC output GUI, celltm) with contacts.
  > Please send questions to Cecile Cabanes (cecile.cabanes@ifremer.fr) and Annie Wong (apsw.uw@gmail.com). PMEL_gui A Matlab GUI developed by PMEL for checking OWC output. Please send questions to John Lyman (john.lyman@noaa.gov). celltm Matlab code for correcting the conductivity cell thermal mass error in SBE CTDs. Please send questions to Gregory C. Johnson (gregory.c.johnson@noaa.gov) or John Lyman (john.lyman@noaa.gov). Deep_Argo_DMTools Codes to post-process salinity data from Deep CTDs. DM_CPcor contains Matlab code for estimating optimal CPcor values for SBE CTDs used in Deep-Argo;
- [ ] `qc:p120:s6.10:02:80fa7941` · **answers** · QC manual, p.120, section “6.10 Argo QC tools on Github” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Lists further community QC tools on GitHub.
  > please send questions to Cecile Cabanes (cecile.cabanes@ifremer.fr). Deep_CTD_selection contains Matlab code that can be swapped into OWC to select only reference CTD deeper than a set of pressure levels; please send questions to John Lyman (john.lyman@noaa.gov). RBRargo_DMQC Codes to post-process salinity data from RBR CTDs. Please send questions to Mathieu Dever (mathieu.dever@rbr-global.com). github.com/euroargodev dm_floats Matlab tools for preparing OWC input files and write netCDF Argo D-files. Please send questions to Cecile Cabanes (cecile.cabanes@ifremer.fr).

Status: ai_checked · human_reviewed: false

### Batch 5 near-misses (deliberately NOT relevant)

- [ ] **NEAR-MISS for c42** `qc:p028:s2.5:06:e7c6baf8` · QC manual, p.28, section “2.5 Real-time quality control tests on near-surface data”
  Why it is not relevant: States that Test 21 does not apply to APEX floats: mentions the unpumped test but says nothing about how data are checked.
  > APEX Test 21 does not apply to near-surface data returned by APEX floats because APEX (ARGOS) floats with the NST firmware do not report unpumped salinity from the primary CTD. APEX (Iridium) floats equipped with the STS module return unpumped salinity from the auxiliary module. The STS module is designed to measure salinity in a free-flushing mode and so is different from the primary CTD.

- [ ] **NEAR-MISS for c43** `qc:p053:s3.5.3:04:14874546` · QC manual, p.53, section “3.5.3 Evaluating salinity sensor drift and offset”
  Why it is not relevant: Methods need an adequate reference database: about evaluating drift, not about when drift is too small.
  > These methods require an adequate reference database and an appropriate choice of spatial and temporal decorrelation scales, as well as input of good/adjusted float pressure, temperature, position, and date of sampling. Therefore, delayed-mode operators should first check the reference database for adequacy and determine a set of appropriate spatial and temporal scales before using these methods. Delayed-mode operators should also ensure that other float measurements (PRES, TEMP, LATITUDE, LONGITUDE, JULD) are accurate or adjusted before they input them into these tools for estimating reference salinity. In particular, the input salinity profile should be free of spikes and other random irregularities that can skew the least squares fit in these methods. The outputs of these methods are a set of float salinity time series on isotherms and a set of estimated reference salinity.

### Batch 5 decision

- [ ] approved as written
- [ ] approved with the corrections I have noted
- [ ] not approved


---

## Batch 6: m01 to m10 (concept parts of mixed questions)

### m01 — mixed · exact · development

**Question:** What does DATA_MODE = 'D' mean, and how many profiles in the dataset are in that mode?

*Data part (not labelled here, computed from the raw data):* `1599`

*Written from:* UM 1.7

- [ ] `um:p016:s1.7:00:50f3f840` · **answers** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: DATA_MODE = 'D' denotes delayed-mode data checked and adjusted by the PIs.
  > Data from Argo floats are transmitted from the float, passed through processing and automatic quality control procedures as quickly as possible after the float begins reporting at the surface. The target is to issue the data to the GTS and Global Data Assembly Centres (GDACs) within 12 hours of surfacing, or as quickly thereafter as possible. These are called real-time data or raw data. They are denoted by DATA_MODE = 'R'. The data are also sent to the Principal Investigators, the scientists who apply additional procedures to check data quality and apply adjustments where necessary. These constitute delayed-mode data and are denoted by DATA_MODE = 'D'. For the core CTD data, the target is for the delayed-mode data to be available at the GDACs about 12 months after the raw data are transmitted.
- [ ] `qc:p009:s1:00:9432c2de` · **part** · QC manual, p.9, section “1 Introduction” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Delayed mode is evaluation and adjustment of the data by experts.
  > A Conductivity-Temperature-Depth (CTD) device measures temperature and salinity versus pressure. Trajectory data involve positions and time. This document is the Argo Quality Control Manual for CTD and Trajectory data. It describes two levels of quality control and adjustment procedures: • The first level is the real-time system that performs a set of automatic checks and adjustments. • The second level is the delayed-mode system that consists of evaluation and adjustment of the data by experts. These quality control and adjustment procedures are applied to the Argo parameters <PARAM> = JULD, LATITUDE, LONGITUDE, PRES, TEMP, PSAL. For biogeochemical parameters, please refer to "Argo Quality Control Manual for Biogeochemical Data", http://dx.doi.org/10.13155/40879.
- [ ] `qc:p009:s1:01:18d2ace9` · **answers** · QC manual, p.9, section “1 Introduction” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Defines 'D' as evaluated or adjusted in delayed mode.
  > In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED. The variable <PARAM> stores the raw data telemetered directly from the float, without any post-deployment adjustment. The variable <PARAM>_ADJUSTED stores the data that have been evaluated/adjusted, either in real-time (DATA_MODE = 'A') or in delayed-mode (DATA_MODE = 'D'). When DATA_MODE = 'R', it means no evaluated/adjusted value is available. Each of these variables has an associated quality control flag, _QC. In addition, when available, <PARAM>_ADJUSTED_ERROR provides the uncertainty of the evaluated/adjusted values. Users are advised that the raw data can contain instrument errors.
- [ ] `um:p020:s2.2.2:14:900cbd05` · **answers** · User's manual, p.20, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Field definition: D means delayed mode data.
  > Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D : delayed mode data A : real time data with adjusted values Type of float listed in reference table 23 (https://vocab.nerc.ac.uk/collection/R23/). Example: SOLO, APEX, PROVOR, ARVOR, NINJA Serial number of the float. Example 1679
  > FIRMWARE_VERSION WMO_INST_TYPE JULD JULD_QC JULD_LOCATION LATITUDE LONGITUDE POSITION_QC POSITIONING_SYSTEM

Status: ai_checked · human_reviewed: false

### m02 — mixed · everyday · development

**Question:** Which profiles have been through expert review and correction, and how many profiles in this dataset are like that?

*Data part (not labelled here, computed from the raw data):* `1599`

*Written from:* UM 1.7

- [ ] `um:p016:s1.7:00:50f3f840` · **answers** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: Expert-reviewed and corrected data are the delayed-mode data, DATA_MODE = 'D'.
  (chunk text shown above, under m01)
- [ ] `qc:p009:s1:00:9432c2de` · **part** · QC manual, p.9, section “1 Introduction” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Delayed mode is evaluation and adjustment of the data by experts.
  (chunk text shown above, under m01)
- [ ] `qc:p009:s1:01:18d2ace9` · **answers** · QC manual, p.9, section “1 Introduction” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Defines 'D' as evaluated or adjusted in delayed mode.
  (chunk text shown above, under m01)
- [ ] `um:p020:s2.2.2:14:900cbd05` · **answers** · User's manual, p.20, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Field definition: D means delayed mode data.
  (chunk text shown above, under m01)

Status: ai_checked · human_reviewed: false

### m03 — mixed · exact · held-out

**Question:** What does DATA_MODE = 'R' denote, and how many profiles are in real-time mode?

*Data part (not labelled here, computed from the raw data):* `348`

*Written from:* UM 1.7

- [ ] `um:p016:s1.7:00:50f3f840` · **answers** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: DATA_MODE = 'R' denotes real-time (raw) data.
  (chunk text shown above, under m01)
- [ ] `qc:p009:s1:01:18d2ace9` · **answers** · QC manual, p.9, section “1 Introduction” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: States that DATA_MODE = 'R' means no evaluated or adjusted value is available.
  (chunk text shown above, under m01)
- [ ] `um:p020:s2.2.2:14:900cbd05` · **answers** · User's manual, p.20, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Field definition: R means real time data.
  (chunk text shown above, under m01)

Status: ai_checked · human_reviewed: false

### m04 — mixed · everyday · held-out

**Question:** How soon after a float surfaces are its raw readings meant to be released, and how many profiles in this dataset are still in that raw state?

*Data part (not labelled here, computed from the raw data):* `348`

*Written from:* UM 1.7

- [ ] `um:p016:s1.7:00:50f3f840` · **answers** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: Raw data are to reach the GTS and GDACs within 12 hours of surfacing.
  (chunk text shown above, under m01)
- [ ] `qc:p009:s1:01:18d2ace9` · **answers** · QC manual, p.9, section “1 Introduction” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: States that DATA_MODE = 'R' means no evaluated or adjusted value is available.
  (chunk text shown above, under m01)
- [ ] `um:p020:s2.2.2:14:900cbd05` · **answers** · User's manual, p.20, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Field definition: R means real time data.
  (chunk text shown above, under m01)

Status: ai_checked · human_reviewed: false

### m05 — mixed · exact · held-out

**Question:** What does DATA_MODE = 'A' mean, and how many profiles are in that mode?

*Data part (not labelled here, computed from the raw data):* `9`

*Written from:* QC 2.2.3

- [ ] `um:p016:s1.7:02:a925d599` · **answers** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: DATA_MODE = 'A': real-time adjusted data, interim adjustments.
  > Some adjustments can be applied to the raw data automatically in real-time (such as adjustments based on previous delayed-mode corrections). These real-time adjusted data are denoted by DATA_MODE = 'A'. The real-time adjustment can improve the data quality for users who need to access data in real-time, but they are only an interim adjustment and are revised in delayed-mode.
- [ ] `qc:p022:s2.2.3:00:7205df69` · **answers** · QC manual, p.22, section “2.2.3 Real-time files with DATA_MODE = ‘A’” · `ai_checked` · human_reviewed: false
  Why relevant: 'A' means real-time adjustments are available for one or more parameters.
  > When real-time R-files have DATA_MODE = ‘A’, it means real-time adjustments are available for one or more parameters. Unfortunately, since there is not a separate variable to indicate which parameter has real-time adjustment, all PARAM_ADJUSTED variables should therefore be filled, where PARAM = PRES, TEMP, PSAL. (Note: in the B-files, a separate variable PARAMETER_DATE_MODE is available to indicate the data mode of each parameter.) PARAM_ADJUSTED = real-time adjusted values, or PARAM if no real-time adjustment is available. PARAM_ADJUSTED_QC = PARAM_QC. PARAM_ADJUSTED_ERROR = FillValue.
- [ ] `qc:p009:s1:01:18d2ace9` · **answers** · QC manual, p.9, section “1 Introduction” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Defines 'A' as evaluated or adjusted in real time.
  (chunk text shown above, under m01)
- [ ] `um:p020:s2.2.2:14:900cbd05` · **answers** · User's manual, p.20, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Field definition: A means real time data with adjusted values.
  (chunk text shown above, under m01)
- [ ] `qc:p022:s2.2.3:01:28dbe732` · **part** · QC manual, p.22, section “2.2.3 Real-time files with DATA_MODE = ‘A’” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: 'A' mode adjustments are automatic and not checked by operators.
  > Users should be aware that even though the _ADJUSTED_ fields are filled in ‘A’ mode, the adjustments are applied in an automated manner in real-time and are not checked by delayed-mode operators.

Status: ai_checked · human_reviewed: false

### m06 — mixed · exact · held-out

**Question:** How many profiles of float 1902845 have DATA_MODE 'A', and what does that mode mean?

*Data part (not labelled here, computed from the raw data):* `9`

*Written from:* QC 2.2.3

- [ ] `um:p016:s1.7:02:a925d599` · **answers** · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data” · `ai_checked` · human_reviewed: false
  Why relevant: DATA_MODE = 'A': real-time adjusted data.
  (chunk text shown above, under m05)
- [ ] `qc:p022:s2.2.3:00:7205df69` · **answers** · QC manual, p.22, section “2.2.3 Real-time files with DATA_MODE = ‘A’” · `ai_checked` · human_reviewed: false
  Why relevant: 'A' means real-time adjustments are available.
  (chunk text shown above, under m05)
- [ ] `qc:p009:s1:01:18d2ace9` · **answers** · QC manual, p.9, section “1 Introduction” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Defines 'A' as evaluated or adjusted in real time.
  (chunk text shown above, under m01)
- [ ] `um:p020:s2.2.2:14:900cbd05` · **answers** · User's manual, p.20, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Field definition: A means real time data with adjusted values.
  (chunk text shown above, under m01)
- [ ] `qc:p022:s2.2.3:01:28dbe732` · **part** · QC manual, p.22, section “2.2.3 Real-time files with DATA_MODE = ‘A’” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: 'A' mode adjustments are automatic and not checked by operators.
  (chunk text shown above, under m05)

Status: ai_checked · human_reviewed: false

### m07 — mixed · exact · held-out

**Question:** What does QC flag 2 mean, and what was the surface salinity for float 1902669, cycle 5?

*Data part (not labelled here, computed from the raw data):* `33.168`

*Written from:* QC 6.1

- [ ] `qc:p108:s6.1:00:2c6881cb` · **answers** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: Reference Table 2 lists flag '2' as 'Probably good data'.
  > This table describes the Argo QC flag scale. Please note that this table is used for all measured parameters. This table is Reference Table 2 in the Argo User’s Manual.
  > Flag Meaning '0' No QC is performed '1' Good data '2' Probably good data '3' Probably bad data that are potentially adjustable '4' Bad data '5' Value changed '6' Not used '7' Not used '8' Estimated value '9' Missing value ' ' FillValue
  > Real-time comment (applicable to <PARAM>_QC in 'R' mode and <PARAM>_ADJUSTED_QC in 'A' mode) No QC is performed.
  > Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed.
- [ ] `qc:p108:s6.1:01:6f5245ef` · **answers** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: Real-time comment: probably good data are to be used with caution.
  > Good data. All Argo real-time QC tests passed. These measurements are good within the limits of the Argo real-time QC tests. Probably good data. These measurements are to be used with caution. Probably bad data. These measurements are not to be used without scientific adjustment, e.g. data affected by sensor drift but may be adjusted in delayed-mode. Bad data. These measurements are not to be used. A flag '4' indicates that a relevant realtime qc test has failed. A flag '4' may also be assigned for bad measurements that are known to be not adjustable, e.g. due to sensor failure. Value changed Not used Not used Estimated value (interpolated, extrapolated, or other estimation) Missing value. Data parameter will record FillValue. Empty space in netcdf file.
- [ ] `um:p076:s3.2:01:b5a1ad9a` · **answers** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: User's manual Reference Table 2: '2 Probably good data ... to be used with caution'.
  > n Meaning 0 No QC is performed 1 Good data
  > Real-time comment (applicable to <PARAM>_QC in 'R' mode and <PARAM>_ADJUSTED_QC in 'A' mode) No QC is performed. Good data. All Argo real-time QC tests passed. These measurements are good within the limits of the Argo real-time QC tests.
  > 2 Probably good data
  > Probably good data. These measurements are to be used with caution.
  > 3 Probably bad data that are potentially adjustable 4 Bad data 5 Value changed
- [ ] `um:p076:s3.2:02:c5feb31f` · **part** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: Begins with the same 'probably good data, use with caution' comment.
  > Probably good data. These measurements are to be used with caution.
  > 3 Probably bad data that are potentially adjustable 4 Bad data 5 Value changed
  > Probably bad data. These measurements are not to be used without scientific adjustment, e.g. data affected by sensor drift but may be adjusted in delayed-mode. Bad data. These measurements are not to be used. A flag '4' indicates that a relevant real-time qc test has failed. A flag '4' may also be assigned for bad measurements that are known to be not adjustable, e.g. due to sensor failure. Value changed
  > 6 Not used
  > Not used
  > 7 Not used
  > Not used
  > 8 Estimated value Estimated value (interpolated, extrapolated or other
  > estimation).
  > 9 Missing value
  > Missing value. Data parameter will record FillValue.
  > ‘ ‘ FillValue
  > Empty space in NetCDF file.
- [ ] `qc:p108:s6.1:02:93c273b6` · **answers** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Delayed-mode comments, including 'probably good data'.
  > Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayedmode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated, or other estimation) Missing value. Data parameter will record FillValue. Empty space in netcdf file.
- [ ] `um:p076:s3.2:03:fe892876` · **answers** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: User's manual delayed-mode comments, including 'probably good data'.
  > Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed. Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayed-mode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated or other estimation). Missing value. Data parameter will record FillValue. Empty space in NetCDF file*.

Status: ai_checked · human_reviewed: false

### m08 — mixed · everyday · held-out

**Question:** Which quality marks tell you a reading can be trusted, and what was the surface temperature of float 1900121, cycle 1?

*Data part (not labelled here, computed from the raw data):* `27.388`

*Written from:* QC 6.1; 6.2

- [ ] `qc:p108:s6.1:01:6f5245ef` · **answers** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: Flag 1 good data (passed all real-time tests); flag 2 probably good, to be used with caution.
  (chunk text shown above, under m07)
- [ ] `qc:p110:s6.2:00:f00066c9` · **answers** · QC manual, p.110, section “6.2 Reference Table 2a: overall profile quality flags” · `ai_checked` · human_reviewed: false
  Why relevant: Flags 1, 2, 5 and 8 count as good data; 3 and 4 as bad.
  > This table is used for all measured parameters. This table is Reference Table 2a in the Argo User’s Manual. N is defined as the percentage of levels with good data where: • QC flag values of '1', '2', '5', '8' (only used in the S- files) are GOOD data • QC flag values of '0' (no QC), '9' (missing), ' ' (FillValue) are NOT USED in the computation • QC flag values of '3', '4' are BAD data The computation should be taken from <PARAM>_ADJUSTED_QC if available and from <PARAM>_QC otherwise. n Meaning ' ' No QC is perforrmed or no usable flag values are present A N = 100%;
- [ ] `um:p077:s3.2.2:00:76597c18` · **answers** · User's manual, p.77, section “3.2.2 Reference table 2a: overall profile quality flag https://vocab.nerc.ac.uk/collection/RP2/current” · `ai_checked` · human_reviewed: false
  Why relevant: The User's manual states the same good and bad flag groups.
  > N is defined as the percentage of levels with good data where:
  > ● QC flag values of 1, 2, 5, 8 (only used in S-files) are GOOD data ● QC flag values of 0 (no QC), 9 (missing) or “ “ (FillValue) are NOT USED in the computation ● QC flag values of 3, 4 are BAD data
  > The computation should be taken from <PARAM_ADJUSTED>_QC if available and from <PARAM>_QC otherwise.
  > n Meaning
  > “ “ No QC is performed or no usable flag values are present
  > A
  > N = 100%; All profile levels contain good data.
  > B
  > 75% <= N < 100%
  > C
  > 50% <= N < 75%
  > D
- [ ] `um:p076:s3.2:01:b5a1ad9a` · **answers** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false
  Why relevant: User's manual Reference Table 2: flag 1 good data, flag 2 probably good, use with caution.
  (chunk text shown above, under m07)
- [ ] `qc:p108:s6.1:00:2c6881cb` · **answers** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: QC flag scale listing good and probably good data.
  (chunk text shown above, under m07)
- [ ] `qc:p108:s6.1:02:93c273b6` · **answers** · QC manual, p.108, section “6.1 Reference Table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Delayed-mode meaning of the good flags.
  (chunk text shown above, under m07)
- [ ] `um:p076:s3.2:02:c5feb31f` · **answers** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Real-time comments for probably good and the other flags.
  (chunk text shown above, under m07)
- [ ] `um:p076:s3.2:03:fe892876` · **answers** · User's manual, p.76, section “3.2 Reference table 2: Argo quality control flag scale” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Delayed-mode meaning of the good flags.
  (chunk text shown above, under m07)

Status: ai_checked · human_reviewed: false

### m09 — mixed · exact · development

**Question:** What is JULD and how does it count days, and on what date did float 1900121 record its first profile?

*Data part (not labelled here, computed from the raw data):* `"2002-11-11"`

*Written from:* UM 2.2.2

- [ ] `um:p021:s2.2.2:16:6e550ea6` · **answers** · User's manual, p.21, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false
  Why relevant: JULD:units = 'days since 1950-01-01 00:00:00 UTC'.
  > JULD:units = "days since 1950-01-01 00:00:00 UTC"; JULD:conventions = "Relative julian days with decimal part (as parts of day)"; JULD:resolution = X; JULD:_FillValue = 999999.; JULD:axis = "T"; char JULD_QC(N_PROF); JULD_QC:long_name = "Quality on date and time"; JULD_QC:conventions = "Argo reference table 2"; JULD_QC:_FillValue = " "; double JULD_LOCATION(N_PROF); JULD_LOCATION:long_name = "Julian day (UTC) of the location relative to REFERENCE_DATE_TIME";
- [ ] `qc:p011:s2.1.2:00:31ba2e1e` · **answers** · QC manual, p.11, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: States JULD = number of days elapsed since 1 January 1950.
  > The following tests are applied in real-time on vertical profile data. Test 1. Platform identification test Every data centre handling float data and posting them on the GTS will need to prepare a metadata file for each float and in this is the WMO ID number that corresponds to each float ptt. There is no reason why, except because of a mistake, an unknown float ID should appear on the GTS. Action: If the correspondence between the float ptt cannot be matched to the correct WMO ID number, then none of the data from the float should be distributed on the GTS. Test 2. Impossible date test This test requires that the Julian day of a float profile be later than 1st January 1997 and earlier than the current date of the check (in UTC time). Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that:
- [ ] `um:p019:s2.2.2:06:5f4a0024` · **part** · User's manual, p.19, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Gives the Julian day reference date, 1 January 1950.
  > Comment This field contains the type of data contained in the file. The list of acceptable data types is in the reference table 1 (https://vocab.nerc.ac.uk/collection/R0 1/). Example : Argo profile File format version Example : “3.1” Version number of the data handbook. This field indicates that the data contained in this file are managed according to the policy described in the Argo data management handbook. Example : “1.0” Date of reference for Julian days. The recommended reference date time is “19500101000000” : January 1st 1950 00:00:00 Date and time (UTC) of creation of this file. Format : YYYYMMDDHHMISS Example : 20011229161700 :
- [ ] `um:p021:s2.2.2:15:81eaca1c` · **answers** · User's manual, p.21, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Declares JULD, the Julian day of the station.
  > number of the float"; FLOAT_SERIAL_NO:_FillValue = " "; char FIRMWARE_VERSION(N_PROF, STRING64); FIRMWARE_VERSION:long_name = "Instrument firmware version"; FIRMWARE_VERSION:_FillValue = " "; char WMO_INST_TYPE(N_PROF, STRING4); WMO_INST_TYPE:long_name = "Coded instrument type”; WMO_INST_TYPE:conventions = "Argo reference table 8"; WMO_INST_TYPE:_FillValue = " "; double JULD(N_PROF); JULD:long_name = "Julian day (UTC) of the station relative to REFERENCE_DATE_TIME"; JULD:standard_name = "time";
- [ ] `um:p021:s2.2.2:19:86b1f7a6` · **answers** · User's manual, p.21, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Explains how JULD counts days and time.
  > Firmware version of the float. Example : "013108" The dimension STRING32 instead of STRING64 remains accepted. Instrument type from WMO code table 1770. A subset of WMO table 1770 is documented in the reference table 8 (https://vocab.nerc.ac.uk/collection/R08/). Example : 846 : Webb Research float, Seabird sensor Julian day of the profile. The integer part represents the day, the decimal part represents the time of the profile. Date and time are in Universal Time. The Julian day is relative to REFERENCE_DATE_TIME. Example : 18833.8013889885 : July 25 2001 19:14:00 Quality flag on JULD date and time.

Status: ai_checked · human_reviewed: false

### m10 — mixed · everyday · development

**Question:** How do the data files keep track of when a profile was taken, and when was float 1900121's first profile?

*Data part (not labelled here, computed from the raw data):* `"2002-11-11"`

*Written from:* UM 2.2.2

- [ ] `um:p021:s2.2.2:16:6e550ea6` · **answers** · User's manual, p.21, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false
  Why relevant: Dates are stored as JULD, days since 1950-01-01 UTC.
  (chunk text shown above, under m09)
- [ ] `qc:p011:s2.1.2:00:31ba2e1e` · **answers** · QC manual, p.11, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: States JULD = number of days elapsed since 1 January 1950.
  (chunk text shown above, under m09)
- [ ] `um:p019:s2.2.2:06:5f4a0024` · **part** · User's manual, p.19, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Gives the Julian day reference date, 1 January 1950.
  (chunk text shown above, under m09)
- [ ] `um:p021:s2.2.2:15:81eaca1c` · **answers** · User's manual, p.21, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Declares JULD, the Julian day of the station.
  (chunk text shown above, under m09)
- [ ] `um:p021:s2.2.2:19:86b1f7a6` · **answers** · User's manual, p.21, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Explains how JULD counts days and time.
  (chunk text shown above, under m09)

Status: ai_checked · human_reviewed: false

### Batch 6 near-misses (deliberately NOT relevant)

- [ ] **NEAR-MISS for m04** `um:p016:s1.7:01:d14bfe82` · User's manual, p.16, section “1.7 Real-time, real-time adjusted data and delayed mode data”
  Why it is not relevant: Delayed-mode timing for BGC data (5 to 6 cycles): about timing, but not the release time of raw data.
  > For biogeochemical (BGC) data, their delayed-mode data can be available as early as 5 to 6 cycles after data transmission. The difference in timing of availability between delayed-mode CTD and BGC data are due to the difference in maturity of the sensors. CTD sensors are relatively mature sensors and their raw data are usually of good quality. Their delayed-mode assessment involves evaluation of the long-term sensor stability, which typically requires a float data record of about 12 months. On the other hand, BGC sensors are relatively new and their raw data are typically unfit for scientific usage. Therefore early adjustments (after the first 5 to 6 cycles) can increase the accuracy of the raw BGC data significantly. Re-assessment of delayed-mode BGC data is carried out when longer float data records become available.

- [ ] **NEAR-MISS for m07** `um:p077:s3.2:04:2875e77e` · User's manual, p.77, section “3.2 Reference table 2: Argo quality control flag scale”
  Why it is not relevant: Footnote on empty space in netCDF files: near the flag table, but not the meaning of flag 2.
  > *) this case can occur, e.g., in aggregated {wmo}_prof.nc and {wmo}_Sprof.nc files when N_LEVELS (max of level number from single cycles) is not reached by a cycle, in synthetic single cycle files for levels not concerning a specific sensor, in BGC B* files for sampling schemes not concerning a sensor, etc.

### Batch 6 decision

- [ ] approved as written
- [ ] approved with the corrections I have noted
- [ ] not approved


---

## Batch 7: m11 to m20 (concept parts of mixed questions)

### m11 — mixed · exact · held-out

**Question:** What range of dates does the Impossible date test accept, and on what date did float 2900228 record its last profile?

*Data part (not labelled here, computed from the raw data):* `"2009-03-29"`

*Written from:* QC 2.1.2

- [ ] `qc:p011:s2.1.2:00:31ba2e1e` · **answers** · QC manual, p.11, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Impossible date test: JULD must be later than 1 January 1997 and earlier than the date of the check.
  > The following tests are applied in real-time on vertical profile data. Test 1. Platform identification test Every data centre handling float data and posting them on the GTS will need to prepare a metadata file for each float and in this is the WMO ID number that corresponds to each float ptt. There is no reason why, except because of a mistake, an unknown float ID should appear on the GTS. Action: If the correspondence between the float ptt cannot be matched to the correct WMO ID number, then none of the data from the float should be distributed on the GTS. Test 2. Impossible date test This test requires that the Julian day of a float profile be later than 1st January 1997 and earlier than the current date of the check (in UTC time). Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that:
- [ ] `qc:p011:s2.1.2:01:29edf867` · **answers** · QC manual, p.11, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: The inequality 17167 <= JULD < UTC date of check.
  > 17167 <= JULD < UTC date of check Action: If JULD of a profile fails this test, the date of the profile should be flagged as bad data (‘4’), and none of the data from the profile should be distributed on the GTS. Test 3. Impossible location test This test requires that the observation latitude and longitude from a float profile be sensible. • Latitude in range −90° to 90° • Longitude in range −180° to 180° Action: If either latitude or longitude fails this test, the position should be flagged as bad data (‘4’). The data from the profile should be distributed on the GTS, because there is a QC flag in BUFR message to identify a bad location. Test 4.
- [ ] `qc:p092:s4:00:b78fbce2` · **answers** · QC manual, p.92, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Trajectory form of the Impossible date test and its date range.
  > The following quality control tests are applied in real-time to data in the trajectory files. Test 1. Platform identification test (This test is not needed for traj files.) Every centre handling float data and posting them to the GTS will need to prepare a metadata file for each float and in this is the WMO number that corresponds to each float ptt. There is no reason why, except because of a mistake, an unknown float ID should appear on the GTS. Action: If the correspondence between the float ptt cannot be matched to the correct WMO number, then none of the data from the float should be distributed on the GTS. Test 2. Impossible date test This test requires that the Julian day of a float profile be later than 1st January 1997 and earlier than the current date of the check (in UTC time).
- [ ] `qc:p092:s4:01:00849797` · **answers** · QC manual, p.92, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Trajectory form of the test with the JULD limits.
  > Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that: 17167 <= JULD < UTC date of check. Action: If JULD of a profile fails this test, the date of the profile should be flagged as bad data (‘4’). Test 3. Impossible location test This test requires that the observation latitude and longitude from a float profile be sensible. • Latitude in range −90° to 90° • Longitude in range −180° to 180° Action: If either latitude or longitude fails this test, the position should be flagged as bad data (‘4’). Test 4. Position on land test This test requires that the observation latitude and longitude from a float profile be located in an ocean.

Status: ai_checked · human_reviewed: false

### m12 — mixed · exact · held-out

**Question:** What temperature range does the Global range test accept, and what is the highest temperature recorded in the dataset?

*Data part (not labelled here, computed from the raw data):* `{"value": 32.060001373291016, "profile": "1902672_59"}`

*Written from:* QC 2.1.2

- [ ] `qc:p012:s2.1.2:05:4cbc556b` · **answers** · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Global range test: temperature should be in -2.5 to 40.0 degC.
  > Floats that use the ARGOS system to obtain positions can use Test 20 in Section 4.) Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the ocean. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 psu. Action:
- [ ] `qc:p012:s2.1.2:06:3021c030` · **part** · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Action: TEMP outside -2.5 to 40.0 degC gets flag 4.
  > If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'. If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 psu, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified.
- [ ] `qc:p093:s4:04:abe30eeb` · **answers** · QC manual, p.93, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Trajectory Global range test limits for pressure, temperature and salinity.
  > Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the oceans. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 PSU. Action: If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'.
- [ ] `qc:p093:s4:05:1f909b15` · **answers** · QC manual, p.93, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Flags applied for the trajectory Global range test limits.
  > If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 PSU, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified. In this case, specific ranges for observations from the Mediterranean Sea and the Red Sea further restrict what are considered sensible values. The Red Sea is defined by the region 10N, 40E; 20N, 50E; 30N, 30E; 10N, 40E.

Status: ai_checked · human_reviewed: false

### m13 — mixed · everyday · held-out

**Question:** What is the saltiest water the quality checks accept as realistic, and what is the highest salinity recorded anywhere in the dataset?

*Data part (not labelled here, computed from the raw data):* `{"value": 36.97100830078125, "profile": "2900256_41"}`

*Written from:* QC 2.1.2

- [ ] `qc:p012:s2.1.2:05:4cbc556b` · **answers** · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Global range test: salinity should be in 2 to 41.0 psu.
  (chunk text shown above, under m12)
- [ ] `qc:p012:s2.1.2:06:3021c030` · **part** · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Action: PSAL outside 2 to 41.0 psu gets flag 4.
  (chunk text shown above, under m12)
- [ ] `qc:p093:s4:04:abe30eeb` · **answers** · QC manual, p.93, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Trajectory Global range test limits for pressure, temperature and salinity.
  (chunk text shown above, under m12)
- [ ] `qc:p093:s4:05:1f909b15` · **answers** · QC manual, p.93, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Flags applied for the trajectory Global range test limits.
  (chunk text shown above, under m12)

Status: ai_checked · human_reviewed: false

### m14 — mixed · everyday · held-out

**Question:** What is the coldest water the checks consider believable, and what is the lowest temperature recorded in the dataset?

*Data part (not labelled here, computed from the raw data):* `{"value": 2.253000020980835, "profile": "1902785_29"}`

*Written from:* QC 2.1.2

- [ ] `qc:p012:s2.1.2:05:4cbc556b` · **answers** · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Global range test: temperature should be in -2.5 to 40.0 degC (coldest accepted -2.5).
  (chunk text shown above, under m12)
- [ ] `qc:p012:s2.1.2:06:3021c030` · **part** · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Action: values outside the range are flagged 4.
  (chunk text shown above, under m12)
- [ ] `qc:p093:s4:04:abe30eeb` · **answers** · QC manual, p.93, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Trajectory Global range test limits for pressure, temperature and salinity.
  (chunk text shown above, under m12)
- [ ] `qc:p093:s4:05:1f909b15` · **answers** · QC manual, p.93, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Flags applied for the trajectory Global range test limits.
  (chunk text shown above, under m12)

Status: ai_checked · human_reviewed: false

### m15 — mixed · exact · development

**Question:** What depth does the Deep-Argo program aim to sample to, and what is the deepest pressure reached by any float in the dataset?

*Data part (not labelled here, computed from the raw data):* `{"value": 2132.60009765625, "profile": "2900228_422"}`

*Written from:* QC 2.6

- [ ] `qc:p031:s2.6:00:c2666099` · **answers** · QC manual, p.31, section “2.6 Real-time quality control tests and adjustments for DeepArgo vertical profiles from SBE CTDs” · `ai_checked` · human_reviewed: false
  Why relevant: The Deep-Argo program aims to sample temperature and salinity to 6000 dbar.
  > The Deep-Argo program aims to sample temperature and salinity over the full ocean depth to 6000 dbar. There are two Sea-Bird CTDs that are capable of deep sampling: the SBE-61 (used on Deep APEX and Deep SOLO), and the Deep SBE-41CP (used on Deep NINJA and Deep ARVOR). Users are warned that their salinity data show a bias that is dependent on pressure, due to compressibility effects. Note that after 1 November 2026, Sea-Bird use a revised CPCOR value to calculate salinity onboard all their CTDs. SBS CTDs with the original CPCOR value are identifiable in the Argo meta files by PREDEPLOYMENT_CALIB_COEFFICIENT containing the char string:
- [ ] `qc:p075:s3.10:00:f3517a03` · **answers** · QC manual, p.75, section “3.10 Delayed-mode procedures for Deep-Argo data from SBE CTDs” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Deep-Argo aims to sample to 6000 dbar.
  > The Deep-Argo program aims to sample temperature and salinity over the full ocean depth to 6000 dbar. There are two Sea-Bird CTDs that are capable of deep sampling: the SBE-61 (used on the Deep APEX and the Deep SOLO) and the Deep SBE-41CP (used on the Deep NINJA and the Deep ARVOR). However, their salinity data show a bias that is dependent on pressure, due to compressibility effects. In the manufacturer calibration of the SBE CTDs, the correction term for compressibility effects on conductivity is referred to as CPcor.

Status: ai_checked · human_reviewed: false

### m16 — mixed · exact · held-out

**Question:** What latitude and longitude ranges does the Impossible location test accept, and how far south did any profile in the dataset go?

*Data part (not labelled here, computed from the raw data):* `-44.133`

*Written from:* QC 2.1.2

- [ ] `qc:p011:s2.1.2:01:29edf867` · **answers** · QC manual, p.11, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: Impossible location test: latitude in -90 to 90 and longitude in -180 to 180 degrees.
  (chunk text shown above, under m11)
- [ ] `qc:p092:s4:01:00849797` · **answers** · QC manual, p.92, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Latitude and longitude ranges of the Impossible location test.
  (chunk text shown above, under m11)

Status: ai_checked · human_reviewed: false

### m17 — mixed · everyday · held-out

**Question:** What makes a reported position sensible in the quality checks, and what is the northernmost latitude of any profile in the dataset?

*Data part (not labelled here, computed from the raw data):* `20.682`

*Written from:* QC 2.1.2

- [ ] `qc:p011:s2.1.2:01:29edf867` · **answers** · QC manual, p.11, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false
  Why relevant: A sensible position means latitude -90 to 90 and longitude -180 to 180 degrees; otherwise flag 4.
  (chunk text shown above, under m11)
- [ ] `qc:p092:s4:01:00849797` · **answers** · QC manual, p.92, section “4 Real-time procedures on trajectory file data” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Impossible location test: sensible latitude and longitude ranges.
  (chunk text shown above, under m11)
- [ ] `qc:p011:s2.1.2:02:2f3c8e31` · **part** · QC manual, p.11, section “2.1.2 Quality control tests on vertical profiles” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Position on land test: the position must be in an ocean.
  > Position on land test This test requires that the observation latitude and longitude from a float profile be located in an ocean. Use can be made of any topography/bathymetry file that allows an automatic test to check if a position is located on land. We suggest the use of at least the 5-minute bathymetry file that is generally available. This is commonly called ETOPO5/TerrainBase and can be downloaded from: https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ngdc.mgg.dem:3141 Action: If a position is not located in an ocean, the position should be flagged as bad data (‘4’).

Status: ai_checked · human_reviewed: false

### m18 — mixed · exact · held-out

**Question:** What is a float cycle, and what is the latest cycle number of float 2900226?

*Data part (not labelled here, computed from the raw data):* `131`

*Written from:* UM 1.6

- [ ] `um:p015:s1.6:00:b86dd302` · **answers** · User's manual, p.15, section “1.6 Argo float cycles” · `ai_checked` · human_reviewed: false
  Why relevant: Defines a float cycle and says each cycle has a unique number.
  > A typical Argo float drifts for four years or more in the ocean. It continuously performs measurement cycles. A cycle is defined as a series of actions made by a float and includes either a descending profile or an ascending profile (or, rarely, both); it may also include immersion drift or surface drift. An Argo cycle starts with a descent toward deep water, usually from the surface. It ends after the next programmed ascent to the surface, and if begun, after the full surface interval has been completed. During the surface interval, data transmission typically occurs but it is not a requirement for a cycle to have occurred Each cycle of a float has a unique number, increased by one after each ascent to shallow water. For most floats, this will be the cycle number transmitted by the float. In some cases, this number will need to be calculated by the operator.

*Removed by the cross-check:* `um:p016:s1.6:02:3d28d88a`

Status: ai_checked · human_reviewed: false

### m19 — mixed · everyday · held-out

**Question:** What does one complete trip of a float consist of, and how many profiles did float 1900121 record?

*Data part (not labelled here, computed from the raw data):* `99`

*Written from:* UM 1.6

- [ ] `um:p015:s1.6:00:b86dd302` · **answers** · User's manual, p.15, section “1.6 Argo float cycles” · `ai_checked` · human_reviewed: false
  Why relevant: A cycle comprises descent, ascent, optional drift and surface interval.
  (chunk text shown above, under m18)
- [ ] `um:p015:s1.6:01:10704f83` · **part** · User's manual, p.15, section “1.6 Argo float cycles” · `ai_checked` · human_reviewed: false
  Why relevant: Profile measurements are made during ascent, occasionally descent.
  > Profile measurements (e.g. pressure, temperature, salinity) are performed during ascent, occasionally during descent. Subsurface measurements during parking are sometimes performed (e.g. every 12 hours).

Status: ai_checked · human_reviewed: false

### m20 — mixed · exact · held-out

**Question:** What is PSAL, and what is the average salinity between 200 and 1000 dbar for float 2900226, cycle 1?

*Data part (not labelled here, computed from the raw data):* `35.026`

*Written from:* UM 2.2.2

- [ ] `um:p060:s2.4.5:37:2b0fdea6` · **answers** · User's manual, p.60, section “2.4.5 Float deployment and mission information” · `ai_checked` · human_reviewed: false
  Why relevant: 'PSAL : practical salinity in psu' (with TEMP in Celsius and CNDC in mhos/m).
  > Comment Names of the parameters measured by float sensors or derived from float measurements. The parameter names are listed in reference table 3 (https://vocab.nerc.ac.uk/collection/R03/). Examples : TEMP, PSAL, CNDC TEMP : temperature in Celsius PSAL : practical salinity in psu CNDC : conductivity in mhos/m For multiple sensors and parameters, follow §3.3.1 rule.
  > PARAMETER_S ENSOR
  > char PARAMETER_SENSOR(N_PARAM, STRING128); PARAMETER:long_name = "Name of the sensor that measures this
- [ ] `um:p031:s2.3.2:12:54de1843` · **part** · User's manual, p.31, section “2.3.2 Dimensions and definitions” · `ai_checked` · human_reviewed: false
  Why relevant: Parameter codes: 'PSAL': practical salinity.
  > "PRES"," TEMP", "PSAL", "CNDC", "DOXY", etc "PRES": pressure "TEMP" : temperature "PSAL" : practical salinity "CNDC" :electrical conductivity "DOXY" : dissolved oxygen Code for the data centre in charge of the float data management. The data centre codes are described in the reference table 4 (https://vocab.nerc.ac.uk/collection/R04/).
  > DATA_STATE_INDICATOR PLATFORM_TYPE FLOAT_SERIAL_NO FIRMWARE_VERSION WMO_INST_TYPE POSITIONING_SYSTEM
- [ ] `um:p020:s2.2.2:13:5806b354` · **part** · User's manual, p.20, section “2.2.2 Dimensions” · `ai_checked` · human_reviewed: false
  Why relevant: Core parameter list including practical salinity.
  > practical salinity CNDC : conductivity Float cycle number. See §1.6: float cycle definition. Type of profile on which measurement occurs. A : ascending profile D : descending profile Code for the data centre in charge of the float data management. The data centre codes are described in the reference table 4 (https://vocab.nerc.ac.uk/collection/R04/). Example : “ME" for MEDS Unique identifier of the profile in the data centre. Data centres may have different identifier schemes. DC_REFERENCE is therefore not unique across data centres. Degree of processing the data has passed through. The data state indicator is described in the reference table 6 (https://vocab.nerc.ac.uk/collection/R06/).

Status: ai_checked · human_reviewed: false

### Batch 7 near-misses (deliberately NOT relevant)

- [ ] **NEAR-MISS for m12** `qc:p012:s2.1.2:07:645f10e7` · QC manual, p.12, section “2.1.2 Quality control tests on vertical profiles”
  Why it is not relevant: Regional range test (Red Sea and Mediterranean limits): ranges, but not the Global range test.
  > In this case, specific ranges for observations from the Mediterranean Sea and the Red Sea further restrict what are considered sensible values. The Red Sea is defined by the region 10N, 40E; 20N, 50E; 30N, 30E; 10N, 40E. The Mediterranean Sea is defined by the region 30N, 6W; 30N, 40E; 40N, 35E; 42N, 20E; 50N, 15E; 40N, 5W; 30N, 6W. Red Sea • Temperature should be in the range 21.0 to 40.0°C. • Salinity should be in the range 2 to 41.0 psu. Mediterranean Sea • Temperature should be in the range 10.0 to 40.0°C. • Salinity should be in the range 2 to 40.0 psu. Action:

- [ ] **NEAR-MISS for m16** `qc:p011:s2.1.2:02:2f3c8e31` · QC manual, p.11, section “2.1.2 Quality control tests on vertical profiles”
  Why it is not relevant: Position on land test: a position check, but not the Impossible location ranges.
  > Position on land test This test requires that the observation latitude and longitude from a float profile be located in an ocean. Use can be made of any topography/bathymetry file that allows an automatic test to check if a position is located on land. We suggest the use of at least the 5-minute bathymetry file that is generally available. This is commonly called ETOPO5/TerrainBase and can be downloaded from: https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ngdc.mgg.dem:3141 Action: If a position is not located in an ocean, the position should be flagged as bad data (‘4’).

### Batch 7 decision

- [ ] approved as written
- [ ] approved with the corrections I have noted
- [ ] not approved


---

## Batch 8: m21 to m25 (concept parts of mixed questions)

### m21 — mixed · everyday · development

**Question:** Which parameters does a core Argo profile file contain, and how deep did float 1902673 go on cycle 15?

*Data part (not labelled here, computed from the raw data):* `2014.8`

*Written from:* UM 4.1

- [ ] `um:p090:s4.1:01:5c8e46d8` · **answers** · User's manual, p.90, section “4.1 File naming convention on GDACs” · `ai_checked` · human_reviewed: false
  Why relevant: Core-Argo profile files contain pressure, temperature, salinity, conductivity (PRES, TEMP, PSAL, CNDC).
  > 4.1.1 Core-Argo individual profile files The individual profile files are provided by the DACs (Data Assembly Centres). The core-Argo profile files contain the core parameters provided by a float: pressure, temperature, salinity, conductivity (PRES, TEMP, PSAL, CNDC). All additional parameters are managed in B-Argo data files (see §0). For floats that collect no more than 1 ascending and 1 descending profile per cycle the file names for individual profiles are <R/D><FloatWmoID>_<XXX><D>.nc where : ● The initial R indicates Real-Time data, the initial D indicates Delayed-Mode data ● XXX is the cycle number ● The second D indicates a descending profile (profiles without this D are collected during ascent).
- [ ] `um:p017:s2.2:00:688fb7cc` · **answers** · User's manual, p.17, section “2.2 Core-Argo profile format version 3.1” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Core-Argo profiles contain pressure, temperature, salinity and conductivity.
  > An Argo single-cycle profile file contains a set of profiles from a single cycle. The minimum number is one profile per cycle. There is no defined maximum number of profiles per cycle. Core-Argo profile contains the CTD sensor parameters (pressure, temperature, salinity, conductivity) that are measured with the same vertical sampling scheme and at the same location and time. Additional parameters from other sensors are stored in a B-Argo profile file. The B-profile file is very similar to core-Argo profile file; its additional features are listed in §2.6 Some specialty floats collect additional profiles per cycle. These specialty profiles contain parameters measured at pressure levels that are different from the CTD levels, and can be at locations and time that are different from the primary profile.

*Removed by the cross-check:* `um:p067:s2.6:00:23b3cec9`

Status: ai_checked · human_reviewed: false

### m22 — mixed · everyday · development

**Question:** What is it called when a salinity sensor slowly reads too high or too low, and what is the minimum salinity in float 1900121, cycle 10?

*Data part (not labelled here, computed from the raw data):* `34.737`

*Written from:* QC 3.5.3; 3.6.1

- [ ] `qc:p052:s3.5.3:01:e6e5390e` · **answers** · QC manual, p.52, section “3.5.3 Evaluating salinity sensor drift and offset” · `ai_checked` · human_reviewed: false
  Why relevant: If dS = a + bt then a is the offset and b the drift rate; they can be sensor-related or real ocean events.
  > If ΔS = a + bt, where t is time, then a is the offset and b is the drift rate. Note that these drifts and offsets can be sensor-related, or they can be real ocean events that appear like sensor drifts and offsets. Evaluation by ocean salinity experts is needed to distinguish between sensor errors and real ocean events.
- [ ] `qc:p052:s3.5.3:00:86065709` · **part** · QC manual, p.52, section “3.5.3 Evaluating salinity sensor drift and offset” · `ai_checked` · human_reviewed: false
  Why relevant: Salinity sensor drift and offset are checked against reference datasets by regression.
  > The free-moving nature of profiling floats means that most float salinity measurements are without accompanying in-situ “ground truth” data for absolute calibration (such as those afforded by shipboard CTD measurements). Therefore, Argo delayed-mode procedures for checking salinity sensor calibration drift and offset rely on reference datasets and linear regression analysis. However, since the ocean has inherent spatial and temporal variabilities, these adjustments are subject to uncertainties. Users should include the supplied error estimates in their usage of Argo delayed-mode salinity data. Sensor calibration drift and offset can be identified in the trend of DS over time, where DS is the difference in salinity between float-measured values and objective estimates.
- [ ] `qc:p061:s3.6:00:837bed14` · **answers** · QC manual, p.61, section “3.6 Best practices and examples on how to treat salinity sensor drift in delayed-mode” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Defines sensor drift.
  > This section provides some examples on how to treat float salinity data that are affected by sensor drift in order to produce optimal adjustment in delayed-mode. More regional examples can be found in "DMQC Cookbook for core Argo parameters" (http://doi.org/10.13155/78994). Sensor drift is the temporal drift of measurements caused by physical changes in the sensor that progress over time. In addition to sensor drift, measurements can also be affected by random irregularities, such as spikes, that are caused by trapped particles or contamination, but these will usually clear with time. Please refer to Section 3.5 for the complete set of Argo delayed-mode procedures for salinity.

*Removed by the cross-check:* `qc:p061:s3.6.1:00:b556f6b6`

Status: ai_checked · human_reviewed: false

### m23 — mixed · everyday · held-out

**Question:** When might an expert decide to adjust a float's salinity readings, and what was the average salinity of float 1902670 over the top 100 dbar in cycle 5?

*Data part (not labelled here, computed from the raw data):* `33.695`

*Written from:* QC 3.5.4

- [ ] `qc:p054:s3.5.4:00:219bb9de` · **answers** · QC manual, p.54, section “3.5.4 When to adjust float salinity for sensor drift and offset” · `ai_checked` · human_reviewed: false
  Why relevant: Adjust salinity when drift or offset has occurred; do not adjust if drift never exceeds the 0.01 uncertainty.
  > If the delayed-mode operator determines that salinity sensor drift and/or offset has occurred, then DS should be used to adjust float salinity, starting from when DS = 0 (or from cycle 0 for offsets), so as to model the continous nature of sensor drift. In general, the CTD_for_DMQC reference data can resolve sensor drift above background variability to 2000 dbar when the magnitude of sensor drift eventually exceeds 0.01 at some time in the float's life. For these general cases, if the sensor drift does not exceed the 0.01 uncertainty throughout the float's life, then it is recommended to not adjust float salinity. Please note that there are special cases where this uncertainty can be reduced; for example:
- [ ] `qc:p054:s3.5.4:01:630fccfe` · **part** · QC manual, p.54, section “3.5.4 When to adjust float salinity for sensor drift and offset” · `ai_checked` · human_reviewed: false
  Why relevant: Special cases with reduced uncertainty where smaller drifts may be adjusted.
  > if there are nearby high-quality contemporaneous CTD casts that can be used to check float salinity, or if the float is in an area of the world's oceans with very little T-S variability. For these special cases with reduced uncertainty, the decision to apply salinity adjustment can be refined and the delayed-mode operator may consider adjusting for salinity sensor drift of magnitude < 0.01. More examples on how to treat salinity sensor drift in delayed-mode can be found in Section 3.6. Additional resources can be found in "DMQC Cookbook for core Argo parameters" (http://doi.org/10.13155/78994).
- [ ] `qc:p059:sfig59:01:1ef87dcb` · **part** · QC manual, p.59, section “3.5.7 Summary flowchart of salinity delayed-mode procedures” · `ai_checked` · human_reviewed: false
  Why relevant: Flowchart: adjust when drift is significant (greater than the larger of 2 x uncertainty and instrument accuracy).
  > no sensor error has been detected, or sensor drift and/or offset is not significant (less than max of 2 x statistical uncertainty and instrument accuracy): no adjustment needed; PSAL_ADJUSTED = PSAL (original value), PSAL_ADJUSTED_ERROR = max of the adjustment error term and 0.01, or uncertainty provided by the PI, PSAL_ADJUSTED_QC = 1, 2 or 3. Outcome B: sensor drift and/or offset has been detected and is significant (greater than max of 2 x statistical uncertainty and instrument accuracy): apply adjustment, or declare unadjustable. If adjusted:
- [ ] `qc:p057:s3.5.6:02:ab126cfd` · **answers** · QC manual, p.57, section “3.5.6 Assigning adjusted salinity, error estimates, and QC flags” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Which salinity errors are adjustable or not.
  > For float salinity that are considered bad and unadjustable in delayed-mode For example, large jumps in salinity from one cycle to another, salinity offset that has significant verical variation, or extreme behavior where the relative vertical T-S shape does not match good data. These measurements are bad and unadjustable: PSAL_ADJUSTED = FillValue; PSAL_ADJUSTED_QC = ‘4’; PSAL_QC = '4'; PSAL_ADJUSTED_ERROR = FillValue. For float salinity affected by instrument errors that are considered adjustable in delayed-mode These are measurements that are affected by instrument errors whose effects can be rectified by delayed-mode adjustments.
- [ ] `qc:p057:s3.5.6:03:65eb2d8f` · **answers** · QC manual, p.57, section “3.5.6 Assigning adjusted salinity, error estimates, and QC flags” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Cases that are adjusted and what is recorded.
  > These include minor calibration offset and minor sensor drift that do not have significant vertical variation, where the data still retain a relative vertical T-S shape that is close to good data. When an adjustment has been applied: PSAL_ADJUSTED = original value + adjustment recommended by regression analysis, or adjustment provided by PI. PSAL_ADJUSTED_QC = ‘1’ or ‘2’. For PSAL_ADJUSTED_ERROR, if a measurement has been adjusted for more than one instrument error, operators should propagate the uncertainties from all the adjustments. PSAL_ADJUSTED_ERROR = maximum [ (∑adjustment_error2)1/2, 0.01], where “adjustment_error” is the uncertainty from each adjustment. These can be uncertainty from sensor drift adjustment, uncertainty from conductivity cell thermal mass adjustment, etc.
- [ ] `qc:p070:sfig70:00:a08b4f3b` · **answers** · QC manual, p.70, section “3.6.5 Summary: decision tree for how to treat salinity sensor drift” · `ai_checked` · human_reviewed: false · added by cross-check
  Why relevant: Decision tree for when to adjust salinity.
  > Decision tree for how to treat salinity sensor drift. Question 1: delta S detected, sensor drift? No: good data, no adjustment needed, natural variability. Yes: question 2. Question 2: good profile-to-profile stability? No: bad data, not adjustable. Yes: question 3. Question 3: is delta S vertically uniform? No: bad data, not adjustable. Yes: adjustable data.

Status: ai_checked · human_reviewed: false

### m24 — mixed · exact · development

**Question:** What does the Argo ocean code table say about where the Indian Ocean begins, and how many profiles in the dataset lie in the Arabian Sea box (5-25°N, 60-75°E)?

*Data part (not labelled here, computed from the raw data):* `343`

*Written from:* UM 3.13

- [ ] `um:p081:s3.13:00:ce04ed27` · **answers** · User's manual, p.81, section “3.13 Reference table 13: ocean codes” · `ai_checked` · human_reviewed: false
  Why relevant: Ocean codes: Atlantic/Indian boundary 20 E; Pacific/Indian boundary 145 E.
  > https://vocab.nerc.ac.uk/collection/R13/current The ocean codes are used in the GDAC ftp directory files. The ocean code is not used in Argo NetCDF files.
  > ● The Pacific/Atlantic boundary is 70°W. ● The Pacific/Indian boundary is 145°E. ● The Atlantic/Indian boundary is 20°E.

Status: ai_checked · human_reviewed: false

### m25 — mixed · everyday · held-out

**Question:** Who is responsible for providing a float's data to the data centre, and how many floats are in the dataset?

*Data part (not labelled here, computed from the raw data):* `25`

*Written from:* UM 7.5

- [ ] `um:p099:s7.5:00:c0c67a1f` · **answers** · User's manual, p.99, section “7.5 Principal Investigator (PI)” · `ai_checked` · human_reviewed: false
  Why relevant: The PI is responsible for providing the data and auxiliary information to a DAC.
  > The Principal Investigator (PI), typically a scientist at a research institution, maintains the observing platform and the sensors that deliver the data. He or she is responsible for providing the data and all auxiliary information to a Data Assembly Center (DAC).

Status: ai_checked · human_reviewed: false

### Batch 8 near-misses (deliberately NOT relevant)

- [ ] **NEAR-MISS for m23** `qc:p052:s3.5.2:00:79c48cd0` · QC manual, p.52, section “3.5.2 Despiking the salinity profile”
  Why it is not relevant: Despiking: pointwise errors are not adjustable, but this is not about drift adjustment decisions.
  > Each salinity profile should be inspected visually for pointwise errors, such as spikes and other random irregularities. These pointwise errors are bad data points that are not adjustable in delayed-mode, and should be flagged with PSAL_ADJUSTED_QC = '4' and PSAL_QC = '4'. Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, <PARAM>_ADJUSTED = FillValue and <PARAM>_ADJUSTED_ERROR = FillValue.

- [ ] **NEAR-MISS for m24** `um:p079:s3.5:00:956d0cd9` · User's manual, p.79, section “3.5 Reference table 5: location classes”
  Why it is not relevant: Location classes: a position-related table, not the ocean code boundaries.
  > https://vocab.nerc.ac.uk/collection/R05/current

### Batch 8 decision

- [ ] approved as written
- [ ] approved with the corrections I have noted
- [ ] not approved

