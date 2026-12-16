# Label cross-check: questions to decide

`both` = picked by the draft and the blind labeller.

This is the report as written before any change. The recommendations below were then accepted as a whole and applied to `eval/labels_draft.py`; the unticked boxes were not used. The questions with a full match, other than c01, are not listed: both label sets were identical to the draft.

## c01 (full)

**Question:** What does QC flag 4 mean in Argo data?

**Draft:** qc:p108:s6.1:00, qc:p108:s6.1:01, qc:p108:s6.1:02, um:p076:s3.2:01, um:p076:s3.2:02, um:p076:s3.2:03

**Blind:** qc:p108:s6.1:00, qc:p108:s6.1:01, qc:p108:s6.1:02, um:p076:s3.2:01, um:p076:s3.2:02, um:p076:s3.2:03

**Recommendation:** Keep as is: both sets are identical. The blind match supports these labels despite the earlier sample query.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p108:s6.1:00:2c6881cb` (both)
QC p.108, 6.1 Reference Table 2: Argo quality control flag scale

> This table describes the Argo QC flag scale. Please note that this table is used for all measured parameters. This table is Reference Table 2 in the Argo User’s Manual.
> Flag Meaning '0' No QC is performed '1' Good data '2' Probably good data '3' Probably bad data that are potentially adjustable '4' Bad data '5' Value changed '6' Not used '7' Not used '8' Estimated value '9' Missing value ' ' FillValue
> Real-time comment (applicable to <PARAM>_QC in 'R' mode and <PARAM>_ADJUSTED_QC in 'A' mode) No QC is performed.
> Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed.

#### `qc:p108:s6.1:01:6f5245ef` (both)
QC p.108, 6.1 Reference Table 2: Argo quality control flag scale

> Good data. All Argo real-time QC tests passed. These measurements are good within the limits of the Argo real-time QC tests. Probably good data. These measurements are to be used with caution. Probably bad data. These measurements are not to be used without scientific adjustment, e.g. data affected by sensor drift but may be adjusted in delayed-mode. Bad data. These measurements are not to be used. A flag '4' indicates that a relevant realtime qc test has failed. A flag '4' may also be assigned for bad measurements that are known to be not adjustable, e.g. due to sensor failure. Value changed Not used Not used Estimated value (interpolated, extrapolated, or other estimation) Missing value. Data parameter will record FillValue. Empty space in netcdf file.

#### `qc:p108:s6.1:02:93c273b6` (both)
QC p.108, 6.1 Reference Table 2: Argo quality control flag scale

> Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayedmode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated, or other estimation) Missing value. Data parameter will record FillValue. Empty space in netcdf file.

#### `um:p076:s3.2:01:b5a1ad9a` (both)
UM p.76, 3.2 Reference table 2: Argo quality control flag scale

> n Meaning 0 No QC is performed 1 Good data
> Real-time comment (applicable to <PARAM>_QC in 'R' mode and <PARAM>_ADJUSTED_QC in 'A' mode) No QC is performed. Good data. All Argo real-time QC tests passed. These measurements are good within the limits of the Argo real-time QC tests.
> 2 Probably good data
> Probably good data. These measurements are to be used with caution.
> 3 Probably bad data that are potentially adjustable 4 Bad data 5 Value changed

#### `um:p076:s3.2:02:c5feb31f` (both)
UM p.76, 3.2 Reference table 2: Argo quality control flag scale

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

#### `um:p076:s3.2:03:fe892876` (both)
UM p.76, 3.2 Reference table 2: Argo quality control flag scale

> Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed. Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayed-mode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated or other estimation). Missing value. Data parameter will record FillValue. Empty space in NetCDF file*.

## c03 (partial)

**Question:** What does DATA_MODE = 'R' denote?

**Draft:** um:p016:s1.7:00

**Blind:** qc:p009:s1:01, um:p016:s1.7:00, um:p020:s2.2.2:14, um:p023:s2.2.2:30

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p009:s1:01:18d2ace9` (blind only)
QC p.9, 1 Introduction

> In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED. The variable <PARAM> stores the raw data telemetered directly from the float, without any post-deployment adjustment. The variable <PARAM>_ADJUSTED stores the data that have been evaluated/adjusted, either in real-time (DATA_MODE = 'A') or in delayed-mode (DATA_MODE = 'D'). When DATA_MODE = 'R', it means no evaluated/adjusted value is available. Each of these variables has an associated quality control flag, _QC. In addition, when available, <PARAM>_ADJUSTED_ERROR provides the uncertainty of the evaluated/adjusted values. Users are advised that the raw data can contain instrument errors.

#### `um:p016:s1.7:00:50f3f840` (both)
UM p.16, 1.7 Real-time, real-time adjusted data and delayed mode data

> Data from Argo floats are transmitted from the float, passed through processing and automatic quality control procedures as quickly as possible after the float begins reporting at the surface. The target is to issue the data to the GTS and Global Data Assembly Centres (GDACs) within 12 hours of surfacing, or as quickly thereafter as possible. These are called real-time data or raw data. They are denoted by DATA_MODE = 'R'. The data are also sent to the Principal Investigators, the scientists who apply additional procedures to check data quality and apply adjustments where necessary. These constitute delayed-mode data and are denoted by DATA_MODE = 'D'. For the core CTD data, the target is for the delayed-mode data to be available at the GDACs about 12 months after the raw data are transmitted.

#### `um:p020:s2.2.2:14:900cbd05` (blind only)
UM p.20, 2.2.2 Dimensions

> Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D : delayed mode data A : real time data with adjusted values Type of float listed in reference table 23 (https://vocab.nerc.ac.uk/collection/R23/). Example: SOLO, APEX, PROVOR, ARVOR, NINJA Serial number of the float. Example 1679
> FIRMWARE_VERSION WMO_INST_TYPE JULD JULD_QC JULD_LOCATION LATITUDE LONGITUDE POSITION_QC POSITIONING_SYSTEM

#### `um:p023:s2.2.2:30:0bdbfeb1` (blind only)
UM p.23, 2.2.2 Dimensions

> Each parameter can be adjusted (in delayed-mode, but also in real-time if appropriate). In that case, <PARAM>_ADJUSTED contains the adjusted values, <PARAM>_ADJUSTED_QC contains the QC flags set by the adjustment process, and <PARAM>_ADJUSTED_ERROR contains the adjustment uncertainties. When a profile has DATA_MODE = ’R’, no adjusted data are available. Hence the adjusted section (<PARAM>_ADJUSTED, <PARAM>_ADJUSTED_QC and <PARAM>_ADJUSTED_ERROR) should be filled with FillValue. When N_PROF > 1, DATA_MODE for each profile can be assigned differently. This is because when there are multiple profiles, delayed-mode or near real-time adjustments can become available at different times.

## c04 (partial)

**Question:** What does DATA_MODE = 'D' mean, and how long after transmission is delayed-mode data meant to be available?

**Draft:** qc:p060:s3.5.8:00, um:p016:s1.7:00, um:p016:s1.7:01

**Blind:** qc:p009:s1:01, qc:p060:s3.5.8:00, um:p016:s1.7:00, um:p016:s1.7:01, um:p020:s2.2.2:14

**Recommendation:** Add the two chunks that define delayed mode. The blind set already contained all three draft labels.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p009:s1:01:18d2ace9` (blind only)
QC p.9, 1 Introduction

> In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED. The variable <PARAM> stores the raw data telemetered directly from the float, without any post-deployment adjustment. The variable <PARAM>_ADJUSTED stores the data that have been evaluated/adjusted, either in real-time (DATA_MODE = 'A') or in delayed-mode (DATA_MODE = 'D'). When DATA_MODE = 'R', it means no evaluated/adjusted value is available. Each of these variables has an associated quality control flag, _QC. In addition, when available, <PARAM>_ADJUSTED_ERROR provides the uncertainty of the evaluated/adjusted values. Users are advised that the raw data can contain instrument errors.

#### `qc:p060:s3.5.8:00:60e34f00` (both)
QC p.60, 3.5.8 Timeframe of availability for delayed-mode salinity data

> The methods used in the Argo delayed-mode process for checking sensor drift and offset in salinity require the accumulation of a time series for reliable evaluation of the sensor trend. Timeframe for availability of delayed-mode salinity data is therefore dependent on the sensor trend. Some floats need a longer time series than others for stable calibration and evaluation. Thus delayed-mode salinity data for the most recent profile may not be available until sufficient subsequent profiles have been accumulated. The default length of time series for evaluating sensor drift is 12 months (6 months before and 6 months after the profile). This means that, in general, the timeframe of availability of drift-adjusted delayed-mode salinity data is 6+ months after a profile is sampled.

#### `um:p016:s1.7:00:50f3f840` (both)
UM p.16, 1.7 Real-time, real-time adjusted data and delayed mode data

> Data from Argo floats are transmitted from the float, passed through processing and automatic quality control procedures as quickly as possible after the float begins reporting at the surface. The target is to issue the data to the GTS and Global Data Assembly Centres (GDACs) within 12 hours of surfacing, or as quickly thereafter as possible. These are called real-time data or raw data. They are denoted by DATA_MODE = 'R'. The data are also sent to the Principal Investigators, the scientists who apply additional procedures to check data quality and apply adjustments where necessary. These constitute delayed-mode data and are denoted by DATA_MODE = 'D'. For the core CTD data, the target is for the delayed-mode data to be available at the GDACs about 12 months after the raw data are transmitted.

#### `um:p016:s1.7:01:d14bfe82` (both)
UM p.16, 1.7 Real-time, real-time adjusted data and delayed mode data

> For biogeochemical (BGC) data, their delayed-mode data can be available as early as 5 to 6 cycles after data transmission. The difference in timing of availability between delayed-mode CTD and BGC data are due to the difference in maturity of the sensors. CTD sensors are relatively mature sensors and their raw data are usually of good quality. Their delayed-mode assessment involves evaluation of the long-term sensor stability, which typically requires a float data record of about 12 months. On the other hand, BGC sensors are relatively new and their raw data are typically unfit for scientific usage. Therefore early adjustments (after the first 5 to 6 cycles) can increase the accuracy of the raw BGC data significantly. Re-assessment of delayed-mode BGC data is carried out when longer float data records become available.

#### `um:p020:s2.2.2:14:900cbd05` (blind only)
UM p.20, 2.2.2 Dimensions

> Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D : delayed mode data A : real time data with adjusted values Type of float listed in reference table 23 (https://vocab.nerc.ac.uk/collection/R23/). Example: SOLO, APEX, PROVOR, ARVOR, NINJA Serial number of the float. Example 1679
> FIRMWARE_VERSION WMO_INST_TYPE JULD JULD_QC JULD_LOCATION LATITUDE LONGITUDE POSITION_QC POSITIONING_SYSTEM

## c05 (partial)

**Question:** What does DATA_MODE = 'A' mean for a real-time file, and which variables must be filled?

**Draft:** qc:p022:s2.2.3:00, qc:p022:s2.2.3:01, um:p016:s1.7:02

**Blind:** qc:p009:s1:01, qc:p022:s2.2.3:00, qc:p022:s2.2.3:01, qc:p023:s2.3:03, um:p016:s1.7:02, um:p020:s2.2.2:14

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p009:s1:01:18d2ace9` (blind only)
QC p.9, 1 Introduction

> In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED. The variable <PARAM> stores the raw data telemetered directly from the float, without any post-deployment adjustment. The variable <PARAM>_ADJUSTED stores the data that have been evaluated/adjusted, either in real-time (DATA_MODE = 'A') or in delayed-mode (DATA_MODE = 'D'). When DATA_MODE = 'R', it means no evaluated/adjusted value is available. Each of these variables has an associated quality control flag, _QC. In addition, when available, <PARAM>_ADJUSTED_ERROR provides the uncertainty of the evaluated/adjusted values. Users are advised that the raw data can contain instrument errors.

#### `qc:p022:s2.2.3:00:7205df69` (both)
QC p.22, 2.2.3 Real-time files with DATA_MODE = ‘A’

> When real-time R-files have DATA_MODE = ‘A’, it means real-time adjustments are available for one or more parameters. Unfortunately, since there is not a separate variable to indicate which parameter has real-time adjustment, all PARAM_ADJUSTED variables should therefore be filled, where PARAM = PRES, TEMP, PSAL. (Note: in the B-files, a separate variable PARAMETER_DATE_MODE is available to indicate the data mode of each parameter.) PARAM_ADJUSTED = real-time adjusted values, or PARAM if no real-time adjustment is available. PARAM_ADJUSTED_QC = PARAM_QC. PARAM_ADJUSTED_ERROR = FillValue.

#### `qc:p022:s2.2.3:01:28dbe732` (both)
QC p.22, 2.2.3 Real-time files with DATA_MODE = ‘A’

> Users should be aware that even though the _ADJUSTED_ fields are filled in ‘A’ mode, the adjustments are applied in an automated manner in real-time and are not checked by delayed-mode operators.

#### `qc:p023:s2.3:03:13b0371b` (blind only)
QC p.23, 2.3 How to manage intermediate parameters in the R files

> = FillValue = FillValue = FillValue = FillValue
> • When the R file has DATA_MODE = 'A', all the _ADJUSTED_ variables for the core parameters are filled. Hence none of the SCIENTIFIC_CALIB information should be set to FillValue (ie. empty). For the "ic" <PARAM>:
> SCIENTIFIC_CALIB_EQUATION SCIENTIFIC_CALIB_COEFFICIENT SCIENTIFIC_CALIB_COMMENT SCIENTIFIC_CALIB_DATE
> = 'not applicable' = 'not applicable' = 'not applicable' = YYYYMMDDHHMISS

#### `um:p016:s1.7:02:a925d599` (both)
UM p.16, 1.7 Real-time, real-time adjusted data and delayed mode data

> Some adjustments can be applied to the raw data automatically in real-time (such as adjustments based on previous delayed-mode corrections). These real-time adjusted data are denoted by DATA_MODE = 'A'. The real-time adjustment can improve the data quality for users who need to access data in real-time, but they are only an interim adjustment and are revised in delayed-mode.

#### `um:p020:s2.2.2:14:900cbd05` (blind only)
UM p.20, 2.2.2 Dimensions

> Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D : delayed mode data A : real time data with adjusted values Type of float listed in reference table 23 (https://vocab.nerc.ac.uk/collection/R23/). Example: SOLO, APEX, PROVOR, ARVOR, NINJA Serial number of the float. Example 1679
> FIRMWARE_VERSION WMO_INST_TYPE JULD JULD_QC JULD_LOCATION LATITUDE LONGITUDE POSITION_QC POSITIONING_SYSTEM

## c06 (partial)

**Question:** How is JULD defined in the profile files, and what dates does the Impossible date test accept?

**Draft:** qc:p011:s2.1.2:00, qc:p011:s2.1.2:01, um:p021:s2.2.2:16

**Blind:** qc:p011:s2.1.2:00, qc:p011:s2.1.2:01, qc:p092:s4:00, qc:p092:s4:01, um:p019:s2.2.2:06, um:p021:s2.2.2:15, um:p021:s2.2.2:16, um:p021:s2.2.2:19

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p011:s2.1.2:00:31ba2e1e` (both)
QC p.11, 2.1.2 Quality control tests on vertical profiles

> The following tests are applied in real-time on vertical profile data. Test 1. Platform identification test Every data centre handling float data and posting them on the GTS will need to prepare a metadata file for each float and in this is the WMO ID number that corresponds to each float ptt. There is no reason why, except because of a mistake, an unknown float ID should appear on the GTS. Action: If the correspondence between the float ptt cannot be matched to the correct WMO ID number, then none of the data from the float should be distributed on the GTS. Test 2. Impossible date test This test requires that the Julian day of a float profile be later than 1st January 1997 and earlier than the current date of the check (in UTC time). Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that:

#### `qc:p011:s2.1.2:01:29edf867` (both)
QC p.11, 2.1.2 Quality control tests on vertical profiles

> 17167 <= JULD < UTC date of check Action: If JULD of a profile fails this test, the date of the profile should be flagged as bad data (‘4’), and none of the data from the profile should be distributed on the GTS. Test 3. Impossible location test This test requires that the observation latitude and longitude from a float profile be sensible. • Latitude in range −90° to 90° • Longitude in range −180° to 180° Action: If either latitude or longitude fails this test, the position should be flagged as bad data (‘4’). The data from the profile should be distributed on the GTS, because there is a QC flag in BUFR message to identify a bad location. Test 4.

#### `qc:p092:s4:00:b78fbce2` (blind only)
QC p.92, 4 Real-time procedures on trajectory file data

> The following quality control tests are applied in real-time to data in the trajectory files. Test 1. Platform identification test (This test is not needed for traj files.) Every centre handling float data and posting them to the GTS will need to prepare a metadata file for each float and in this is the WMO number that corresponds to each float ptt. There is no reason why, except because of a mistake, an unknown float ID should appear on the GTS. Action: If the correspondence between the float ptt cannot be matched to the correct WMO number, then none of the data from the float should be distributed on the GTS. Test 2. Impossible date test This test requires that the Julian day of a float profile be later than 1st January 1997 and earlier than the current date of the check (in UTC time).

#### `qc:p092:s4:01:00849797` (blind only)
QC p.92, 4 Real-time procedures on trajectory file data

> Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that: 17167 <= JULD < UTC date of check. Action: If JULD of a profile fails this test, the date of the profile should be flagged as bad data (‘4’). Test 3. Impossible location test This test requires that the observation latitude and longitude from a float profile be sensible. • Latitude in range −90° to 90° • Longitude in range −180° to 180° Action: If either latitude or longitude fails this test, the position should be flagged as bad data (‘4’). Test 4. Position on land test This test requires that the observation latitude and longitude from a float profile be located in an ocean.

#### `um:p019:s2.2.2:06:5f4a0024` (blind only)
UM p.19, 2.2.2 Dimensions

> Comment This field contains the type of data contained in the file. The list of acceptable data types is in the reference table 1 (https://vocab.nerc.ac.uk/collection/R0 1/). Example : Argo profile File format version Example : “3.1” Version number of the data handbook. This field indicates that the data contained in this file are managed according to the policy described in the Argo data management handbook. Example : “1.0” Date of reference for Julian days. The recommended reference date time is “19500101000000” : January 1st 1950 00:00:00 Date and time (UTC) of creation of this file. Format : YYYYMMDDHHMISS Example : 20011229161700 :

#### `um:p021:s2.2.2:15:81eaca1c` (blind only)
UM p.21, 2.2.2 Dimensions

> number of the float"; FLOAT_SERIAL_NO:_FillValue = " "; char FIRMWARE_VERSION(N_PROF, STRING64); FIRMWARE_VERSION:long_name = "Instrument firmware version"; FIRMWARE_VERSION:_FillValue = " "; char WMO_INST_TYPE(N_PROF, STRING4); WMO_INST_TYPE:long_name = "Coded instrument type”; WMO_INST_TYPE:conventions = "Argo reference table 8"; WMO_INST_TYPE:_FillValue = " "; double JULD(N_PROF); JULD:long_name = "Julian day (UTC) of the station relative to REFERENCE_DATE_TIME"; JULD:standard_name = "time";

#### `um:p021:s2.2.2:16:6e550ea6` (both)
UM p.21, 2.2.2 Dimensions

> JULD:units = "days since 1950-01-01 00:00:00 UTC"; JULD:conventions = "Relative julian days with decimal part (as parts of day)"; JULD:resolution = X; JULD:_FillValue = 999999.; JULD:axis = "T"; char JULD_QC(N_PROF); JULD_QC:long_name = "Quality on date and time"; JULD_QC:conventions = "Argo reference table 2"; JULD_QC:_FillValue = " "; double JULD_LOCATION(N_PROF); JULD_LOCATION:long_name = "Julian day (UTC) of the location relative to REFERENCE_DATE_TIME";

#### `um:p021:s2.2.2:19:86b1f7a6` (blind only)
UM p.21, 2.2.2 Dimensions

> Firmware version of the float. Example : "013108" The dimension STRING32 instead of STRING64 remains accepted. Instrument type from WMO code table 1770. A subset of WMO table 1770 is documented in the reference table 8 (https://vocab.nerc.ac.uk/collection/R08/). Example : 846 : Webb Research float, Seabird sensor Julian day of the profile. The integer part represents the day, the decimal part represents the time of the profile. Date and time are in Universal Time. The Julian day is relative to REFERENCE_DATE_TIME. Example : 18833.8013889885 : July 25 2001 19:14:00 Quality flag on JULD date and time.

## c07 (partial)

**Question:** What drift speed makes a float fail the Impossible speed test?

**Draft:** qc:p012:s2.1.2:04

**Blind:** qc:p012:s2.1.2:04, qc:p092:s4:02

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p012:s2.1.2:04:7d25c5f4` (both)
QC p.12, 2.1.2 Quality control tests on vertical profiles

> Test 5. Impossible speed test Drift speeds for floats can be generated by using the positions and times of the floats when they are at the sea surface and between profiles. In all cases we would not expect the drift speed to exceed 3 ms−1. If it does, it means either the positions or times are bad data, or a float is mislabeled. Using the multiple positions that are normally available for a float while at the sea surface, it is often possible to isolate the one position or time that is in error. Action: If an acceptable position and time can be used from the available suite, then the data can be distributed on the GTS. Otherwise, the position, the time, or both, should be flagged as bad data (‘4’), and the data from the profile should be distributed on the GTS. (Note:

#### `qc:p092:s4:02:49f1f949` (blind only)
QC p.92, 4 Real-time procedures on trajectory file data

> Use can be made of any topography/bathymetry file that allows an automatic test to check if a position is located on land. We suggest the use of at least the 5-minute bathymetry file that is generally available. This is commonly called ETOPO5/TerrainBase and can be downloaded from: https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ngdc.mgg.dem:3141 Action: If a position cannot be located in an ocean, the position should be flagged as bad data (‘4’). Test 5. Impossible speed test Drift speeds for floats can be generated given the positions and times of the floats when they are at the surface and between profiles. In all cases we would not expect the drift speed to exceed 3 ms−1.

## c08 (partial)

**Question:** What pressure range does the Global range test treat as 'probably bad'?

**Draft:** qc:p012:s2.1.2:05, qc:p012:s2.1.2:06

**Blind:** qc:p012:s2.1.2:05, qc:p012:s2.1.2:06, qc:p093:s4:04, qc:p093:s4:05

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p012:s2.1.2:05:4cbc556b` (both)
QC p.12, 2.1.2 Quality control tests on vertical profiles

> Floats that use the ARGOS system to obtain positions can use Test 20 in Section 4.) Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the ocean. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 psu. Action:

#### `qc:p012:s2.1.2:06:3021c030` (both)
QC p.12, 2.1.2 Quality control tests on vertical profiles

> If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'. If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 psu, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified.

#### `qc:p093:s4:04:abe30eeb` (blind only)
QC p.93, 4 Real-time procedures on trajectory file data

> Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the oceans. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 PSU. Action: If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'.

#### `qc:p093:s4:05:1f909b15` (blind only)
QC p.93, 4 Real-time procedures on trajectory file data

> If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 PSU, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified. In this case, specific ranges for observations from the Mediterranean Sea and the Red Sea further restrict what are considered sensible values. The Red Sea is defined by the region 10N, 40E; 20N, 50E; 30N, 30E; 10N, 40E.

## c11 (partial)

**Question:** How is the test value of the Spike test computed for temperature and salinity?

**Draft:** qc:p013:s2.1.2:10, qc:p013:s2.1.2:11, qc:p013:s2.1.2:12

**Blind:** qc:p013:s2.1.2:11

**Recommendation:** Keep the draft, so it stays matched with its paraphrase c27.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p013:s2.1.2:10:7e6108c3` (draft only)
QC p.13, 2.1.2 Quality control tests on vertical profiles

> If a pressure value fails this test with PRES_reversal = 20 dbar, that pressure value should be flagged as bad with PRES_QC = ‘4’. For near-surface profiles, this test should be run from the deepest pressure to the shallowest pressure. For all other profiles, this test should be run from the middle of the profile to the shallowest pressure, and from the middle of the profile to the deepest pressure. The middle of the profile is the pressure at length(profile)/2. Action: If a PRES value fails this test with PRES_reversal = 20 dbar, then that PRES value should be flagged as bad data (PRES_QC = ’4’). Test 9. Spike test The difference between sequential measurements, where one measurement is significantly different from adjacent ones, is a spike in both size and gradient.

#### `qc:p013:s2.1.2:11:5e78895a` (both)
QC p.13, 2.1.2 Quality control tests on vertical profiles

> This test does not consider differences in pressure, but assumes a sampling that adequately reproduces changes in temperature and salinity with pressure. The algorithm is used on vertical profiles of temperature and salinity. Test value = | V2 − (V3 + V1)/2 | − | (V3 − V1) / 2 | where V2 is the measurement being tested, and V1 and V3 are the values above and below. Temperature: The V2 value is flagged when • the test value exceeds 6.0°C for pressures less than 500 dbar, or • the test value exceeds 2.0°C for pressures greater than or equal to 500 dbar. Salinity:

#### `qc:p013:s2.1.2:12:578ee91e` (draft only)
QC p.13, 2.1.2 Quality control tests on vertical profiles

> The V2 value is flagged when • the test value exceeds 0.9 psu for pressures less than 500 dbar, or • the test value exceeds 0.3 psu for pressures greater than or equal to 500 dbar. Action: If the value V2 fails this test, it should be flagged as bad data (‘4’). If temperature and salinity values at the same pressure both fail this test, both values should be flagged as bad data (‘4’).

## c12 (partial)

**Question:** What values do PSAL_ADJUSTED and PSAL_ADJUSTED_ERROR take when PSAL_ADJUSTED_QC is 4?

**Draft:** qc:p048:s3.3.2:11, qc:p052:s3.5.2:00, qc:p108:s6.1:02

**Blind:** qc:p042:s3.3:01, qc:p048:s3.3.2:11, qc:p051:s3.4:00, qc:p052:s3.5.2:00, qc:p057:s3.5.6:02, qc:p058:s3.5.6:06, qc:p059:sfig59:00, qc:p059:sfig59:02, qc:p108:s6.1:02, um:p076:s3.2:03

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p042:s3.3:01:94c5740a` (blind only)
QC p.42, 3.3 Delayed-mode procedures for pressure

> Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, both <PARAM>_ADJUSTED and <PARAM>_ADJUSTED_ERROR should be set to FillValue.

#### `qc:p048:s3.3.2:11:b6efef8a` (both)
QC p.48, 3.3.2 Truncated Negative Pressure Drift (TNPD) in APEX floats

> PRES_ADJUSTED_QC = ‘2’ TEMP_ADJUSTED_QC = ‘2’ PSAL_ADJUSTED_QC = ‘2’, while the pressure error should increase to 20 dbar: PRES_ADJUSTED_ERROR = 20 dbar. (b). For the severe part of the TNPD data after cycle-n, the adjusted variables should receive a dmqc flag of ‘4’: PRES_ADJUSTED_QC = ‘4’ TEMP_ADJUSTED_QC = ‘4’ PSAL_ADJUSTED_QC = ‘4’. Please note that whenever PARAM_ADJUSTED_QC = ‘4’, PARAM_ADJUSTED = FillValue, and PARAM_ADJUSTED_ERROR = FillValue.

#### `qc:p051:s3.4:00:56739028` (blind only)
QC p.51, 3.4 Delayed-mode procedures for temperature

> Delayed-mode QC for temperature is done by visual assessment of vertical profile plots of TEMP vs. PRES, and PSAL vs. TEMP. This assessment should be done in relation to measurements from the same float, as well as in relation to nearby floats and historical data. The assessment should aim to identify: (a) erroneous data points that cannot be detected by the real-time qc tests, and (b) vertical profiles that have the wrong shape. Bad data points identified by visual inspection in delayed-mode are recorded with TEMP_ADJUSTED_QC = ‘4’ and TEMP_QC = '4'. Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, <PARAM>_ADJUSTED = FillValue and <PARAM>_ADJUSTED_ERROR = FillValue.

#### `qc:p052:s3.5.2:00:79c48cd0` (both)
QC p.52, 3.5.2 Despiking the salinity profile

> Each salinity profile should be inspected visually for pointwise errors, such as spikes and other random irregularities. These pointwise errors are bad data points that are not adjustable in delayed-mode, and should be flagged with PSAL_ADJUSTED_QC = '4' and PSAL_QC = '4'. Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, <PARAM>_ADJUSTED = FillValue and <PARAM>_ADJUSTED_ERROR = FillValue.

#### `qc:p057:s3.5.6:02:ab126cfd` (blind only)
QC p.57, 3.5.6 Assigning adjusted salinity, error estimates, and QC flags

> For float salinity that are considered bad and unadjustable in delayed-mode For example, large jumps in salinity from one cycle to another, salinity offset that has significant verical variation, or extreme behavior where the relative vertical T-S shape does not match good data. These measurements are bad and unadjustable: PSAL_ADJUSTED = FillValue; PSAL_ADJUSTED_QC = ‘4’; PSAL_QC = '4'; PSAL_ADJUSTED_ERROR = FillValue. For float salinity affected by instrument errors that are considered adjustable in delayed-mode These are measurements that are affected by instrument errors whose effects can be rectified by delayed-mode adjustments.

#### `qc:p058:s3.5.6:06:623dcc13` (blind only)
QC p.58, 3.5.6 Assigning adjusted salinity, error estimates, and QC flags

> If the magnitude of salinity sensor drift exceeds 0.05 psu, the delayed-mode operator should consider the following two options. (1). Salinity data are considered unadjustable in delayed-mode, because a pressureindependent offset adjustment is not sufficient. PSAL_ADJUSTED = FillValue; PSAL_ADJUSTED_QC = ‘4’; PSAL_QC = '4'; PSAL_ADJUSTED_ERROR = FillValue. PSAL should be put on the exclusion list with flag '4' and START_DATE that corresponds to the beginning of the sensor problem. (2). Salinity data are considered adjustable with a pressure-independent offset adjustment, but confidence in the adjustment is low. PSAL_ADJUSTED = original value + adjustment > 0.05;

#### `qc:p059:sfig59:00:911688e0` (blind only)
QC p.59, 3.5.7 Summary flowchart of salinity delayed-mode procedures

> Flowchart: Argo salinity sensor drift and offset QC procedures. Step 1: manual evaluation to detect anomalies on the relative profile, such as spikes, that are not detected in RT; remove anomalies that may skew the drift/offset correction. Anomalous data: do not use in least squares fit; set PSAL_ADJUSTED = FillValue, PSAL_ADJUSTED_ERROR = FillValue, PSAL_ADJUSTED_QC = 4. Other data: use in least squares fit. Next: use accepted methods and a reference database, split the series and select an appropriate length for the sliding window, to calculate recommended salinity adjustments. Next: PI evaluation: consider long time series and other supporting information to determine whether sensor malfunction has happened. Outcome A:

#### `qc:p059:sfig59:02:3327d353` (blind only)
QC p.59, 3.5.7 Summary flowchart of salinity delayed-mode procedures

> PSAL_ADJUSTED = value recommended by statistical analyses or provided by the PI, PSAL_ADJUSTED_ERROR = max of the adjustment error term and 0.01 or uncertainty provided by the PI, PSAL_ADJUSTED_QC = 1, 2 or 3. If unadjustable: PSAL_ADJUSTED = FillValue, PSAL_ADJUSTED_ERROR = FillValue, PSAL_ADJUSTED_QC = 4.

#### `qc:p108:s6.1:02:93c273b6` (both)
QC p.108, 6.1 Reference Table 2: Argo quality control flag scale

> Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayedmode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated, or other estimation) Missing value. Data parameter will record FillValue. Empty space in netcdf file.

#### `um:p076:s3.2:03:fe892876` (blind only)
UM p.76, 3.2 Reference table 2: Argo quality control flag scale

> Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed. Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayed-mode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated or other estimation). Missing value. Data parameter will record FillValue. Empty space in NetCDF file*.

## c14 (partial)

**Question:** What binary ID is recorded in HISTORY_QCTEST for RTQC test number 19?

**Draft:** qc:p111:s6.3:00, um:p080:s3.11:00

**Blind:** qc:p111:s6.3:00

**Recommendation:** Drop the draft-only chunk: it explains HISTORY_QCTEST but has no ID for test 19.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p111:s6.3:00:c8f736ac` (both)
QC p.111, 6.3 Reference Table 11: RTQC tests binary ID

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

#### `um:p080:s3.11:00:3e74d5f6` (draft only)
UM p.80, 3.11 Reference table 11: QC test binary IDs

> https://vocab.nerc.ac.uk/collection/R11/current This table is used to record the result of the quality control tests in the history section. The binary IDs of the QC tests are used to define the history variable HISTORY_QCTEST, whose value is computed by adding the binary ID together, then translating to a hexadecimal number. An example is given on §5. The test numbers and the test names are listed in the Argo Quality Control Manual: ● §2.1 “Argo Real-Time Quality Control Test Procedures on Vertical Profiles”, and ● §2.2 “Argo Real-Time Quality Control Test Procedures on Trajectories” See http://www.argodatamgt.org/Documentation .

## c16 (partial)

**Question:** What does POSITION_QC = '8' signify in delayed-mode?

**Draft:** qc:p042:s3.2:00, qc:p109:s6.1:04

**Blind:** qc:p042:s3.2:00, qc:p101:s5.3:01, qc:p101:s5.3:02, qc:p109:s6.1:04, um:p022:s2.2.2:27

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p042:s3.2:00:d75f25b9` (both)
QC p.42, 3.2 Delayed-mode procedures for JULD, LATITUDE, LONGITUDE

> Delayed-mode operators should check that JULD in the profiles are in chronological order. Erroneous or missing JULD values should be replaced with another telemetered value if available, or replaced with interpolated values and marked with JULD_QC = ‘8’. Profile positions in LONGITUDE, LATITUDE should be checked for outliers. Erroneous or missing LONGITUDE, LATITTUDE values should be replaced with another telemetered value if available, or replaced with estimated values and marked with POSITION_QC = ‘8’. Two optional variables: POSITION_ERROR_ESTIMATED and POSITION_ERROR_ESTIMATED_COMMENT, can be filled.

#### `qc:p101:s5.3:01:b40972d4` (blind only)
QC p.101, 5.3 Positions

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

#### `qc:p101:s5.3:02:022a9b59` (blind only)
QC p.101, 5.3 Positions

> POSITION_QC
> = '8' (estimated)
> AXES_ERROR_ELLIPSE = estimate of error (optional)
> Update positions in the profile files: • If the first surface position is found to be bad, swap the next best surface position and time into LATITUDE, LONGITUDE and JULD_LOCATION in the corresponding profile file. If there is no good surface position, consider estimating a position. • If a position has been estimated, insert it into the corresponding profile file with POSITION_QC = '8'. Two optional variables: POSITION_ERROR_ESTIMATED and POSITION_ERROR_ESTIMATED_COMMENT, can be filled.

#### `qc:p109:s6.1:04:9342fdf9` (both)
QC p.109, 6.1 Reference Table 2: Argo quality control flag scale

> QC = '5' is only used in CHLA_ADJUSTED_QC to denote adjusted data that have value changed due to the NonPhotochemical Quenching (NPQ) correction. QC = '5' is not used in <PARAM>_QC because the raw values should never be altered. QC = '8' is used in POSITION_QC and JULD_QC, to denote estimated locations and times, for profiles whose positions and Julian days are missing. In vertical profile data, <PARAM>_QC = '8' and <PARAM>_ADJUSTED_QC = '8' are only used in the synthetic S- files; they are not used in any R-, D-, BR-, BD- files. (d).

#### `um:p022:s2.2.2:27:d1a63bad` (blind only)
UM p.22, 2.2.2 Dimensions

> See reference table 16 (https://vocab.nerc.ac.uk/collection/R16/). Unique number of the mission to which this profile belongs. See note on floats with multiple configurations §2.4.6.1. The number 0 (zero) can be used to denote the float’s mission prelude, if it exists.
> Note: how to sort STATION_PARAMETERS variable The parameters listed in STATION_PARAMETERS should be sorted in the same order within a given float’s data file.
> Examples with POSITION_QC is 8 (estimated value) Case 1: only one system has been used for the interpolation. That system is shown in POSITIONING_SYSTEM.

## c17 (partial)

**Question:** What is Truncated Negative Pressure Drift (TNPD) in APEX floats?

**Draft:** qc:p045:s3.3.2:00, qc:p045:s3.3.2:01, qc:p045:s3.3.2:02, qc:p049:s3.3.2:13

**Blind:** qc:p045:s3.3.2:00, qc:p045:s3.3.2:01, qc:p045:s3.3.2:02

**Recommendation:** Drop the draft-only chunk: it is a file comment label, not an explanation of TNPD.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p045:s3.3.2:00:44e02c49` (both)
QC p.45, 3.3.2 Truncated Negative Pressure Drift (TNPD) in APEX floats

> APEX floats with the Apf-5, Apf-7, or Apf-8 controllers that set negative SURFACE PRESSURE (SP) to zero (then add an artificial 5 dbar) present a challenge to delayed-mode qc because information from SP on any negative pressure offset is lost, thus making the pressure data unadjustable1. The problem with some of these APEX floats having unknown negative pressure error escalated with the discovery of the oil microleak defect in Druck pressure sensors. The Druck oil microleak defect manifests itself as increasingly negative offset at all pressures and will eventually end the useful life of the float.

#### `qc:p045:s3.3.2:01:81ea705d` (both)
QC p.45, 3.3.2 Truncated Negative Pressure Drift (TNPD) in APEX floats

> During delayed-mode qc of pressure measurements from APEX floats with the Apf-5, Apf-7, or Apf-8 controllers, operators should first remove erroneous SP values and any isolated spikes in the time series by following the procedure described in Section 3.2.1. The delayed-mode operator should then examine the resulting valid and despiked SP time series, and determine whether there are long periods of zero SP readings (after removing the artificial 5 dbar) that qualify as “Truncated Negative Pressure Drift”, which has the following definition: Truncated Negative Pressure Drift (TNPD) refers to the part of a float’s time series from which valid and despiked SP (after removing the artificial 5 dbar) reads continuously zero without reverting back to positive values or containing any occasional positive values.

#### `qc:p045:s3.3.2:02:954fd956` (both)
QC p.45, 3.3.2 Truncated Negative Pressure Drift (TNPD) in APEX floats

> The continuous valid zero-reading period needs to span at least 6 months, preferably longer. This captures the microleakers whose oil leak rates are fastest and allows for seasonal variability from half of an annual cycle when surface pressure values may read just below zero. For floats whose useful life is less than 6 months or when the continuous valid zero-reading period is shorter than 6 months, the qualifying time span is at the PI’s discretion. Examples (a) to (d) below illustrate some cases that should or should not be classified as TNPD. Please note that in all of the following schematic examples, SP represents valid and despiked values (after removing the artificial 5 dbar). Example (a). 100% of the time series is TNPD.

#### `qc:p049:s3.3.2:13:c9fd6c8b` (draft only)
QC p.49, 3.3.2 Truncated Negative Pressure Drift (TNPD) in APEX floats

> All TNPD data should receive a standard label in SCIENTIFIC_CALIB_COMMENT in the Argo single-cycle netcdf files, in the dimension corresponding to PRES. The standard label consists of the character string “TNPD: APEX float that truncated negative pressure drift”. The delayed-mode operator may append to the end of this character string any other comments regarding PRES that he/she wishes to make. For the portion of the time series that contains occasional valid positive SP readings (Example b), it is the PI’s decision, based on the frequency of occurrence of the valid positive SP readings, on whether or not to adjust those profiles.

## c20 (partial)

**Question:** What is a GDAC and what does it distribute?

**Draft:** um:p099:s7.6:00

**Blind:** um:p090:s4:00, um:p099:s7.6:00

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `um:p090:s4:00:0be4cf1e` (blind only)
UM p.90, 4 Data access

> The whole Argo data set is available in real time and delayed mode from the global data centres (GDACs). The FTP addresses are: ● ftp://ftp.ifremer.fr/ifremer/argo The whole Argo dataset is available in a one click download from Argo DOI (monthly updated) ● https://doi.org/10.17882/42182 The GDACs internet addresses are: ● http://www.usgodae.org/argo/argo.html ● http://www.argodatamgt.org The 2 GDACs offer the same data set that is mirrored in real time. More on GDACs organization:

#### `um:p099:s7.6:00:a8a43d8c` (both)
UM p.99, 7.6 Global Data Assembly Centre (GDAC)

> The GDAC distributes the best copy of the data files. When a higher quality data file (e.g. calibrated data) is available, it replaces the previous version of the data file.

## c21 (partial)

**Question:** What does a DAC do in Argo data management?

**Draft:** um:p099:s7.7:00

**Blind:** um:p097:s6.1:00, um:p099:s7.7:00

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `um:p097:s6.1:00:c5d2de28` (blind only)
UM p.97, 6.1 File submission from DAC to GDACs

> Each DAC regularly submits all its new files to both USGODAE and Coriolis GDACs. On both GDACs, each DAC has an ftp account with: ● a submit directory to submit files; ● a reject directory that contains the submitted files that were rejected by GDACs files format checker. Seven types of files are accepted on GDAC: ● A float metadata file ● A float trajectory file ● A float technical data file ● A float’s cycle file ● The DAC’s geylist ● A removal file ● A compressed file containing a series of above files Each GDAC checks the file format. If agreed, the file is pushed on the GDAC ftp server or processed. Otherwise, the file is moved in the reject directory, an error message is sent to the DAC contact point.

#### `um:p099:s7.7:00:f2c7af0d` (both)
UM p.99, 7.7 Data Assembly Centre (DAC)

> The DAC assembles Argo files and delivers these to the two Global Data Assembly Centers (GDACs).

## c22 (partial)

**Question:** What is the WMO Global Telecommunication System (GTS)?

**Draft:** um:p099:s7.8:00

**Blind:** um:p092:s4.2:00, um:p099:s7.8:00

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `um:p092:s4.2:00:43e6f72e` (blind only)
UM p.92, 4.2 Other data sources

> All Argo data are available from Argo GDACs (Global data centres). Most Argo data are also available from GTS (Global Telecommunication System), a network operated by WMO (World Meteorological Organization). Argo profiles data are distributed on GTS as BUFR messages with template n° 3-15-003. The description of these format is available from the WMO web site (https://public.wmo.int)

#### `um:p099:s7.8:00:65b85f2d` (both)
UM p.99, 7.8 GTS

> WMO's Global Telecommunication System (GTS) is the communications and data management component that allows the World Weather Watch (WWW) to operate through the collection and distribution of information critical to its processes. WMO: World Meteorological Organization

## c23 (partial)

**Question:** What does the Frozen profile test detect, and what typical differences between profiles does it assume?

**Draft:** qc:p016:s2.1.2:25

**Blind:** qc:p016:s2.1.2:25, qc:p017:s2.1.2:26, qc:p017:s2.1.2:27

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p016:s2.1.2:25:49d29538` (both)
QC p.16, 2.1.2 Quality control tests on vertical profiles

> Frozen profile test This test is used to detect a float that reproduces the same profile (with very small deviations) repeatedly. Typically, the differences between two profiles are of the order of 0.001 psu for salinity and of the order of 0.01°C for temperature. A). Derive temperature and salinity profiles by averaging the original profiles to get mean values for each profile in 50 dbar slabs (T_prof, T_previous_prof; S_prof, S_previous_prof). This is necessary because the floats do not sample at the same level for each profile.

#### `qc:p017:s2.1.2:26:9d0b89b3` (blind only)
QC p.17, 2.1.2 Quality control tests on vertical profiles

> B). Obtain absolute values of the difference between the averaged temperature and salinity profiles as follows: • deltaT = abs(T_prof − T_previous_prof) • deltaS = abs(S_prof − S_previous_prof) C). Find the maximum, minimum and mean of the absolute values of the averaged differences between profiles for temperature and salinity: • mean(deltaT), max(deltaT), min(deltaT) • mean(deltaS), max(deltaS), min(deltaS) D). To fail the test, require that:

#### `qc:p017:s2.1.2:27:a7714419` (blind only)
QC p.17, 2.1.2 Quality control tests on vertical profiles

> • max(deltaT) < 0.3°C • min(deltaT) < 0.001°C • mean(deltaT) < 0.02°C • max(deltaS) < 0.3 psu • min(deltaS) < 0.001 psu • mean(deltaS) < 0.004 psu Action: If a profile fails this test, all measurements from the profile are flagged as bad data (‘4’). If a float fails this test on 5 consecutive cycles, it is inserted in the exclusion list.

## c25 (partial)

**Question:** How is PRESSURE_THRESHOLD defined in the Deepest pressure test?

**Draft:** qc:p017:s2.1.2:28, qc:p017:s2.1.2:29

**Blind:** qc:p017:s2.1.2:28

**Recommendation:** Keep the draft-only chunk: it holds the threshold value table.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p017:s2.1.2:28:d28ebd45` (both)
QC p.17, 2.1.2 Quality control tests on vertical profiles

> Test 19. Deepest pressure test This test requires that a profile has pressures that are not greater than a pressure threshold, where PRESSURE_THRESHOLD = CONFIG_ProfilePressure_dbar + tolerance. The tolerance is a percentage of CONFIG_ProfilePressure_dbar, where the percentage decreases linearly from 150% at CONFIG_ProfilePressure_dbar = 10 dbar, to 10% at CONFIG_ProfilePressure_dbar = 1000 dbar. For CONFIG_ProfilePressure_dbar > 1000 dbar, the tolerance is 100 dbar. The varying threshold is to allow for floats having difficulties to stabilize precisely at shallower pressures.

#### `qc:p017:s2.1.2:29:9fe001d9` (draft only)
QC p.17, 2.1.2 Quality control tests on vertical profiles

> The value of CONFIG_ProfilePressure_dbar comes from the meta.nc file of the float. DACs are reminded to check that these records are correct; otherwise, profiles will fail or pass this test erroneously.
> Action: When PRES > PRESSURE_THRESHOLD, those pressures and their corresponding temperature and salinity measurements should be flagged with PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'.
> The following table provides the various pressure threshold values.
> CONFIG_ProfilePressure_dbar 10 20 30 40 50
> percentage (%) 150.00 148.59 147.17 145.76 144.34
> tolerance (dbar) 15.00 29.72 44.15 58.30 72.17

## c26 (partial)

**Question:** How do the scientists tell that a sensor has slowly gone off over time rather than the ocean simply changing?

**Draft:** qc:p052:s3.5.3:01, qc:p053:s3.5.3:05, qc:p054:s3.5.3:06, qc:p061:s3.6.1:00

**Blind:** qc:p052:s3.5.3:00, qc:p052:s3.5.3:01, qc:p053:s3.5.3:05, qc:p054:s3.5.3:06, qc:p054:s3.5.3:07, qc:p061:s3.6.1:00

**Recommendation:** Add the chunk on the salinity-difference trend. Skip the contact-list chunk.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p052:s3.5.3:00:86065709` (blind only)
QC p.52, 3.5.3 Evaluating salinity sensor drift and offset

> The free-moving nature of profiling floats means that most float salinity measurements are without accompanying in-situ “ground truth” data for absolute calibration (such as those afforded by shipboard CTD measurements). Therefore, Argo delayed-mode procedures for checking salinity sensor calibration drift and offset rely on reference datasets and linear regression analysis. However, since the ocean has inherent spatial and temporal variabilities, these adjustments are subject to uncertainties. Users should include the supplied error estimates in their usage of Argo delayed-mode salinity data. Sensor calibration drift and offset can be identified in the trend of DS over time, where DS is the difference in salinity between float-measured values and objective estimates.

#### `qc:p052:s3.5.3:01:e6e5390e` (both)
QC p.52, 3.5.3 Evaluating salinity sensor drift and offset

> If ΔS = a + bt, where t is time, then a is the offset and b is the drift rate. Note that these drifts and offsets can be sensor-related, or they can be real ocean events that appear like sensor drifts and offsets. Evaluation by ocean salinity experts is needed to distinguish between sensor errors and real ocean events.

#### `qc:p053:s3.5.3:05:ed73f799` (both)
QC p.53, 3.5.3 Evaluating salinity sensor drift and offset

> An estimate of DS is also computed by least squares fit. Delayed-mode operators should determine if the differences are due to sensor problems or real ocean features such as eddies, fronts, water mass boundaries, and natural ocean changes. Care should be taken to not confuse real ocean events with sensor drift and offset. This is done by inspecting as long a float time series as possible, and by evaluating other independent information.

#### `qc:p054:s3.5.3:06:b316bf87` (both)
QC p.54, 3.5.3 Evaluating salinity sensor drift and offset

> Some of the diagnostic tools are: • Inspecting the trend of DS over time. Trends that reverse directions, or oscillate, are difficult to explain in terms of systematic sensor malfunction. These are often caused by the float sampling oceanographic features (e.g. eddies, fronts, etc.) that are not adequately described in the reference database. • Visually checking the float migration path with reference to oceanographic features such as eddies and fronts that can introduce complications to the objective maps. • Inspecting contour plots of float salinity anomaly time series versus pressure. Systematic sensor malfunction should show up as salinity anomalies over several water masses. • Using other independent oceanographic atlases to anticipate water mass changes along the float migration path that can be misinterpreted as sensor drift.

#### `qc:p054:s3.5.3:07:8b28724e` (blind only)
QC p.54, 3.5.3 Evaluating salinity sensor drift and offset

> • Cross-checking with nearby good Argo floats. • Here is a list of Argo DMQC regional experts you can contact: http://www.argodatamgt.org/DMQC/Mentors-for-Argo-CTD

#### `qc:p061:s3.6.1:00:b556f6b6` (both)
QC p.61, 3.6.1 Do not confuse natural variability with sensor drift

> Salinity sensor drift in profiling float data is diagnosed by comparing time series of float data to nearby reference data. The comparisons are best done on isotherms that have the least salinity variability. These are usually deep isotherms where water masses have relatively uniform salinity ranges that are stable over time. Ideally (even though this is not always possible), sensor drift should be diagnosed by examining multiple water masses, or multiple isotherms, so that natural variability in one water mass is not misinterpreted as sensor drift. Natural variability can include floats moving to another area with different water masses, or floats crossing oceanic fronts and eddies, or temporal variability in the reference data, etc. Tips:

## c27 (partial)

**Question:** Why would a float report one reading that jumps far out of line with the readings just above and below it, and how do the checks decide it is wrong?

**Draft:** qc:p013:s2.1.2:10, qc:p013:s2.1.2:11, qc:p013:s2.1.2:12

**Blind:** qc:p013:s2.1.2:10, qc:p013:s2.1.2:11, qc:p013:s2.1.2:12, qc:p018:s2.1.2:32, qc:p061:s3.6:00

**Recommendation:** Keep the draft, so it stays matched with c11. The alternative adds the MEDD spike test and the trapped-particle cause and splits the pair.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p013:s2.1.2:10:7e6108c3` (both)
QC p.13, 2.1.2 Quality control tests on vertical profiles

> If a pressure value fails this test with PRES_reversal = 20 dbar, that pressure value should be flagged as bad with PRES_QC = ‘4’. For near-surface profiles, this test should be run from the deepest pressure to the shallowest pressure. For all other profiles, this test should be run from the middle of the profile to the shallowest pressure, and from the middle of the profile to the deepest pressure. The middle of the profile is the pressure at length(profile)/2. Action: If a PRES value fails this test with PRES_reversal = 20 dbar, then that PRES value should be flagged as bad data (PRES_QC = ’4’). Test 9. Spike test The difference between sequential measurements, where one measurement is significantly different from adjacent ones, is a spike in both size and gradient.

#### `qc:p013:s2.1.2:11:5e78895a` (both)
QC p.13, 2.1.2 Quality control tests on vertical profiles

> This test does not consider differences in pressure, but assumes a sampling that adequately reproduces changes in temperature and salinity with pressure. The algorithm is used on vertical profiles of temperature and salinity. Test value = | V2 − (V3 + V1)/2 | − | (V3 − V1) / 2 | where V2 is the measurement being tested, and V1 and V3 are the values above and below. Temperature: The V2 value is flagged when • the test value exceeds 6.0°C for pressures less than 500 dbar, or • the test value exceeds 2.0°C for pressures greater than or equal to 500 dbar. Salinity:

#### `qc:p013:s2.1.2:12:578ee91e` (both)
QC p.13, 2.1.2 Quality control tests on vertical profiles

> The V2 value is flagged when • the test value exceeds 0.9 psu for pressures less than 500 dbar, or • the test value exceeds 0.3 psu for pressures greater than or equal to 500 dbar. Action: If the value V2 fails this test, it should be flagged as bad data (‘4’). If temperature and salinity values at the same pressure both fail this test, both values should be flagged as bad data (‘4’).

#### `qc:p018:s2.1.2:32:c83359ba` (blind only)
QC p.18, 2.1.2 Quality control tests on vertical profiles

> Test 25. MEDian with a Distance (MEDD) test This test is a set of algorithms based on three main steps: • First, the computation of a sliding median with some customizations. • Then, limits are computed that are at relative 2-dimensional distance d from the median. • Finally, these limits are also computed for the density profile. There is a spike if both the density profile and the temperature or salinity profile are out of limits. If there is no conductivity sensor, then the spikes in temperature are evaluated using a bigger d value. Detailed specifications and Matlab codes for this test can be found on: https://github.com/ArgoRTQC/matlab_MEDD Action: Temperature and salinity values that fail this test should be flagged as bad data ('4').

#### `qc:p061:s3.6:00:837bed14` (blind only)
QC p.61, 3.6 Best practices and examples on how to treat salinity sensor drift in delayed-mode

> This section provides some examples on how to treat float salinity data that are affected by sensor drift in order to produce optimal adjustment in delayed-mode. More regional examples can be found in "DMQC Cookbook for core Argo parameters" (http://doi.org/10.13155/78994). Sensor drift is the temporal drift of measurements caused by physical changes in the sensor that progress over time. In addition to sensor drift, measurements can also be affected by random irregularities, such as spikes, that are caused by trapped particles or contamination, but these will usually clear with time. Please refer to Section 3.5 for the complete set of Argo delayed-mode procedures for salinity.

## c31 (partial)

**Question:** What goes wrong with the saltiness readings when a float passes through a sharp change in water temperature?

**Draft:** qc:p052:s3.5.1:00, qc:p052:s3.5.1:01

**Blind:** qc:p052:s3.5.1:00

**Recommendation:** Drop the draft-only chunk: it says to correct the error, not what goes wrong.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p052:s3.5.1:00:0c598dde` (both)
QC p.52, 3.5.1 Conductivity cell thermal inertia correction

> The conductivity cell thermal inertia error is a dynamic error that is due to the CTD sampling through a temperature gradient. Salinity reported immediately after a float has crossed a strong temperature gradient can be in error, as the thermal inertia in the flow duct can alter the temperature of water entering the conductivity cell, thus inducing a conductivity error. This salinity error can exceed 0.01 (PSS-78) for strong thermal gradients, and can result in unstable fresh spikes at the base of the mixed layer. This salinity error can be corrected if the ascent rate of the float is known. A correction algorithm for Sea-Bird CTDs, based on Johnson et al. (2007), is available at http://github.com/ArgoDMQC/celltm. Please refer questions to Dr.

#### `qc:p052:s3.5.1:01:3a67de7f` (draft only)
QC p.52, 3.5.1 Conductivity cell thermal inertia correction

> Greg Johnson at NOAA/PMEL (email: Gregory.C.Johnson@noaa.gov). Delayed-mode operators should attempt to estimate the ascent rate of the float if possible (see Appendix 6.8), and correct for the conductivity cell thermal inertia error.

## c33 (partial)

**Question:** Can a later check make a bad-data mark less severe than an earlier check set it?

**Draft:** qc:p020:s2.1.4:00, qc:p109:s6.1:05

**Blind:** qc:p020:s2.1.4:00, qc:p042:s3.1:00, qc:p109:s6.1:05

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p020:s2.1.4:00:fc93a753` (both)
QC p.20, 2.1.4 Quality control flag application policy

> The following are some general rules on how to apply QC flags. (a). The QC flag value assigned by a test cannot override a higher value from a previous test. Example: a QC flag ‘4’ (bad data) set by the Exclusion List Test cannot be decreased to QC flag ‘3’ (bad data that are potentially correctable) set by the Gross Salinity or Temperature Sensor Drift Test. (b). Because salinity (PSAL) is calculated from temperature (TEMP) and conductivity (CNDC), if temperature is flagged ‘4’ (or ‘3’), then salinity is flagged ‘4’ (or ‘3’). For floats where CNDC values are reported, CNDC_QC = PSAL_QC. (c).

#### `qc:p042:s3.1:00:66e02cfa` (blind only)
QC p.42, 3.1 Editing raw QC flags in delayed-mode

> The QC flags determined in delayed-mode should replace those determined in real-time. This is because some bad data cannot be detected by the real-time tests, and some good data can be identified wrongly as bad by the real-time tests. For vertical profile data in PARAM, where PARAM = PRES, TEMP, PSAL and CNDC, delayed-mode operators should examine them for pointwise errors (such as spikes) and flag them appropriately. If an error is identified, both PARAM_QC and PARAM_ADJUSTED_QC should record ‘4’. Conversely, if good data have been identified wrongly as bad by the real-time tests, then both PARAM_QC and PARAM_ADJUSTED_QC should record ‘1’.

#### `qc:p109:s6.1:05:9f1c7f7c` (both)
QC p.109, 6.1 Reference Table 2: Argo quality control flag scale

> During real-time processing, when multiple QC tests are applied to the data, the QC flag assigned by a QC test cannot override a higher order flag. For example, a QC flag '4' assigned by a QC test cannot be decreased to '3' by another QC test. The QC flag order is: '4' > '3' > '5' or '8' > '2' > '1'. (e). For error estimates of the adjusted data, please refer to the parameter's <PARAM>_ADJUSTED_ERROR in the profile files. For error estimates of the unadjusted raw data, please refer to PARAMETER_ACCURACY in the meta files, or the relevant BGCArgo DAC processing cookbooks.

## c34 (partial)

**Question:** How fast is too fast for a drifting float to plausibly have moved between two fixes?

**Draft:** qc:p012:s2.1.2:04

**Blind:** qc:p012:s2.1.2:04, qc:p092:s4:02, qc:p095:s4:12

**Recommendation:** Add the trajectory speed test. Skip the Argos position test, a different test, so the pair with c07 stays matched.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p012:s2.1.2:04:7d25c5f4` (both)
QC p.12, 2.1.2 Quality control tests on vertical profiles

> Test 5. Impossible speed test Drift speeds for floats can be generated by using the positions and times of the floats when they are at the sea surface and between profiles. In all cases we would not expect the drift speed to exceed 3 ms−1. If it does, it means either the positions or times are bad data, or a float is mislabeled. Using the multiple positions that are normally available for a float while at the sea surface, it is often possible to isolate the one position or time that is in error. Action: If an acceptable position and time can be used from the available suite, then the data can be distributed on the GTS. Otherwise, the position, the time, or both, should be flagged as bad data (‘4’), and the data from the profile should be distributed on the GTS. (Note:

#### `qc:p092:s4:02:49f1f949` (blind only)
QC p.92, 4 Real-time procedures on trajectory file data

> Use can be made of any topography/bathymetry file that allows an automatic test to check if a position is located on land. We suggest the use of at least the 5-minute bathymetry file that is generally available. This is commonly called ETOPO5/TerrainBase and can be downloaded from: https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ngdc.mgg.dem:3141 Action: If a position cannot be located in an ocean, the position should be flagged as bad data (‘4’). Test 5. Impossible speed test Drift speeds for floats can be generated given the positions and times of the floats when they are at the surface and between profiles. In all cases we would not expect the drift speed to exceed 3 ms−1.

#### `qc:p095:s4:12:96f6c6a5` (blind only)
QC p.95, 4 Real-time procedures on trajectory file data

> (i) the float speed along the segment exceeds 3 m s−1, and (ii) the length of the segment is longer than the critical error length, defined as 1.0 ´ ErA2 + ErB 2 where ErA2 and ErB2 are the radii of position error of the ARGOS system (150m, 350m, and 1000m for ARGOS class 3, 2, and 1 respectively) at A and B respectively. B). If a segment is not considered questionable, then both positions A and B are good. C). If a segment is considered questionable, then: • if the ARGOS class at A and B are different, then the position with the less accurate ARGOS class is flagged as ‘3’;

## c35 (partial)

**Question:** What check catches a float that keeps sending back the same profile over and over?

**Draft:** qc:p016:s2.1.2:25

**Blind:** qc:p016:s2.1.2:25, qc:p017:s2.1.2:26, qc:p017:s2.1.2:27

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p016:s2.1.2:25:49d29538` (both)
QC p.16, 2.1.2 Quality control tests on vertical profiles

> Frozen profile test This test is used to detect a float that reproduces the same profile (with very small deviations) repeatedly. Typically, the differences between two profiles are of the order of 0.001 psu for salinity and of the order of 0.01°C for temperature. A). Derive temperature and salinity profiles by averaging the original profiles to get mean values for each profile in 50 dbar slabs (T_prof, T_previous_prof; S_prof, S_previous_prof). This is necessary because the floats do not sample at the same level for each profile.

#### `qc:p017:s2.1.2:26:9d0b89b3` (blind only)
QC p.17, 2.1.2 Quality control tests on vertical profiles

> B). Obtain absolute values of the difference between the averaged temperature and salinity profiles as follows: • deltaT = abs(T_prof − T_previous_prof) • deltaS = abs(S_prof − S_previous_prof) C). Find the maximum, minimum and mean of the absolute values of the averaged differences between profiles for temperature and salinity: • mean(deltaT), max(deltaT), min(deltaT) • mean(deltaS), max(deltaS), min(deltaS) D). To fail the test, require that:

#### `qc:p017:s2.1.2:27:a7714419` (blind only)
QC p.17, 2.1.2 Quality control tests on vertical profiles

> • max(deltaT) < 0.3°C • min(deltaT) < 0.001°C • mean(deltaT) < 0.02°C • max(deltaS) < 0.3 psu • min(deltaS) < 0.001 psu • mean(deltaS) < 0.004 psu Action: If a profile fails this test, all measurements from the profile are flagged as bad data (‘4’). If a float fails this test on 5 consecutive cycles, it is inserted in the exclusion list.

## c36 (partial)

**Question:** How far above the sea surface can a pressure reading be before it is thrown out?

**Draft:** qc:p012:s2.1.2:05, qc:p012:s2.1.2:06

**Blind:** qc:p012:s2.1.2:05, qc:p012:s2.1.2:06, qc:p093:s4:04, qc:p093:s4:05

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p012:s2.1.2:05:4cbc556b` (both)
QC p.12, 2.1.2 Quality control tests on vertical profiles

> Floats that use the ARGOS system to obtain positions can use Test 20 in Section 4.) Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the ocean. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 psu. Action:

#### `qc:p012:s2.1.2:06:3021c030` (both)
QC p.12, 2.1.2 Quality control tests on vertical profiles

> If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'. If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 psu, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified.

#### `qc:p093:s4:04:abe30eeb` (blind only)
QC p.93, 4 Real-time procedures on trajectory file data

> Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the oceans. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 PSU. Action: If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'.

#### `qc:p093:s4:05:1f909b15` (blind only)
QC p.93, 4 Real-time procedures on trajectory file data

> If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 PSU, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified. In this case, specific ranges for observations from the Mediterranean Sea and the Red Sea further restrict what are considered sensible values. The Red Sea is defined by the region 10N, 40E; 20N, 50E; 30N, 30E; 10N, 40E.

## c38 (partial)

**Question:** How do the data files get from the national centres to the two worldwide archives?

**Draft:** um:p097:s6.1:00, um:p099:s7.7:00

**Blind:** um:p097:s6.1:00, um:p098:s6.3:00

**Recommendation:** Add the compressed-file submission chunk. Drop the glossary line, which does not say how.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `um:p097:s6.1:00:c5d2de28` (both)
UM p.97, 6.1 File submission from DAC to GDACs

> Each DAC regularly submits all its new files to both USGODAE and Coriolis GDACs. On both GDACs, each DAC has an ftp account with: ● a submit directory to submit files; ● a reject directory that contains the submitted files that were rejected by GDACs files format checker. Seven types of files are accepted on GDAC: ● A float metadata file ● A float trajectory file ● A float technical data file ● A float’s cycle file ● The DAC’s geylist ● A removal file ● A compressed file containing a series of above files Each GDAC checks the file format. If agreed, the file is pushed on the GDAC ftp server or processed. Otherwise, the file is moved in the reject directory, an error message is sent to the DAC contact point.

#### `um:p098:s6.3:00:e74cb77b` (blind only)
UM p.98, 6.3 Compressed files data submission

> A DAC can push to GDAC a compressed file containing a series of files. The GDAC will process all its content. This is useful to submit an important batch of files (example : delayed mode data). The compressed file is a tar-ed file or directory compressed with gzip. Compressed file naming convention XXX.tar.gz ● XXX : the compressed file name, with no specific requirement ● tar : tar suffix ● gz : gzip suffix Example: coriolis-201210-DelayedMode.tar.gz

#### `um:p099:s7.7:00:f2c7af0d` (draft only)
UM p.99, 7.7 Data Assembly Centre (DAC)

> The DAC assembles Argo files and delivers these to the two Global Data Assembly Centers (GDACs).

## c39 (partial)

**Question:** What naming pattern do the files on the public servers follow?

**Draft:** um:p090:s4.1:01, um:p090:s4.1:02, um:p090:s4.1:03

**Blind:** um:p090:s4.1:01, um:p090:s4.1:02, um:p090:s4.1:03, um:p091:s4.1.2:00, um:p091:s4.1.2:01, um:p091:s4.1.2:02, um:p091:s4.1.2:03, um:p092:s4.1.5:00

**Recommendation:** Add the four naming-pattern chunks. Skip p092, whose body text has no pattern.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `um:p090:s4.1:01:5c8e46d8` (both)
UM p.90, 4.1 File naming convention on GDACs

> 4.1.1 Core-Argo individual profile files The individual profile files are provided by the DACs (Data Assembly Centres). The core-Argo profile files contain the core parameters provided by a float: pressure, temperature, salinity, conductivity (PRES, TEMP, PSAL, CNDC). All additional parameters are managed in B-Argo data files (see §0). For floats that collect no more than 1 ascending and 1 descending profile per cycle the file names for individual profiles are <R/D><FloatWmoID>_<XXX><D>.nc where : ● The initial R indicates Real-Time data, the initial D indicates Delayed-Mode data ● XXX is the cycle number ● The second D indicates a descending profile (profiles without this D are collected during ascent).

#### `um:p090:s4.1:02:1e965037` (both)
UM p.90, 4.1 File naming convention on GDACs

> Note on <XXX> cycle numbers greater than 999 When float reports a cycle greater than 999, the cycle number appears as 4 digits in the file name. Examples: R5902319_999.nc, R5902319_1000.nc
> Note on <R/D> in profile file name

#### `um:p090:s4.1:03:271d8c41` (both)
UM p.90, 4.1 File naming convention on GDACs

> Note on <R/D> in profile file name
> ● For core-files, the file name mode follows DATA_MODE in N_PROF = 1, which is the primary Argo CTD profile. Hence a 'R'-core file becomes a 'D'-core file only when DATA_MODE(1) = 'D'. This file naming rule ensures that the integrity of the core Argo program is not affected by various miscellaneous secondary samplings. ● For b-files and GDAC merged-files, when any DATA_MODE(N_PROF) changes to 'D', the file name mode changes to 'D'. This is because b-files and GDAC merged-files contain biogeochemical data, which can receive delayed-mode adjustments at different times.

#### `um:p091:s4.1.2:00:eafaa363` (blind only)
UM p.91, 4.1.2 B-Argo data file

> 4.1.2.1 4.1.2.1 B-Argo individual profile file A B-Argo profile file contains all the parameters from a float, except the core-Argo parameters temperature, salinity, conductivity (TEMP, PSAL, CNDC). A float that performs only CTD measurements does not have B-Argo data files. File naming convention B<R/D><FloatWmoID>_<XXX><D>.nc ● B : B-Argo file prefix ● <R/D><FloatWmoID>_<XXX><D>.nc : identical to Core-Argo file naming convention Examples:

#### `um:p091:s4.1.2:01:68f904ad` (blind only)
UM p.91, 4.1.2 B-Argo data file

> BR1900045_083.nc, BR1900045_083D.nc, BD1900045_003.nc When float reports a cycle greater than 999, the cycle number appears as 4 digits in the file name. 4.1.2.2 4.1.2.2 BGC-Argo individual synthetic profile file To facilitate the use of BGC-Argo data, the GDAC merges each BGC-Argo file with its corresponding Core-Argo data file.

#### `um:p091:s4.1.2:02:83025142` (blind only)
UM p.91, 4.1.2 B-Argo data file

> The BGC-Argo synthetic profiles are documented in http://dx.doi.org/10.13155/55637 The synthetic file contains the core-Argo and BGC-Argo parameters listed on reference table 3 (https://vocab.nerc.ac.uk/collection/R03/). The intermediate parameters are ignored by the synthetic files. File naming convention S<R/D><FloatWmoID>_<XXX><D>.nc ● S: synthetic BGC-Argo file prefix ● <R/D><FloatWmoID>_<XXX><D>.nc : identical to Core-Argo file naming convention Examples:

#### `um:p091:s4.1.2:03:aea6acdd` (blind only)
UM p.91, 4.1.2 B-Argo data file

> SR1900045_083.nc, SR1900045_083D.nc, SD1900045_003.nc
> 4.1.3 Argo trajectory data file The Argo trajectory files contain the core and BGC parameters provided by a float. <FloatWmoID>_<R/D>traj.nc ● R: real-time data ● D: delayed-mode data Examples 1900045_Rtraj.nc: real-time trajectory from float 1900045 1900045_Dtraj.nc: delayed-mode trajectory from float 1900045

#### `um:p092:s4.1.5:00:948ef76f` (blind only)
UM p.92, 4.1.5 Technical Data file ● <FloatWmoID>_tech.nc Example : 1900045_tech.nc

> 4.1.6 Auxiliary data files Auxiliary files are used for data and metadata that are not (yet) standardized among the Argo community. They typically contain data from new types of sensors or floats. Auxiliary data file format is NOT regulated, they are distributed on GDAC ftp server in the “aux” directory that is parallel to the “dac” directory. The float metadata file in the ‘dac’ directory includes a text in the SPECIAL_FEATURES variable to indicate that there is additional data in the auxiliary directory and the nature of that data. PIs are encouraged to use a file format that is easily readable – either NetCDF or ASCII that mimics the Argo data format version 3.1 if possible.

## c40 (partial)

**Question:** Why does a poison used to keep the sensors clean sometimes make the first few profiles read too fresh?

**Draft:** qc:p112:s6.4:00, qc:p112:s6.4:01

**Blind:** qc:p112:s6.4:00

**Recommendation:** Drop the draft-only chunk: it covers pollution and drift, not the biocide.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p112:s6.4:00:a59804f6` (both)
QC p.112, 6.4 Common instrument errors and failure modes

> This section describes some common instrument errors and failure modes that will cause error in float measurements. 1. TBTO leakage TBTO (tributyltinoxide) is a wide spectrum poison that is used to protect conductivity cells from biofouling. However, accidental leakage of TBTO onto the conductivity cells can occur, but it usually gets washed off within the first few profiles. This will result in fresh salinity offsets in float data that gradually return to normal. Delayed-mode analysts should pay special attention to salinity data at the beginning of the float’s life because TBTO leakage usually affects the first few CTD profiles after deployment before the contamination gets washed off. 2. Pollution/contamination events Any pollution or contamination on the conductivity cell will result in erroneously fresh salinity measurements.

#### `qc:p112:s6.4:01:b77fb5c7` (draft only)
QC p.112, 6.4 Common instrument errors and failure modes

> When pollution washes off, reversal of sensor drift trend can occur. Delayed-mode analysts need to be careful in splitting the float time series in such cases. 3. Ablation events Any ablation of the conductivity cell, such as etching, scouring, or dissolution of the glass surface, will result in erroneously salty salinity measurements. 4. Conductivity cell geometry changes The geometry of conductivity cells can change, thus causing electrodes to change distance. This will result in either an increase or a decrease in salinity values. 5. Conductivity cell circuit changes The circuit within the conductivity cell contains capacitors and resistors. Changes to any of these electrical components will affect electrical conductivity and thus will give erroneous (fresh or salty) salinity measurements. Electrical complication can result in sensor drifts that have varying drift rates (e.g.

## c41 (partial)

**Question:** How are the rising speeds of floats worked out for correcting the readings?

**Draft:** qc:p118:s6.8:00, qc:p118:s6.8:01

**Blind:** qc:p118:s6.8:00, qc:p118:s6.8:01, qc:p118:s6.8:02, qc:p118:s6.8:03, qc:p118:s6.8:04

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p118:s6.8:00:313c6b19` (both)
QC p.118, 6.8 How to estimate float ascent rates

> For various sensor response corrections (e.g. the conductivity cell thermal inertia correction), the float ascent rate, or the elapsed time at each measurement since the start of the vertical profile (elptime, in seconds), needs to be estimated for different models of floats. When timing information is available, elptime can be obtained directly, or via interpolation. When timing information is not available, elptime will need to be estimated by other means. Here are some methods to estimate elptime per float type.
> APEX and NAVIS floats
> Most APEX and NAVIS floats do not return timing information with their vertical profiles,
> but those that return bin-averaged data also report the number of samples in each pressure bin.
> These are stored as an intermediate parameter NB_SAMPLE_CTD in the core R and D files.

#### `qc:p118:s6.8:01:42daafee` (both)
QC p.118, 6.8 How to estimate float ascent rates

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

#### `qc:p118:s6.8:02:1c6963cd` (blind only)
QC p.118, 6.8 How to estimate float ascent rates

> SOLO floats
> a) SIO SOLO with Argos: The SIO SOLO pumps all oil into the external bladder at the base of the profile. Thus, the rise rate is high at the base of the profile and decreases through the thermocline and to the surface. There are no mid-depth buoyancy adjustments keeping the rise rate within a range. Timing data are not returned by the float and must be estimated by using the estimated float buoyancy and the total time that the CTD is sampling during the profile phase. Part of DMQC of the float is to estimate the primary and secondary measurement code timing. When an estimate is possible, it can be found in the Dtraj file.

#### `qc:p118:s6.8:03:da497ac7` (blind only)
QC p.118, 6.8 How to estimate float ascent rates

> b) SIO SOLO, SOLOII with Iridium: The SIO SOLOII and MRV S2A models are similar. During profile, these floats attempt to maintain a rise rate range, adding buoyancy at the start of profile and mid-depth when the rise rate falls below a threshold value. The floats sample pressure-time pairs occasionally during the profile to estimate whether a buoyancy increase is needed. Thus, the rise rate for these floats can be a saw-tooth pattern. The pressure-time data can be found in the Rtraj and Dtraj files (identified with a MEASUREMENT_CODE of 589 or 590). Timing for individual profile levels can be interpolated from these pressure-time pairs, and difference from the start of profile (MEASUREMENT_CODE=500).
> PROVOR floats

#### `qc:p118:s6.8:04:a8eb24e7` (blind only)
QC p.118, 6.8 How to estimate float ascent rates

> PROVOR floats
> Some PROVOR floats send back sparse timing information at only a few levels of the vertical profile, and these are stored in the Rtraj and Dtraj files. Other PROVOR floats send back full timing information for all profile observations, and these are stored as an intermediate parameter MTIME. For details, please refer to "Processing BGC-Argo measurement timing information at the DAC level", http://dx.doi.org/10.13155/47998.

## c42 (partial)

**Question:** How are readings taken close to the surface checked differently because the pump is off there?

**Draft:** qc:p027:s2.5:00, qc:p028:s2.5:03, qc:p029:s2.5:07

**Blind:** qc:p027:s2.5:00, qc:p028:s2.5:03, qc:p028:s2.5:04, qc:p028:s2.5:05, qc:p028:s2.5:06

**Recommendation:** Add two per-float chunks. Drop the air/water test (not about the pump). Skip p028:06, which I marked as a near-miss.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p027:s2.5:00:6965e434` (both)
QC p.27, 2.5 Real-time quality control tests on near-surface data

> The near-surface data described in this section are specialised data that are collected with vertical sampling methods that are different from the primary CTD profiles. For most profiling floats, the CTD pump is normally switched off at around 5 dbar during ascent to avoid contamination of the conductivity cell. Several float types continue to sample up to the sea surface (with the pump off, or with the pump on closer to the sea surface) or carry auxiliary modules for high-resolution near-surface sampling. These specialised near-surface data are focused on the top 5 dbar of the ocean. They may extend deeper than 5 dbar so as to overlap with the primary CTD profiles for the purpose of cross-calibration.

#### `qc:p028:s2.5:03:ff6db12a` (both)
QC p.28, 2.5 Real-time quality control tests on near-surface data

> Test 21. Near-surface unpumped data test While unpumped temperature data from the primary CTD are of good quality, unpumped salinity data from the primary CTD are of dubious quality because the flow rate through the conductivity cell is wrong when the pump is switched off. This test specifies that unpumped (or partially pumped) salinity data returned by the primary CTD should be flagged as “probably bad data” in real-time. Action: Unpumped (or partially pumped) salinity data returned by the primary CTD are flagged as “probably bad data” in real-time. That is, PSAL_QC = ‘3’. (a).

#### `qc:p028:s2.5:04:57981cf0` (blind only)
QC p.28, 2.5 Real-time quality control tests on near-surface data

> PROVOR/ARVOR (bin-averaged data) Data returned by some PROVOR/ARVOR floats are bin-averaged and are not separated into pumped and unpumped types. This separation is done during data processing at the DACs by checking when the CTD pump is switched off. In addition, for some older versions of PROVOR/ARVOR floats, some bin-averaged data can contain a mixture of pumped and unpumped measurements if the pump cut-off pressure falls in the middle of the bin. Please refer to the document “Argo DAC profile cookbook” on how to identify unpumped or partially pumped near-surface data from PROVOR/ARVOR floats. (b).

#### `qc:p028:s2.5:05:8bcbfe29` (blind only)
QC p.28, 2.5 Real-time quality control tests on near-surface data

> PROVOR/ARVOR (spot-sampled data) Some PROVOR/ARVOR floats use the primary CTD to measure spot-sampled near-surface data in the umpumped mode. Spot-sampled near-surface data are identified as unpumped when PRES<=Pcutoff, where Pcutoff is the pressure at which the CTD pump is switched off. (c). NOVA Some NOVA floats collect near-surface data by using the primary CTD in the unpumped mode, with the CTD pump switched off at 4 dbar. Near-surface data from NOVA floats are bin-averaged and are identified as unpumped when PRES <= 4 dbar. (d).

#### `qc:p028:s2.5:06:e7c6baf8` (blind only)
QC p.28, 2.5 Real-time quality control tests on near-surface data

> APEX Test 21 does not apply to near-surface data returned by APEX floats because APEX (ARGOS) floats with the NST firmware do not report unpumped salinity from the primary CTD. APEX (Iridium) floats equipped with the STS module return unpumped salinity from the auxiliary module. The STS module is designed to measure salinity in a free-flushing mode and so is different from the primary CTD.

#### `qc:p029:s2.5:07:fb89c892` (draft only)
QC p.29, 2.5 Real-time quality control tests on near-surface data

> Test 22. Near-surface mixed air/water test Most near-surface profiles extend all the way to the sea surface. Therefore, the shallowest part of a near-surface profile will contain some mixed air/water measurements. This test identifies broadly the pressures at which this shallowest part of a near-surface profile takes place and specifies that data in that pressure range are “probably bad data”. Action: Data from the shallowest part of a near-surface profile, which may contain mixed air/water measurements, are flagged as “probably bad data” in real-time. (a).

## c43 (partial)

**Question:** What should a reviewer do when a drift in saltiness is too small for the reference data to resolve?

**Draft:** qc:p054:s3.5.4:00, qc:p054:s3.5.4:01

**Blind:** qc:p054:s3.5.4:00, qc:p054:s3.5.4:01, qc:p059:sfig59:01

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p054:s3.5.4:00:219bb9de` (both)
QC p.54, 3.5.4 When to adjust float salinity for sensor drift and offset

> If the delayed-mode operator determines that salinity sensor drift and/or offset has occurred, then DS should be used to adjust float salinity, starting from when DS = 0 (or from cycle 0 for offsets), so as to model the continous nature of sensor drift. In general, the CTD_for_DMQC reference data can resolve sensor drift above background variability to 2000 dbar when the magnitude of sensor drift eventually exceeds 0.01 at some time in the float's life. For these general cases, if the sensor drift does not exceed the 0.01 uncertainty throughout the float's life, then it is recommended to not adjust float salinity. Please note that there are special cases where this uncertainty can be reduced; for example:

#### `qc:p054:s3.5.4:01:630fccfe` (both)
QC p.54, 3.5.4 When to adjust float salinity for sensor drift and offset

> if there are nearby high-quality contemporaneous CTD casts that can be used to check float salinity, or if the float is in an area of the world's oceans with very little T-S variability. For these special cases with reduced uncertainty, the decision to apply salinity adjustment can be refined and the delayed-mode operator may consider adjusting for salinity sensor drift of magnitude < 0.01. More examples on how to treat salinity sensor drift in delayed-mode can be found in Section 3.6. Additional resources can be found in "DMQC Cookbook for core Argo parameters" (http://doi.org/10.13155/78994).

#### `qc:p059:sfig59:01:1ef87dcb` (blind only)
QC p.59, 3.5.7 Summary flowchart of salinity delayed-mode procedures

> no sensor error has been detected, or sensor drift and/or offset is not significant (less than max of 2 x statistical uncertainty and instrument accuracy): no adjustment needed; PSAL_ADJUSTED = PSAL (original value), PSAL_ADJUSTED_ERROR = max of the adjustment error term and 0.01, or uncertainty provided by the PI, PSAL_ADJUSTED_QC = 1, 2 or 3. Outcome B: sensor drift and/or offset has been detected and is significant (greater than max of 2 x statistical uncertainty and instrument accuracy): apply adjustment, or declare unadjustable. If adjusted:

## c44 (partial)

**Question:** Which profiles are good enough to be kept in the collection used to check other floats?

**Draft:** qc:p115:s6.5:00, qc:p115:s6.5:01, qc:p116:s6.6:00, qc:p116:s6.6:01

**Blind:** qc:p056:s3.5.6:01, qc:p115:s6.5:00, qc:p115:s6.5:01, qc:p116:s6.6:00, qc:p116:s6.6:01

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p056:s3.5.6:01:5d1f5e57` (blind only)
QC p.56, 3.5.6 Assigning adjusted salinity, error estimates, and QC flags

> Note that a subset of these good salinity data is selected for inclusion in an Argo-based reference database. In cases where a float is considered to need no salinity adjustment in delayed-mode, but that the data may not be suitable for use as reference because uncertainty is high, PSAL_ADJUSTED_ERROR should increase to > 0.015. Please refer to Section 6.6 for the list of selection criteria used in compiling the Argo reference database.

#### `qc:p115:s6.5:00:e3ec5c55` (both)
QC p.115, 6.5 Criteria for CTD profiles to be retained in the reference database

> The following criteria are used to select CTD data to be included in the reference database CTD_for_DMQC, which is used in Argo delayed-mode qc for salinity. 1). For data from the Ocean Climate Library (WOD), use only data that have passed all NODC quality control tests for observed level data. For data from other sources, they are put through a Coriolis quality control. 2). Use all country codes. 3). Use only profiles that sampled deeper than 900 dbar, except for the Mediterranean Sea, where all profiles are kept even if they are shallower than 900 dbar. 4). Weed out all data points outside these ranges:

#### `qc:p115:s6.5:01:0d83ade5` (both)
QC p.115, 6.5 Criteria for CTD profiles to be retained in the reference database

> 24 < S < 41, 0.01 < P < 9999, 0°C < T < 40°C, except for WMO boxes with latitudes north of 60°N or south of 50°S, where –2.5°C < T < 40°C. 5). For WMO boxes that contain more than 10,000 profiles, only select profiles that are post1995. 6). Eliminate nearby duplicates. 7). Do objective residual analysis using previously qc’d reference data to identify anomalies. Then do visual inspection of anomalies. An additional visual quality control step is done on sets of profiles.

#### `qc:p116:s6.6:00:515b7bc3` (both)
QC p.116, 6.6 Criteria for Argo profiles to be retained in the reference database

> The following criteria are used to select Argo data to be included in the reference database Argo_for_DMQC, which is used in Argo delayed-mode qc for salinity. 1). No real-time data. Profiles must be from D-files. 2). Exclude all profiles that sample on descent. 3). Exclude floats that fail within 1 year of deployment. 4). No profiles within 12 months of end of record (death). 5). No profiles that have salinity drift adjustment (∆S > .001 in bottom data to distinguish from thermal lag adjustment at shallower levels). 6). Profiles must contain data deeper than 800 dbar. 7).

#### `qc:p116:s6.6:01:7bc93456` (both)
QC p.116, 6.6 Criteria for Argo profiles to be retained in the reference database

> Profiles must contain 90% good salinity values (PRES_ADJUSTED_QC = ‘1’, TEMP_ADJUSTED_QC = ‘1’, PSAL_ADJUSTED_QC = ‘1’). 8). No profiles within 2 months of deployment (due to the propensity of some floats to acquire TBTO contamination). 9). No profiles within 12 months of the onset of salinity drift (∆S > .001 in bottom data). 10). No profiles whose bottom data have PSAL_ADJUSTED_ERROR > 0.015.

## c45 (partial)

**Question:** What do reviewers do with a bad point they spot by eye on a plot of a profile?

**Draft:** qc:p042:s3.1:00, qc:p052:s3.5.2:00

**Blind:** qc:p042:s3.1:00, qc:p042:s3.3:00, qc:p042:s3.3:01, qc:p051:s3.4:00, qc:p052:s3.5.2:00, qc:p059:sfig59:00

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p042:s3.1:00:66e02cfa` (both)
QC p.42, 3.1 Editing raw QC flags in delayed-mode

> The QC flags determined in delayed-mode should replace those determined in real-time. This is because some bad data cannot be detected by the real-time tests, and some good data can be identified wrongly as bad by the real-time tests. For vertical profile data in PARAM, where PARAM = PRES, TEMP, PSAL and CNDC, delayed-mode operators should examine them for pointwise errors (such as spikes) and flag them appropriately. If an error is identified, both PARAM_QC and PARAM_ADJUSTED_QC should record ‘4’. Conversely, if good data have been identified wrongly as bad by the real-time tests, then both PARAM_QC and PARAM_ADJUSTED_QC should record ‘1’.

#### `qc:p042:s3.3:00:97ed5257` (blind only)
QC p.42, 3.3 Delayed-mode procedures for pressure

> Delayed-mode QC for pressure is done by visual assessment of vertical profile plots of TEMP vs. PRES, and PSAL vs. PRES. This assessment should be done in relation to measurements from the same float, as well as in relation to nearby floats and historical data. The assessment should aim to identify: (a) erroneous data points that cannot be detected by the real-time qc tests, and (b) vertical profiles that have the wrong shape, which could indicate erroneous pressure measurements. Bad data points identified by visual inspection in delayed-mode are recorded with PRES_ADJUSTED_QC = ‘4’ and PRES_QC = '4'. For these bad data points, TEMP_QC, TEMP_ADJUSTED_QC, PSAL_QC, PSAL_ADJUSTED_QC should also be set to ‘4’.

#### `qc:p042:s3.3:01:94c5740a` (blind only)
QC p.42, 3.3 Delayed-mode procedures for pressure

> Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, both <PARAM>_ADJUSTED and <PARAM>_ADJUSTED_ERROR should be set to FillValue.

#### `qc:p051:s3.4:00:56739028` (blind only)
QC p.51, 3.4 Delayed-mode procedures for temperature

> Delayed-mode QC for temperature is done by visual assessment of vertical profile plots of TEMP vs. PRES, and PSAL vs. TEMP. This assessment should be done in relation to measurements from the same float, as well as in relation to nearby floats and historical data. The assessment should aim to identify: (a) erroneous data points that cannot be detected by the real-time qc tests, and (b) vertical profiles that have the wrong shape. Bad data points identified by visual inspection in delayed-mode are recorded with TEMP_ADJUSTED_QC = ‘4’ and TEMP_QC = '4'. Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, <PARAM>_ADJUSTED = FillValue and <PARAM>_ADJUSTED_ERROR = FillValue.

#### `qc:p052:s3.5.2:00:79c48cd0` (both)
QC p.52, 3.5.2 Despiking the salinity profile

> Each salinity profile should be inspected visually for pointwise errors, such as spikes and other random irregularities. These pointwise errors are bad data points that are not adjustable in delayed-mode, and should be flagged with PSAL_ADJUSTED_QC = '4' and PSAL_QC = '4'. Please note that whenever <PARAM>_ADJUSTED_QC = ‘4’, <PARAM>_ADJUSTED = FillValue and <PARAM>_ADJUSTED_ERROR = FillValue.

#### `qc:p059:sfig59:00:911688e0` (blind only)
QC p.59, 3.5.7 Summary flowchart of salinity delayed-mode procedures

> Flowchart: Argo salinity sensor drift and offset QC procedures. Step 1: manual evaluation to detect anomalies on the relative profile, such as spikes, that are not detected in RT; remove anomalies that may skew the drift/offset correction. Anomalous data: do not use in least squares fit; set PSAL_ADJUSTED = FillValue, PSAL_ADJUSTED_ERROR = FillValue, PSAL_ADJUSTED_QC = 4. Other data: use in least squares fit. Next: use accepted methods and a reference database, split the series and select an appropriate length for the sliding window, to calculate recommended salinity adjustments. Next: PI evaluation: consider long time series and other supporting information to determine whether sensor malfunction has happened. Outcome A:

## c46 (partial)

**Question:** How should the software and reference data used for a correction be written down in the file?

**Draft:** um:p093:s5.1:00

**Blind:** qc:p072:s3.7.4:00, qc:p072:s3.7.4:01, um:p027:s2.2.6:13, um:p093:s5.1:00, um:p093:s5.1:01, um:p093:s5.1:02

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p072:s3.7.4:00:540cf60e` (blind only)
QC p.72, 3.7.4 HISTORY section

> A history record should be appended to the HISTORY section of a D file to indicate that the file has been through the delayed-mode process. Please refer to the Argo User’s Manual (§5 “Using the History section of the Argo netCDF Structure”) on usage of the History section. An example to record the completion of delayed-mode QC is here.
> HISTORY_INSTITUTION(N_HISTORY, N_PROF, STRING4) "UW "
> HISTORY_STEP(N_HISTORY, N_PROF, STRING4)
> "ARSQ"
> HISTORY_SOFTWARE(N_HISTORY, N_PROF, STRING4)
> "UWQC" (locally defined char string)
> HISTORY_SOFTWARE_RELEASE(N_HISTORY, N_PROF, STRING4) "V1.0" (locally defined char string)

#### `qc:p072:s3.7.4:01:8709e2e2` (blind only)
QC p.72, 3.7.4 HISTORY section

> HISTORY_SOFTWARE_RELEASE(N_HISTORY, N_PROF, STRING4) "V1.0" (locally defined char string)
> HISTORY_REFERENCE(N_HISTORY, N_PROF, STRING64) "CTD & Argo " (locally defined char string)
> HISTORY_DATE(N_HISTORY, N_PROF, DATE_TIME)
> "20200910155005"
> HISTORY_ACTION(N_HISTORY, N_PROF, STRING4)
> "IP "

#### `um:p027:s2.2.6:13:7b93b051` (blind only)
UM p.27, 2.2.6 Calibration information for each profile

> This name is institution dependent. Example : «1.0» Code of the reference database used for quality control in conjunction with the software. This code is institution dependent. Example : WOD2001 Date of the action. Example : 20011217160057 Name of the action. The action codes are described in reference table 7 (https://vocab.nerc.ac.uk/collection/R07/). Example : QCF$ for QC failed Name of the parameter on which the action is performed. The parameters are described in reference table 3 (https://vocab.nerc.ac.uk/collection/R03/). Example : PSAL Start pressure the action is applied to. Example : 1500.0 Stop pressure the action is applied to.

#### `um:p093:s5.1:00:0c480572` (both)
UM p.93, 5.1 Recording information about the Delayed Mode QC process

> The process of carrying out delayed mode QC may result in adjustments being made to observed variables. The table below shows how to record that the delayed mode QC has been done. Note that the fields HISTORY_SOFTWARE, HISTORY_SOFTWARE_RELEASE and HISTORY_REFERENCE are used together to document the name and version of software used to carry out the delayed QC, and the reference database used in the process. The contents of these three fields are defined locally by the person carrying out the QC.
> Example: History entry to record that delayed mode QC has been carried out
> Field HISTORY_INSTITUTION HISTORY_STEP HISTORY_SOFTWARE HISTORY_SOFTWARE_RELEASE HISTORY_REFERENCE HISTORY_DATE HISTORY_ACTION HISTORY_PARAMETER HISTORY_START_PRES HISTORY_STOP_PRES HISTORY_PREVIOUS_VALUE HISTORY_QCTEST

#### `um:p093:s5.1:01:3dc1a064` (blind only)
UM p.93, 5.1 Recording information about the Delayed Mode QC process

> Example CI ARSQ WJO 1 WOD2001 2003080500000 0 IP FillValue FillValue FillValue FillValue FillValue

#### `um:p093:s5.1:02:fa7ad367` (blind only)
UM p.93, 5.1 Recording information about the Delayed Mode QC process

> Explanation Selected from the list in reference table 4 (https://vocab.nerc.ac.uk/collection/R04/) Selected from the list in reference table 12 (https://vocab.nerc.ac.uk/collection/R12/). This is a locally defined name for the delayed mode QC process employed. This is a locally defined indicator that identifies what version of the QC software is being used. This is a locally defined name for the reference database used for the delayed mode QC process. The year, month, day, hour, minute, second that the process ran Selected from the list in reference table 7 (https://vocab.nerc.ac.uk/collection/R07/).

## c48 (partial)

**Question:** For how long does one of these instruments typically keep drifting and measuring in the ocean?

**Draft:** um:p015:s1.6:00

**Blind:** um:p015:s1.6:00, um:p016:s1.6:02

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `um:p015:s1.6:00:b86dd302` (both)
UM p.15, 1.6 Argo float cycles

> A typical Argo float drifts for four years or more in the ocean. It continuously performs measurement cycles. A cycle is defined as a series of actions made by a float and includes either a descending profile or an ascending profile (or, rarely, both); it may also include immersion drift or surface drift. An Argo cycle starts with a descent toward deep water, usually from the surface. It ends after the next programmed ascent to the surface, and if begun, after the full surface interval has been completed. During the surface interval, data transmission typically occurs but it is not a requirement for a cycle to have occurred Each cycle of a float has a unique number, increased by one after each ascent to shallow water. For most floats, this will be the cycle number transmitted by the float. In some cases, this number will need to be calculated by the operator.

#### `um:p016:s1.6:02:3d28d88a` (blind only)
UM p.16, 1.6 Argo float cycles

> A typical Argo float cycle during 3 years or more in the ocean. A more detailed cycle description is available in reference table 15 (https://vocab.nerc.ac.uk/collection/R15/), chapter §3.15. Cycle naming convention Float cycle numbers usually start at 1. The next cycles are increasing numbers (e.g. 2, 3,…N). If the float reports cycle number, this is what should be used in all Argo files. Very conveniently some floats transmit their configuration during the transmissions before they descend for profile 1. Cycle 0 contains the first surface drift with technical data transmission or configuration information. This data is reported in the technical data files. Cycle 0 may contain subsurface measurements if a descending/ascending profile is performed before any data transmission.

## c49 (partial)

**Question:** How is it recorded when a check or a person changes a stored value?

**Draft:** um:p095:s5.4:00, um:p096:s5.4:03

**Blind:** um:p027:s2.2.6:14, um:p095:s5.4:00, um:p095:s5.4:01, um:p095:s5.4:02, um:p096:s5.4:03, um:p096:s5.4:04, um:p096:s5.4:05, um:p096:s5.4:06

**Recommendation:** Add the field definitions and examples. Skip the one-line note.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `um:p027:s2.2.6:14:f650471a` (blind only)
UM p.27, 2.2.6 Calibration information for each profile

> This should be greater than or equal to START_PRES. Example : 1757.0 Parameter or flag of the previous value before action. Example : 2 (probably good) for a flag that was changed to 1 (good) This field records the tests performed when ACTION is set to QCP$ (QC performed), the test failed when ACTION is set to QCF$ (QC failed). The QCTEST codes are described in reference table 11 (https://vocab.nerc.ac.uk/collection/R11/). Example : 0A (in hexadecimal form)

#### `um:p095:s5.4:00:121e7097` (both)
UM p.95, 5.4 Recording changes in values

> The PIs have the final word on the content of the data files in the Argo data system. In comparing their data to others there may arise occasions when changes may be required in the data.
> We will use the example of recomputation of where the float first surfaced as an example. This computation process can be carried out once all of the messages from a float have been received. Not all real-time processing centres make this computation, but it can be made later on and added to the delayed mode data. If this is the case, we would insert the new position of the profile into the latitude and longitude fields in the profile and we would record the previous values in two history entries. Recording these allows us to return to the original value if we have made an error in the newly computed position. The two history entries would look as follows.
> Example: Changed latitude

#### `um:p095:s5.4:01:f606cdcb` (blind only)
UM p.95, 5.4 Recording changes in values

> Example: Changed latitude
> Field HISTORY_INSTITUTION HISTORY_STEP HISTORY_SOFTWARE HISTORY_SOFTWARE_RELEASE HISTORY_REFERENCE HISTORY_DATE HISTORY_ACTION HISTORY_PARAMETER HISTORY_START_PRES HISTORY_STOP_PRES HISTORY_PREVIOUS_VALUE
> Example CI
> Explanation Selected from the list in reference table 4 (https://vocab.nerc.ac.uk/collection/R04/).
> ARGQ FillValue FillValue FillValue 2003080500000 0 CV LAT$ FillValue FillValue 23.456

#### `um:p095:s5.4:02:81cb5fa9` (blind only)
UM p.95, 5.4 Recording changes in values

> Selected from the list in reference table 12 (https://vocab.nerc.ac.uk/collection/R12/). This field does not apply This field does not apply This field does not apply The year, month, day, hour, minute, second that the process ran Selected from the list in reference table 7 (https://vocab.nerc.ac.uk/collection/R07/). A new entry for reference table 3 (https://vocab.nerc.ac.uk/collection/R03/) created by institution CI to indicate changes have been made in the latitude. This field does not apply This field does not apply This is the value of the latitude before the change was made.
> HISTORY_QCTEST
> FillValue
> This field does not apply

#### `um:p096:s5.4:03:3252a1f9` (both)
UM p.96, 5.4 Recording changes in values

> HISTORY_QCTEST
> FillValue
> This field does not apply
> Notes 1. Be sure that the new value is recorded in the latitude and longitude of the profile section. 2. Be sure that the POSITION_QC flag is set to “5” to indicate to a user that the value now in the position has been changed from the original one that was there. 3. Be sure to record the previous value in history entries.
> It is also sometimes desirable to record changes in quality flags that may arise from reprocessing data through some QC procedures. In this example, assume that whereas prior to the analysis, all temperature values from 75 to 105 dbar were considered correct, after the analysis, they are considered wrong. The history entry to record this would look as follows.
> Example: Changed flags

#### `um:p096:s5.4:04:f3575352` (blind only)
UM p.96, 5.4 Recording changes in values

> Example: Changed flags
> Field HISTORY_INSTITUTION HISTORY_STEP HISTORY_SOFTWARE HISTORY_SOFTWARE_RELEASE HISTORY_REFERENCE HISTORY_DATE HISTORY_ACTION HISTORY_PARAMETER HISTORY_START_PRES HISTORY_STOP_PRES HISTORY_PREVIOUS_VALUE HISTORY_QCTEST
> Example CI
> Explanation Selected from the list in reference table 4 (https://vocab.nerc.ac.uk/collection/R04/).
> ARGQ FillValue FillValue FillValue 2003080500000 0 CF TEMP 75 105 1 FillValue

#### `um:p096:s5.4:05:d5c188a8` (blind only)
UM p.96, 5.4 Recording changes in values

> Selected from the list in reference table 12 (https://vocab.nerc.ac.uk/collection/R12/). This field does not apply This field does not apply This field does not apply The year, month, day, hour, minute, second that the process ran Selected from the list in reference table 7 (https://vocab.nerc.ac.uk/collection/R07/). Selected from the list in reference table 3 (https://vocab.nerc.ac.uk/collection/R03/). Shallowest pressure of action. Deepest pressure of action. This is the value of the quality flag on temperature readings before the change was made. This field does not apply

#### `um:p096:s5.4:06:de7900ab` (blind only)
UM p.96, 5.4 Recording changes in values

> Notes 1. The new QC flag of “4” (to indicate wrong values) would appear in the <param>_QC field.

## c50 (partial)

**Question:** Where can I find the programs the community uses to check data quality?

**Draft:** qc:p120:s6.10:00, qc:p120:s6.10:01

**Blind:** qc:p120:s6.10:00, qc:p120:s6.10:01, qc:p120:s6.10:02

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p120:s6.10:00:34c37ea0` (both)
QC p.120, 6.10 Argo QC tools on Github

> Many Argo QC softwares are publicly available on Github. Here is a list of Argo QC and QC-related repositories on Github. github.com/ArgoRTQC matlab_MEDD Matlab codes for implementing the MEDD test. The MEDD test is a spike detection test that aims to detect simple spikes and vertically short burst of spiky points. MEDD stands for MEDian with a Distance. Please send questions to Delphine Dobler (delphine.dobler@euroargo.eu). github.com/ArgoDMQC matlab_owc Matlab codes for implementing the OWC float salinity calibration system.

#### `qc:p120:s6.10:01:e496107c` (both)
QC p.120, 6.10 Argo QC tools on Github

> Please send questions to Cecile Cabanes (cecile.cabanes@ifremer.fr) and Annie Wong (apsw.uw@gmail.com). PMEL_gui A Matlab GUI developed by PMEL for checking OWC output. Please send questions to John Lyman (john.lyman@noaa.gov). celltm Matlab code for correcting the conductivity cell thermal mass error in SBE CTDs. Please send questions to Gregory C. Johnson (gregory.c.johnson@noaa.gov) or John Lyman (john.lyman@noaa.gov). Deep_Argo_DMTools Codes to post-process salinity data from Deep CTDs. DM_CPcor contains Matlab code for estimating optimal CPcor values for SBE CTDs used in Deep-Argo;

#### `qc:p120:s6.10:02:80fa7941` (blind only)
QC p.120, 6.10 Argo QC tools on Github

> please send questions to Cecile Cabanes (cecile.cabanes@ifremer.fr). Deep_CTD_selection contains Matlab code that can be swapped into OWC to select only reference CTD deeper than a set of pressure levels; please send questions to John Lyman (john.lyman@noaa.gov). RBRargo_DMQC Codes to post-process salinity data from RBR CTDs. Please send questions to Mathieu Dever (mathieu.dever@rbr-global.com). github.com/euroargodev dm_floats Matlab tools for preparing OWC input files and write netCDF Argo D-files. Please send questions to Cecile Cabanes (cecile.cabanes@ifremer.fr).

## m01 (partial)

**Question:** What does DATA_MODE = 'D' mean, and how many profiles in the dataset are in that mode?

**Draft:** um:p016:s1.7:00

**Blind:** qc:p009:s1:01, um:p016:s1.7:00, um:p020:s2.2.2:14

**Recommendation:** Add the extras, plus the introduction chunk picked for m02, so the paraphrase pair stays matched.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p009:s1:00:9432c2de` (my addition)
QC p.9, 1 Introduction

> A Conductivity-Temperature-Depth (CTD) device measures temperature and salinity versus pressure. Trajectory data involve positions and time. This document is the Argo Quality Control Manual for CTD and Trajectory data. It describes two levels of quality control and adjustment procedures: • The first level is the real-time system that performs a set of automatic checks and adjustments. • The second level is the delayed-mode system that consists of evaluation and adjustment of the data by experts. These quality control and adjustment procedures are applied to the Argo parameters <PARAM> = JULD, LATITUDE, LONGITUDE, PRES, TEMP, PSAL. For biogeochemical parameters, please refer to "Argo Quality Control Manual for Biogeochemical Data", http://dx.doi.org/10.13155/40879.

#### `qc:p009:s1:01:18d2ace9` (blind only)
QC p.9, 1 Introduction

> In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED. The variable <PARAM> stores the raw data telemetered directly from the float, without any post-deployment adjustment. The variable <PARAM>_ADJUSTED stores the data that have been evaluated/adjusted, either in real-time (DATA_MODE = 'A') or in delayed-mode (DATA_MODE = 'D'). When DATA_MODE = 'R', it means no evaluated/adjusted value is available. Each of these variables has an associated quality control flag, _QC. In addition, when available, <PARAM>_ADJUSTED_ERROR provides the uncertainty of the evaluated/adjusted values. Users are advised that the raw data can contain instrument errors.

#### `um:p016:s1.7:00:50f3f840` (both)
UM p.16, 1.7 Real-time, real-time adjusted data and delayed mode data

> Data from Argo floats are transmitted from the float, passed through processing and automatic quality control procedures as quickly as possible after the float begins reporting at the surface. The target is to issue the data to the GTS and Global Data Assembly Centres (GDACs) within 12 hours of surfacing, or as quickly thereafter as possible. These are called real-time data or raw data. They are denoted by DATA_MODE = 'R'. The data are also sent to the Principal Investigators, the scientists who apply additional procedures to check data quality and apply adjustments where necessary. These constitute delayed-mode data and are denoted by DATA_MODE = 'D'. For the core CTD data, the target is for the delayed-mode data to be available at the GDACs about 12 months after the raw data are transmitted.

#### `um:p020:s2.2.2:14:900cbd05` (blind only)
UM p.20, 2.2.2 Dimensions

> Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D : delayed mode data A : real time data with adjusted values Type of float listed in reference table 23 (https://vocab.nerc.ac.uk/collection/R23/). Example: SOLO, APEX, PROVOR, ARVOR, NINJA Serial number of the float. Example 1679
> FIRMWARE_VERSION WMO_INST_TYPE JULD JULD_QC JULD_LOCATION LATITUDE LONGITUDE POSITION_QC POSITIONING_SYSTEM

## m02 (partial)

**Question:** Which profiles have been through expert review and correction, and how many profiles in this dataset are like that?

**Draft:** um:p016:s1.7:00

**Blind:** qc:p009:s1:00, qc:p009:s1:01, um:p016:s1.7:00, um:p020:s2.2.2:14

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p009:s1:00:9432c2de` (blind only)
QC p.9, 1 Introduction

> A Conductivity-Temperature-Depth (CTD) device measures temperature and salinity versus pressure. Trajectory data involve positions and time. This document is the Argo Quality Control Manual for CTD and Trajectory data. It describes two levels of quality control and adjustment procedures: • The first level is the real-time system that performs a set of automatic checks and adjustments. • The second level is the delayed-mode system that consists of evaluation and adjustment of the data by experts. These quality control and adjustment procedures are applied to the Argo parameters <PARAM> = JULD, LATITUDE, LONGITUDE, PRES, TEMP, PSAL. For biogeochemical parameters, please refer to "Argo Quality Control Manual for Biogeochemical Data", http://dx.doi.org/10.13155/40879.

#### `qc:p009:s1:01:18d2ace9` (blind only)
QC p.9, 1 Introduction

> In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED. The variable <PARAM> stores the raw data telemetered directly from the float, without any post-deployment adjustment. The variable <PARAM>_ADJUSTED stores the data that have been evaluated/adjusted, either in real-time (DATA_MODE = 'A') or in delayed-mode (DATA_MODE = 'D'). When DATA_MODE = 'R', it means no evaluated/adjusted value is available. Each of these variables has an associated quality control flag, _QC. In addition, when available, <PARAM>_ADJUSTED_ERROR provides the uncertainty of the evaluated/adjusted values. Users are advised that the raw data can contain instrument errors.

#### `um:p016:s1.7:00:50f3f840` (both)
UM p.16, 1.7 Real-time, real-time adjusted data and delayed mode data

> Data from Argo floats are transmitted from the float, passed through processing and automatic quality control procedures as quickly as possible after the float begins reporting at the surface. The target is to issue the data to the GTS and Global Data Assembly Centres (GDACs) within 12 hours of surfacing, or as quickly thereafter as possible. These are called real-time data or raw data. They are denoted by DATA_MODE = 'R'. The data are also sent to the Principal Investigators, the scientists who apply additional procedures to check data quality and apply adjustments where necessary. These constitute delayed-mode data and are denoted by DATA_MODE = 'D'. For the core CTD data, the target is for the delayed-mode data to be available at the GDACs about 12 months after the raw data are transmitted.

#### `um:p020:s2.2.2:14:900cbd05` (blind only)
UM p.20, 2.2.2 Dimensions

> Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D : delayed mode data A : real time data with adjusted values Type of float listed in reference table 23 (https://vocab.nerc.ac.uk/collection/R23/). Example: SOLO, APEX, PROVOR, ARVOR, NINJA Serial number of the float. Example 1679
> FIRMWARE_VERSION WMO_INST_TYPE JULD JULD_QC JULD_LOCATION LATITUDE LONGITUDE POSITION_QC POSITIONING_SYSTEM

## m03 (partial)

**Question:** What does DATA_MODE = 'R' denote, and how many profiles are in real-time mode?

**Draft:** um:p016:s1.7:00

**Blind:** qc:p009:s1:01, um:p016:s1.7:00, um:p020:s2.2.2:14

**Recommendation:** Add the two definitions of R. Same labels as its paraphrase m04.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p009:s1:01:18d2ace9` (blind only)
QC p.9, 1 Introduction

> In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED. The variable <PARAM> stores the raw data telemetered directly from the float, without any post-deployment adjustment. The variable <PARAM>_ADJUSTED stores the data that have been evaluated/adjusted, either in real-time (DATA_MODE = 'A') or in delayed-mode (DATA_MODE = 'D'). When DATA_MODE = 'R', it means no evaluated/adjusted value is available. Each of these variables has an associated quality control flag, _QC. In addition, when available, <PARAM>_ADJUSTED_ERROR provides the uncertainty of the evaluated/adjusted values. Users are advised that the raw data can contain instrument errors.

#### `um:p016:s1.7:00:50f3f840` (both)
UM p.16, 1.7 Real-time, real-time adjusted data and delayed mode data

> Data from Argo floats are transmitted from the float, passed through processing and automatic quality control procedures as quickly as possible after the float begins reporting at the surface. The target is to issue the data to the GTS and Global Data Assembly Centres (GDACs) within 12 hours of surfacing, or as quickly thereafter as possible. These are called real-time data or raw data. They are denoted by DATA_MODE = 'R'. The data are also sent to the Principal Investigators, the scientists who apply additional procedures to check data quality and apply adjustments where necessary. These constitute delayed-mode data and are denoted by DATA_MODE = 'D'. For the core CTD data, the target is for the delayed-mode data to be available at the GDACs about 12 months after the raw data are transmitted.

#### `um:p020:s2.2.2:14:900cbd05` (blind only)
UM p.20, 2.2.2 Dimensions

> Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D : delayed mode data A : real time data with adjusted values Type of float listed in reference table 23 (https://vocab.nerc.ac.uk/collection/R23/). Example: SOLO, APEX, PROVOR, ARVOR, NINJA Serial number of the float. Example 1679
> FIRMWARE_VERSION WMO_INST_TYPE JULD JULD_QC JULD_LOCATION LATITUDE LONGITUDE POSITION_QC POSITIONING_SYSTEM

## m04 (partial)

**Question:** How soon after a float surfaces are its raw readings meant to be released, and how many profiles in this dataset are still in that raw state?

**Draft:** um:p016:s1.7:00

**Blind:** qc:p010:s2.1.1:00, um:p016:s1.7:00

**Recommendation:** Add the two definitions of R, matching m03. Skip the 12-24 hour chunk, since the shared draft label already states the timing.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p009:s1:01:18d2ace9` (my addition)
QC p.9, 1 Introduction

> In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED. The variable <PARAM> stores the raw data telemetered directly from the float, without any post-deployment adjustment. The variable <PARAM>_ADJUSTED stores the data that have been evaluated/adjusted, either in real-time (DATA_MODE = 'A') or in delayed-mode (DATA_MODE = 'D'). When DATA_MODE = 'R', it means no evaluated/adjusted value is available. Each of these variables has an associated quality control flag, _QC. In addition, when available, <PARAM>_ADJUSTED_ERROR provides the uncertainty of the evaluated/adjusted values. Users are advised that the raw data can contain instrument errors.

#### `qc:p010:s2.1.1:00:93c8d160` (blind only)
QC p.10, 2.1.1 Introduction

> Due to the requirement of delivering data to users within 12-24 hours of the floats reaching the sea surface, the real-time quality control test procedures on Argo data are automatic but limited. These tests are described here. All the data and their QC flags, including those having failed the tests, are distributed on the GTS in the BUFR format, and are converted to the agreed netCDF format and forwarded to the Argo Global Data Assembly Centers (GDACs). Before 2018, Argo sent data on the GTS in the TESAC format. The TESAC format did not allow inclusion of QC flags, hence only good profile data (QC='1') were put on the GTS. Profile data were sent as a function of depth, not pressure.

#### `um:p016:s1.7:00:50f3f840` (both)
UM p.16, 1.7 Real-time, real-time adjusted data and delayed mode data

> Data from Argo floats are transmitted from the float, passed through processing and automatic quality control procedures as quickly as possible after the float begins reporting at the surface. The target is to issue the data to the GTS and Global Data Assembly Centres (GDACs) within 12 hours of surfacing, or as quickly thereafter as possible. These are called real-time data or raw data. They are denoted by DATA_MODE = 'R'. The data are also sent to the Principal Investigators, the scientists who apply additional procedures to check data quality and apply adjustments where necessary. These constitute delayed-mode data and are denoted by DATA_MODE = 'D'. For the core CTD data, the target is for the delayed-mode data to be available at the GDACs about 12 months after the raw data are transmitted.

#### `um:p020:s2.2.2:14:900cbd05` (my addition)
UM p.20, 2.2.2 Dimensions

> Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D : delayed mode data A : real time data with adjusted values Type of float listed in reference table 23 (https://vocab.nerc.ac.uk/collection/R23/). Example: SOLO, APEX, PROVOR, ARVOR, NINJA Serial number of the float. Example 1679
> FIRMWARE_VERSION WMO_INST_TYPE JULD JULD_QC JULD_LOCATION LATITUDE LONGITUDE POSITION_QC POSITIONING_SYSTEM

## m05 (partial)

**Question:** What does DATA_MODE = 'A' mean, and how many profiles are in that mode?

**Draft:** qc:p022:s2.2.3:00, um:p016:s1.7:02

**Blind:** qc:p009:s1:01, qc:p022:s2.2.3:00, qc:p022:s2.2.3:01, um:p016:s1.7:02, um:p020:s2.2.2:14

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p009:s1:01:18d2ace9` (blind only)
QC p.9, 1 Introduction

> In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED. The variable <PARAM> stores the raw data telemetered directly from the float, without any post-deployment adjustment. The variable <PARAM>_ADJUSTED stores the data that have been evaluated/adjusted, either in real-time (DATA_MODE = 'A') or in delayed-mode (DATA_MODE = 'D'). When DATA_MODE = 'R', it means no evaluated/adjusted value is available. Each of these variables has an associated quality control flag, _QC. In addition, when available, <PARAM>_ADJUSTED_ERROR provides the uncertainty of the evaluated/adjusted values. Users are advised that the raw data can contain instrument errors.

#### `qc:p022:s2.2.3:00:7205df69` (both)
QC p.22, 2.2.3 Real-time files with DATA_MODE = ‘A’

> When real-time R-files have DATA_MODE = ‘A’, it means real-time adjustments are available for one or more parameters. Unfortunately, since there is not a separate variable to indicate which parameter has real-time adjustment, all PARAM_ADJUSTED variables should therefore be filled, where PARAM = PRES, TEMP, PSAL. (Note: in the B-files, a separate variable PARAMETER_DATE_MODE is available to indicate the data mode of each parameter.) PARAM_ADJUSTED = real-time adjusted values, or PARAM if no real-time adjustment is available. PARAM_ADJUSTED_QC = PARAM_QC. PARAM_ADJUSTED_ERROR = FillValue.

#### `qc:p022:s2.2.3:01:28dbe732` (blind only)
QC p.22, 2.2.3 Real-time files with DATA_MODE = ‘A’

> Users should be aware that even though the _ADJUSTED_ fields are filled in ‘A’ mode, the adjustments are applied in an automated manner in real-time and are not checked by delayed-mode operators.

#### `um:p016:s1.7:02:a925d599` (both)
UM p.16, 1.7 Real-time, real-time adjusted data and delayed mode data

> Some adjustments can be applied to the raw data automatically in real-time (such as adjustments based on previous delayed-mode corrections). These real-time adjusted data are denoted by DATA_MODE = 'A'. The real-time adjustment can improve the data quality for users who need to access data in real-time, but they are only an interim adjustment and are revised in delayed-mode.

#### `um:p020:s2.2.2:14:900cbd05` (blind only)
UM p.20, 2.2.2 Dimensions

> Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D : delayed mode data A : real time data with adjusted values Type of float listed in reference table 23 (https://vocab.nerc.ac.uk/collection/R23/). Example: SOLO, APEX, PROVOR, ARVOR, NINJA Serial number of the float. Example 1679
> FIRMWARE_VERSION WMO_INST_TYPE JULD JULD_QC JULD_LOCATION LATITUDE LONGITUDE POSITION_QC POSITIONING_SYSTEM

## m06 (partial)

**Question:** How many profiles of float 1902845 have DATA_MODE 'A', and what does that mode mean?

**Draft:** qc:p022:s2.2.3:00, um:p016:s1.7:02

**Blind:** qc:p009:s1:01, qc:p022:s2.2.3:00, qc:p022:s2.2.3:01, um:p016:s1.7:02, um:p020:s2.2.2:14

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p009:s1:01:18d2ace9` (blind only)
QC p.9, 1 Introduction

> In every Argo data file, parameter values are stored in two variables: <PARAM> and <PARAM>_ADJUSTED. The variable <PARAM> stores the raw data telemetered directly from the float, without any post-deployment adjustment. The variable <PARAM>_ADJUSTED stores the data that have been evaluated/adjusted, either in real-time (DATA_MODE = 'A') or in delayed-mode (DATA_MODE = 'D'). When DATA_MODE = 'R', it means no evaluated/adjusted value is available. Each of these variables has an associated quality control flag, _QC. In addition, when available, <PARAM>_ADJUSTED_ERROR provides the uncertainty of the evaluated/adjusted values. Users are advised that the raw data can contain instrument errors.

#### `qc:p022:s2.2.3:00:7205df69` (both)
QC p.22, 2.2.3 Real-time files with DATA_MODE = ‘A’

> When real-time R-files have DATA_MODE = ‘A’, it means real-time adjustments are available for one or more parameters. Unfortunately, since there is not a separate variable to indicate which parameter has real-time adjustment, all PARAM_ADJUSTED variables should therefore be filled, where PARAM = PRES, TEMP, PSAL. (Note: in the B-files, a separate variable PARAMETER_DATE_MODE is available to indicate the data mode of each parameter.) PARAM_ADJUSTED = real-time adjusted values, or PARAM if no real-time adjustment is available. PARAM_ADJUSTED_QC = PARAM_QC. PARAM_ADJUSTED_ERROR = FillValue.

#### `qc:p022:s2.2.3:01:28dbe732` (blind only)
QC p.22, 2.2.3 Real-time files with DATA_MODE = ‘A’

> Users should be aware that even though the _ADJUSTED_ fields are filled in ‘A’ mode, the adjustments are applied in an automated manner in real-time and are not checked by delayed-mode operators.

#### `um:p016:s1.7:02:a925d599` (both)
UM p.16, 1.7 Real-time, real-time adjusted data and delayed mode data

> Some adjustments can be applied to the raw data automatically in real-time (such as adjustments based on previous delayed-mode corrections). These real-time adjusted data are denoted by DATA_MODE = 'A'. The real-time adjustment can improve the data quality for users who need to access data in real-time, but they are only an interim adjustment and are revised in delayed-mode.

#### `um:p020:s2.2.2:14:900cbd05` (blind only)
UM p.20, 2.2.2 Dimensions

> Indicates if the profile contains real time, delayed mode or adjusted data. R : real time data D : delayed mode data A : real time data with adjusted values Type of float listed in reference table 23 (https://vocab.nerc.ac.uk/collection/R23/). Example: SOLO, APEX, PROVOR, ARVOR, NINJA Serial number of the float. Example 1679
> FIRMWARE_VERSION WMO_INST_TYPE JULD JULD_QC JULD_LOCATION LATITUDE LONGITUDE POSITION_QC POSITIONING_SYSTEM

## m07 (partial)

**Question:** What does QC flag 2 mean, and what was the surface salinity for float 1902669, cycle 5?

**Draft:** qc:p108:s6.1:00, qc:p108:s6.1:01, um:p076:s3.2:01, um:p076:s3.2:02

**Blind:** qc:p108:s6.1:00, qc:p108:s6.1:01, qc:p108:s6.1:02, um:p076:s3.2:01, um:p076:s3.2:02, um:p076:s3.2:03

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p108:s6.1:00:2c6881cb` (both)
QC p.108, 6.1 Reference Table 2: Argo quality control flag scale

> This table describes the Argo QC flag scale. Please note that this table is used for all measured parameters. This table is Reference Table 2 in the Argo User’s Manual.
> Flag Meaning '0' No QC is performed '1' Good data '2' Probably good data '3' Probably bad data that are potentially adjustable '4' Bad data '5' Value changed '6' Not used '7' Not used '8' Estimated value '9' Missing value ' ' FillValue
> Real-time comment (applicable to <PARAM>_QC in 'R' mode and <PARAM>_ADJUSTED_QC in 'A' mode) No QC is performed.
> Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed.

#### `qc:p108:s6.1:01:6f5245ef` (both)
QC p.108, 6.1 Reference Table 2: Argo quality control flag scale

> Good data. All Argo real-time QC tests passed. These measurements are good within the limits of the Argo real-time QC tests. Probably good data. These measurements are to be used with caution. Probably bad data. These measurements are not to be used without scientific adjustment, e.g. data affected by sensor drift but may be adjusted in delayed-mode. Bad data. These measurements are not to be used. A flag '4' indicates that a relevant realtime qc test has failed. A flag '4' may also be assigned for bad measurements that are known to be not adjustable, e.g. due to sensor failure. Value changed Not used Not used Estimated value (interpolated, extrapolated, or other estimation) Missing value. Data parameter will record FillValue. Empty space in netcdf file.

#### `qc:p108:s6.1:02:93c273b6` (blind only)
QC p.108, 6.1 Reference Table 2: Argo quality control flag scale

> Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayedmode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated, or other estimation) Missing value. Data parameter will record FillValue. Empty space in netcdf file.

#### `um:p076:s3.2:01:b5a1ad9a` (both)
UM p.76, 3.2 Reference table 2: Argo quality control flag scale

> n Meaning 0 No QC is performed 1 Good data
> Real-time comment (applicable to <PARAM>_QC in 'R' mode and <PARAM>_ADJUSTED_QC in 'A' mode) No QC is performed. Good data. All Argo real-time QC tests passed. These measurements are good within the limits of the Argo real-time QC tests.
> 2 Probably good data
> Probably good data. These measurements are to be used with caution.
> 3 Probably bad data that are potentially adjustable 4 Bad data 5 Value changed

#### `um:p076:s3.2:02:c5feb31f` (both)
UM p.76, 3.2 Reference table 2: Argo quality control flag scale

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

#### `um:p076:s3.2:03:fe892876` (blind only)
UM p.76, 3.2 Reference table 2: Argo quality control flag scale

> Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed. Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayed-mode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated or other estimation). Missing value. Data parameter will record FillValue. Empty space in NetCDF file*.

## m08 (partial)

**Question:** Which quality marks tell you a reading can be trusted, and what was the surface temperature of float 1900121, cycle 1?

**Draft:** qc:p108:s6.1:01, qc:p110:s6.2:00, um:p076:s3.2:01, um:p077:s3.2.2:00

**Blind:** qc:p108:s6.1:00, qc:p108:s6.1:01, qc:p108:s6.1:02, qc:p110:s6.2:00, um:p076:s3.2:01, um:p076:s3.2:02, um:p076:s3.2:03, um:p077:s3.2.2:00

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p108:s6.1:00:2c6881cb` (blind only)
QC p.108, 6.1 Reference Table 2: Argo quality control flag scale

> This table describes the Argo QC flag scale. Please note that this table is used for all measured parameters. This table is Reference Table 2 in the Argo User’s Manual.
> Flag Meaning '0' No QC is performed '1' Good data '2' Probably good data '3' Probably bad data that are potentially adjustable '4' Bad data '5' Value changed '6' Not used '7' Not used '8' Estimated value '9' Missing value ' ' FillValue
> Real-time comment (applicable to <PARAM>_QC in 'R' mode and <PARAM>_ADJUSTED_QC in 'A' mode) No QC is performed.
> Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed.

#### `qc:p108:s6.1:01:6f5245ef` (both)
QC p.108, 6.1 Reference Table 2: Argo quality control flag scale

> Good data. All Argo real-time QC tests passed. These measurements are good within the limits of the Argo real-time QC tests. Probably good data. These measurements are to be used with caution. Probably bad data. These measurements are not to be used without scientific adjustment, e.g. data affected by sensor drift but may be adjusted in delayed-mode. Bad data. These measurements are not to be used. A flag '4' indicates that a relevant realtime qc test has failed. A flag '4' may also be assigned for bad measurements that are known to be not adjustable, e.g. due to sensor failure. Value changed Not used Not used Estimated value (interpolated, extrapolated, or other estimation) Missing value. Data parameter will record FillValue. Empty space in netcdf file.

#### `qc:p108:s6.1:02:93c273b6` (blind only)
QC p.108, 6.1 Reference Table 2: Argo quality control flag scale

> Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayedmode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated, or other estimation) Missing value. Data parameter will record FillValue. Empty space in netcdf file.

#### `qc:p110:s6.2:00:f00066c9` (both)
QC p.110, 6.2 Reference Table 2a: overall profile quality flags

> This table is used for all measured parameters. This table is Reference Table 2a in the Argo User’s Manual. N is defined as the percentage of levels with good data where: • QC flag values of '1', '2', '5', '8' (only used in the S- files) are GOOD data • QC flag values of '0' (no QC), '9' (missing), ' ' (FillValue) are NOT USED in the computation • QC flag values of '3', '4' are BAD data The computation should be taken from <PARAM>_ADJUSTED_QC if available and from <PARAM>_QC otherwise. n Meaning ' ' No QC is perforrmed or no usable flag values are present A N = 100%;

#### `um:p076:s3.2:01:b5a1ad9a` (both)
UM p.76, 3.2 Reference table 2: Argo quality control flag scale

> n Meaning 0 No QC is performed 1 Good data
> Real-time comment (applicable to <PARAM>_QC in 'R' mode and <PARAM>_ADJUSTED_QC in 'A' mode) No QC is performed. Good data. All Argo real-time QC tests passed. These measurements are good within the limits of the Argo real-time QC tests.
> 2 Probably good data
> Probably good data. These measurements are to be used with caution.
> 3 Probably bad data that are potentially adjustable 4 Bad data 5 Value changed

#### `um:p076:s3.2:02:c5feb31f` (blind only)
UM p.76, 3.2 Reference table 2: Argo quality control flag scale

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

#### `um:p076:s3.2:03:fe892876` (blind only)
UM p.76, 3.2 Reference table 2: Argo quality control flag scale

> Delayed-mode comment (applicable to <PARAM>_ADJUSTED_QC in 'D' mode) No QC is performed. Good data. No adjustment is needed, or the adjusted value is statistically consistent with good quality reference data. An error estimate is supplied. Probably good data. Delayed-mode evaluation is based on insufficient information. An error estimate is supplied. Probably bad data. An adjustment may (or may not) have been applied, but the value may still be bad. An error estimate is supplied. Bad data. Not adjustable. Adjusted data are replaced by FillValue. Value changed Not used Not used Estimated value (interpolated, extrapolated or other estimation). Missing value. Data parameter will record FillValue. Empty space in NetCDF file*.

#### `um:p077:s3.2.2:00:76597c18` (both)
UM p.77, 3.2.2 Reference table 2a: overall profile quality flag https://vocab.nerc.ac.uk/collection/RP2/current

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

## m09 (partial)

**Question:** What is JULD and how does it count days, and on what date did float 1900121 record its first profile?

**Draft:** qc:p011:s2.1.2:00, um:p021:s2.2.2:16

**Blind:** qc:p011:s2.1.2:00, um:p019:s2.2.2:06, um:p021:s2.2.2:15, um:p021:s2.2.2:16, um:p021:s2.2.2:19

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p011:s2.1.2:00:31ba2e1e` (both)
QC p.11, 2.1.2 Quality control tests on vertical profiles

> The following tests are applied in real-time on vertical profile data. Test 1. Platform identification test Every data centre handling float data and posting them on the GTS will need to prepare a metadata file for each float and in this is the WMO ID number that corresponds to each float ptt. There is no reason why, except because of a mistake, an unknown float ID should appear on the GTS. Action: If the correspondence between the float ptt cannot be matched to the correct WMO ID number, then none of the data from the float should be distributed on the GTS. Test 2. Impossible date test This test requires that the Julian day of a float profile be later than 1st January 1997 and earlier than the current date of the check (in UTC time). Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that:

#### `um:p019:s2.2.2:06:5f4a0024` (blind only)
UM p.19, 2.2.2 Dimensions

> Comment This field contains the type of data contained in the file. The list of acceptable data types is in the reference table 1 (https://vocab.nerc.ac.uk/collection/R0 1/). Example : Argo profile File format version Example : “3.1” Version number of the data handbook. This field indicates that the data contained in this file are managed according to the policy described in the Argo data management handbook. Example : “1.0” Date of reference for Julian days. The recommended reference date time is “19500101000000” : January 1st 1950 00:00:00 Date and time (UTC) of creation of this file. Format : YYYYMMDDHHMISS Example : 20011229161700 :

#### `um:p021:s2.2.2:15:81eaca1c` (blind only)
UM p.21, 2.2.2 Dimensions

> number of the float"; FLOAT_SERIAL_NO:_FillValue = " "; char FIRMWARE_VERSION(N_PROF, STRING64); FIRMWARE_VERSION:long_name = "Instrument firmware version"; FIRMWARE_VERSION:_FillValue = " "; char WMO_INST_TYPE(N_PROF, STRING4); WMO_INST_TYPE:long_name = "Coded instrument type”; WMO_INST_TYPE:conventions = "Argo reference table 8"; WMO_INST_TYPE:_FillValue = " "; double JULD(N_PROF); JULD:long_name = "Julian day (UTC) of the station relative to REFERENCE_DATE_TIME"; JULD:standard_name = "time";

#### `um:p021:s2.2.2:16:6e550ea6` (both)
UM p.21, 2.2.2 Dimensions

> JULD:units = "days since 1950-01-01 00:00:00 UTC"; JULD:conventions = "Relative julian days with decimal part (as parts of day)"; JULD:resolution = X; JULD:_FillValue = 999999.; JULD:axis = "T"; char JULD_QC(N_PROF); JULD_QC:long_name = "Quality on date and time"; JULD_QC:conventions = "Argo reference table 2"; JULD_QC:_FillValue = " "; double JULD_LOCATION(N_PROF); JULD_LOCATION:long_name = "Julian day (UTC) of the location relative to REFERENCE_DATE_TIME";

#### `um:p021:s2.2.2:19:86b1f7a6` (blind only)
UM p.21, 2.2.2 Dimensions

> Firmware version of the float. Example : "013108" The dimension STRING32 instead of STRING64 remains accepted. Instrument type from WMO code table 1770. A subset of WMO table 1770 is documented in the reference table 8 (https://vocab.nerc.ac.uk/collection/R08/). Example : 846 : Webb Research float, Seabird sensor Julian day of the profile. The integer part represents the day, the decimal part represents the time of the profile. Date and time are in Universal Time. The Julian day is relative to REFERENCE_DATE_TIME. Example : 18833.8013889885 : July 25 2001 19:14:00 Quality flag on JULD date and time.

## m10 (partial)

**Question:** How do the data files keep track of when a profile was taken, and when was float 1900121's first profile?

**Draft:** qc:p011:s2.1.2:00, um:p021:s2.2.2:16

**Blind:** um:p019:s2.2.2:06, um:p021:s2.2.2:15, um:p021:s2.2.2:16, um:p021:s2.2.2:19

**Recommendation:** Add the three manual definitions of JULD. Keep the draft-only chunk, which both sets use for the paraphrase m09.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p011:s2.1.2:00:31ba2e1e` (draft only)
QC p.11, 2.1.2 Quality control tests on vertical profiles

> The following tests are applied in real-time on vertical profile data. Test 1. Platform identification test Every data centre handling float data and posting them on the GTS will need to prepare a metadata file for each float and in this is the WMO ID number that corresponds to each float ptt. There is no reason why, except because of a mistake, an unknown float ID should appear on the GTS. Action: If the correspondence between the float ptt cannot be matched to the correct WMO ID number, then none of the data from the float should be distributed on the GTS. Test 2. Impossible date test This test requires that the Julian day of a float profile be later than 1st January 1997 and earlier than the current date of the check (in UTC time). Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that:

#### `um:p019:s2.2.2:06:5f4a0024` (blind only)
UM p.19, 2.2.2 Dimensions

> Comment This field contains the type of data contained in the file. The list of acceptable data types is in the reference table 1 (https://vocab.nerc.ac.uk/collection/R0 1/). Example : Argo profile File format version Example : “3.1” Version number of the data handbook. This field indicates that the data contained in this file are managed according to the policy described in the Argo data management handbook. Example : “1.0” Date of reference for Julian days. The recommended reference date time is “19500101000000” : January 1st 1950 00:00:00 Date and time (UTC) of creation of this file. Format : YYYYMMDDHHMISS Example : 20011229161700 :

#### `um:p021:s2.2.2:15:81eaca1c` (blind only)
UM p.21, 2.2.2 Dimensions

> number of the float"; FLOAT_SERIAL_NO:_FillValue = " "; char FIRMWARE_VERSION(N_PROF, STRING64); FIRMWARE_VERSION:long_name = "Instrument firmware version"; FIRMWARE_VERSION:_FillValue = " "; char WMO_INST_TYPE(N_PROF, STRING4); WMO_INST_TYPE:long_name = "Coded instrument type”; WMO_INST_TYPE:conventions = "Argo reference table 8"; WMO_INST_TYPE:_FillValue = " "; double JULD(N_PROF); JULD:long_name = "Julian day (UTC) of the station relative to REFERENCE_DATE_TIME"; JULD:standard_name = "time";

#### `um:p021:s2.2.2:16:6e550ea6` (both)
UM p.21, 2.2.2 Dimensions

> JULD:units = "days since 1950-01-01 00:00:00 UTC"; JULD:conventions = "Relative julian days with decimal part (as parts of day)"; JULD:resolution = X; JULD:_FillValue = 999999.; JULD:axis = "T"; char JULD_QC(N_PROF); JULD_QC:long_name = "Quality on date and time"; JULD_QC:conventions = "Argo reference table 2"; JULD_QC:_FillValue = " "; double JULD_LOCATION(N_PROF); JULD_LOCATION:long_name = "Julian day (UTC) of the location relative to REFERENCE_DATE_TIME";

#### `um:p021:s2.2.2:19:86b1f7a6` (blind only)
UM p.21, 2.2.2 Dimensions

> Firmware version of the float. Example : "013108" The dimension STRING32 instead of STRING64 remains accepted. Instrument type from WMO code table 1770. A subset of WMO table 1770 is documented in the reference table 8 (https://vocab.nerc.ac.uk/collection/R08/). Example : 846 : Webb Research float, Seabird sensor Julian day of the profile. The integer part represents the day, the decimal part represents the time of the profile. Date and time are in Universal Time. The Julian day is relative to REFERENCE_DATE_TIME. Example : 18833.8013889885 : July 25 2001 19:14:00 Quality flag on JULD date and time.

## m11 (partial)

**Question:** What range of dates does the Impossible date test accept, and on what date did float 2900228 record its last profile?

**Draft:** qc:p011:s2.1.2:00, qc:p011:s2.1.2:01

**Blind:** qc:p011:s2.1.2:00, qc:p011:s2.1.2:01, qc:p092:s4:00, qc:p092:s4:01

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p011:s2.1.2:00:31ba2e1e` (both)
QC p.11, 2.1.2 Quality control tests on vertical profiles

> The following tests are applied in real-time on vertical profile data. Test 1. Platform identification test Every data centre handling float data and posting them on the GTS will need to prepare a metadata file for each float and in this is the WMO ID number that corresponds to each float ptt. There is no reason why, except because of a mistake, an unknown float ID should appear on the GTS. Action: If the correspondence between the float ptt cannot be matched to the correct WMO ID number, then none of the data from the float should be distributed on the GTS. Test 2. Impossible date test This test requires that the Julian day of a float profile be later than 1st January 1997 and earlier than the current date of the check (in UTC time). Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that:

#### `qc:p011:s2.1.2:01:29edf867` (both)
QC p.11, 2.1.2 Quality control tests on vertical profiles

> 17167 <= JULD < UTC date of check Action: If JULD of a profile fails this test, the date of the profile should be flagged as bad data (‘4’), and none of the data from the profile should be distributed on the GTS. Test 3. Impossible location test This test requires that the observation latitude and longitude from a float profile be sensible. • Latitude in range −90° to 90° • Longitude in range −180° to 180° Action: If either latitude or longitude fails this test, the position should be flagged as bad data (‘4’). The data from the profile should be distributed on the GTS, because there is a QC flag in BUFR message to identify a bad location. Test 4.

#### `qc:p092:s4:00:b78fbce2` (blind only)
QC p.92, 4 Real-time procedures on trajectory file data

> The following quality control tests are applied in real-time to data in the trajectory files. Test 1. Platform identification test (This test is not needed for traj files.) Every centre handling float data and posting them to the GTS will need to prepare a metadata file for each float and in this is the WMO number that corresponds to each float ptt. There is no reason why, except because of a mistake, an unknown float ID should appear on the GTS. Action: If the correspondence between the float ptt cannot be matched to the correct WMO number, then none of the data from the float should be distributed on the GTS. Test 2. Impossible date test This test requires that the Julian day of a float profile be later than 1st January 1997 and earlier than the current date of the check (in UTC time).

#### `qc:p092:s4:01:00849797` (blind only)
QC p.92, 4 Real-time procedures on trajectory file data

> Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that: 17167 <= JULD < UTC date of check. Action: If JULD of a profile fails this test, the date of the profile should be flagged as bad data (‘4’). Test 3. Impossible location test This test requires that the observation latitude and longitude from a float profile be sensible. • Latitude in range −90° to 90° • Longitude in range −180° to 180° Action: If either latitude or longitude fails this test, the position should be flagged as bad data (‘4’). Test 4. Position on land test This test requires that the observation latitude and longitude from a float profile be located in an ocean.

## m12 (partial)

**Question:** What temperature range does the Global range test accept, and what is the highest temperature recorded in the dataset?

**Draft:** qc:p012:s2.1.2:05, qc:p012:s2.1.2:06

**Blind:** qc:p012:s2.1.2:05, qc:p012:s2.1.2:06, qc:p093:s4:04, qc:p093:s4:05

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p012:s2.1.2:05:4cbc556b` (both)
QC p.12, 2.1.2 Quality control tests on vertical profiles

> Floats that use the ARGOS system to obtain positions can use Test 20 in Section 4.) Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the ocean. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 psu. Action:

#### `qc:p012:s2.1.2:06:3021c030` (both)
QC p.12, 2.1.2 Quality control tests on vertical profiles

> If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'. If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 psu, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified.

#### `qc:p093:s4:04:abe30eeb` (blind only)
QC p.93, 4 Real-time procedures on trajectory file data

> Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the oceans. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 PSU. Action: If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'.

#### `qc:p093:s4:05:1f909b15` (blind only)
QC p.93, 4 Real-time procedures on trajectory file data

> If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 PSU, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified. In this case, specific ranges for observations from the Mediterranean Sea and the Red Sea further restrict what are considered sensible values. The Red Sea is defined by the region 10N, 40E; 20N, 50E; 30N, 30E; 10N, 40E.

## m13 (partial)

**Question:** What is the saltiest water the quality checks accept as realistic, and what is the highest salinity recorded anywhere in the dataset?

**Draft:** qc:p012:s2.1.2:05, qc:p012:s2.1.2:06

**Blind:** qc:p012:s2.1.2:05, qc:p012:s2.1.2:06, qc:p093:s4:04, qc:p093:s4:05

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p012:s2.1.2:05:4cbc556b` (both)
QC p.12, 2.1.2 Quality control tests on vertical profiles

> Floats that use the ARGOS system to obtain positions can use Test 20 in Section 4.) Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the ocean. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 psu. Action:

#### `qc:p012:s2.1.2:06:3021c030` (both)
QC p.12, 2.1.2 Quality control tests on vertical profiles

> If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'. If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 psu, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified.

#### `qc:p093:s4:04:abe30eeb` (blind only)
QC p.93, 4 Real-time procedures on trajectory file data

> Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the oceans. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 PSU. Action: If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'.

#### `qc:p093:s4:05:1f909b15` (blind only)
QC p.93, 4 Real-time procedures on trajectory file data

> If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 PSU, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified. In this case, specific ranges for observations from the Mediterranean Sea and the Red Sea further restrict what are considered sensible values. The Red Sea is defined by the region 10N, 40E; 20N, 50E; 30N, 30E; 10N, 40E.

## m14 (partial)

**Question:** What is the coldest water the checks consider believable, and what is the lowest temperature recorded in the dataset?

**Draft:** qc:p012:s2.1.2:05, qc:p012:s2.1.2:06

**Blind:** qc:p012:s2.1.2:05, qc:p012:s2.1.2:06, qc:p093:s4:04, qc:p093:s4:05

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p012:s2.1.2:05:4cbc556b` (both)
QC p.12, 2.1.2 Quality control tests on vertical profiles

> Floats that use the ARGOS system to obtain positions can use Test 20 in Section 4.) Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the ocean. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 psu. Action:

#### `qc:p012:s2.1.2:06:3021c030` (both)
QC p.12, 2.1.2 Quality control tests on vertical profiles

> If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'. If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 psu, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified.

#### `qc:p093:s4:04:abe30eeb` (blind only)
QC p.93, 4 Real-time procedures on trajectory file data

> Test 6. Global range test This test applies a gross filter on the observed values of pressure (PRES), temperature (TEMP) and salinity (PSAL). The ranges need to accommodate all the expected extremes encountered in the oceans. • Pressure cannot be less than –5 dbar. • Pressure in the range –5 to –2.4 dbar should be considered 'probably bad'. The limit of 2.4 dbar is determined based on feedback from operational users. • Temperature should be in the range –2.5 to 40.0°C. • Salinity should be in the range 2 to 41.0 PSU. Action: If PRES < –5dbar, then PRES_QC = '4', TEMP_QC = '4', PSAL_QC = '4'.

#### `qc:p093:s4:05:1f909b15` (blind only)
QC p.93, 4 Real-time procedures on trajectory file data

> If –5dbar <= PRES <= –2.4dbar, then PRES_QC = '3', TEMP_QC = '3', PSAL_QC = '3'. If TEMP values are outside of the range –2.5 to 40.0°C, then TEMP_QC = '4'. If PSAL values are outside of the range 2 to 41.0 PSU, then PSAL_QC = '4'. Test 7. Regional range test This test applies to certain regions of the world where conditions can be further qualified. In this case, specific ranges for observations from the Mediterranean Sea and the Red Sea further restrict what are considered sensible values. The Red Sea is defined by the region 10N, 40E; 20N, 50E; 30N, 30E; 10N, 40E.

## m15 (partial)

**Question:** What depth does the Deep-Argo program aim to sample to, and what is the deepest pressure reached by any float in the dataset?

**Draft:** qc:p031:s2.6:00

**Blind:** qc:p031:s2.6:00, qc:p075:s3.10:00

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p031:s2.6:00:c2666099` (both)
QC p.31, 2.6 Real-time quality control tests and adjustments for DeepArgo vertical profiles from SBE CTDs

> The Deep-Argo program aims to sample temperature and salinity over the full ocean depth to 6000 dbar. There are two Sea-Bird CTDs that are capable of deep sampling: the SBE-61 (used on Deep APEX and Deep SOLO), and the Deep SBE-41CP (used on Deep NINJA and Deep ARVOR). Users are warned that their salinity data show a bias that is dependent on pressure, due to compressibility effects. Note that after 1 November 2026, Sea-Bird use a revised CPCOR value to calculate salinity onboard all their CTDs. SBS CTDs with the original CPCOR value are identifiable in the Argo meta files by PREDEPLOYMENT_CALIB_COEFFICIENT containing the char string:

#### `qc:p075:s3.10:00:f3517a03` (blind only)
QC p.75, 3.10 Delayed-mode procedures for Deep-Argo data from SBE CTDs

> The Deep-Argo program aims to sample temperature and salinity over the full ocean depth to 6000 dbar. There are two Sea-Bird CTDs that are capable of deep sampling: the SBE-61 (used on the Deep APEX and the Deep SOLO) and the Deep SBE-41CP (used on the Deep NINJA and the Deep ARVOR). However, their salinity data show a bias that is dependent on pressure, due to compressibility effects. In the manufacturer calibration of the SBE CTDs, the correction term for compressibility effects on conductivity is referred to as CPcor.

## m16 (partial)

**Question:** What latitude and longitude ranges does the Impossible location test accept, and how far south did any profile in the dataset go?

**Draft:** qc:p011:s2.1.2:01

**Blind:** qc:p011:s2.1.2:01, qc:p092:s4:01

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p011:s2.1.2:01:29edf867` (both)
QC p.11, 2.1.2 Quality control tests on vertical profiles

> 17167 <= JULD < UTC date of check Action: If JULD of a profile fails this test, the date of the profile should be flagged as bad data (‘4’), and none of the data from the profile should be distributed on the GTS. Test 3. Impossible location test This test requires that the observation latitude and longitude from a float profile be sensible. • Latitude in range −90° to 90° • Longitude in range −180° to 180° Action: If either latitude or longitude fails this test, the position should be flagged as bad data (‘4’). The data from the profile should be distributed on the GTS, because there is a QC flag in BUFR message to identify a bad location. Test 4.

#### `qc:p092:s4:01:00849797` (blind only)
QC p.92, 4 Real-time procedures on trajectory file data

> Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that: 17167 <= JULD < UTC date of check. Action: If JULD of a profile fails this test, the date of the profile should be flagged as bad data (‘4’). Test 3. Impossible location test This test requires that the observation latitude and longitude from a float profile be sensible. • Latitude in range −90° to 90° • Longitude in range −180° to 180° Action: If either latitude or longitude fails this test, the position should be flagged as bad data (‘4’). Test 4. Position on land test This test requires that the observation latitude and longitude from a float profile be located in an ocean.

## m17 (partial)

**Question:** What makes a reported position sensible in the quality checks, and what is the northernmost latitude of any profile in the dataset?

**Draft:** qc:p011:s2.1.2:01

**Blind:** qc:p011:s2.1.2:01, qc:p011:s2.1.2:02, qc:p092:s4:01

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p011:s2.1.2:01:29edf867` (both)
QC p.11, 2.1.2 Quality control tests on vertical profiles

> 17167 <= JULD < UTC date of check Action: If JULD of a profile fails this test, the date of the profile should be flagged as bad data (‘4’), and none of the data from the profile should be distributed on the GTS. Test 3. Impossible location test This test requires that the observation latitude and longitude from a float profile be sensible. • Latitude in range −90° to 90° • Longitude in range −180° to 180° Action: If either latitude or longitude fails this test, the position should be flagged as bad data (‘4’). The data from the profile should be distributed on the GTS, because there is a QC flag in BUFR message to identify a bad location. Test 4.

#### `qc:p011:s2.1.2:02:2f3c8e31` (blind only)
QC p.11, 2.1.2 Quality control tests on vertical profiles

> Position on land test This test requires that the observation latitude and longitude from a float profile be located in an ocean. Use can be made of any topography/bathymetry file that allows an automatic test to check if a position is located on land. We suggest the use of at least the 5-minute bathymetry file that is generally available. This is commonly called ETOPO5/TerrainBase and can be downloaded from: https://www.ncei.noaa.gov/access/metadata/landing-page/bin/iso?id=gov.noaa.ngdc.mgg.dem:3141 Action: If a position is not located in an ocean, the position should be flagged as bad data (‘4’).

#### `qc:p092:s4:01:00849797` (blind only)
QC p.92, 4 Real-time procedures on trajectory file data

> Hence if JULD = number of days elapsed since 1st January 1950, then this test checks that: 17167 <= JULD < UTC date of check. Action: If JULD of a profile fails this test, the date of the profile should be flagged as bad data (‘4’). Test 3. Impossible location test This test requires that the observation latitude and longitude from a float profile be sensible. • Latitude in range −90° to 90° • Longitude in range −180° to 180° Action: If either latitude or longitude fails this test, the position should be flagged as bad data (‘4’). Test 4. Position on land test This test requires that the observation latitude and longitude from a float profile be located in an ocean.

## m18 (partial)

**Question:** What is a float cycle, and what is the latest cycle number of float 2900226?

**Draft:** um:p015:s1.6:00, um:p016:s1.6:02

**Blind:** um:p015:s1.6:00

**Recommendation:** Drop the draft-only chunk: it covers cycle numbering, not what a cycle is.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `um:p015:s1.6:00:b86dd302` (both)
UM p.15, 1.6 Argo float cycles

> A typical Argo float drifts for four years or more in the ocean. It continuously performs measurement cycles. A cycle is defined as a series of actions made by a float and includes either a descending profile or an ascending profile (or, rarely, both); it may also include immersion drift or surface drift. An Argo cycle starts with a descent toward deep water, usually from the surface. It ends after the next programmed ascent to the surface, and if begun, after the full surface interval has been completed. During the surface interval, data transmission typically occurs but it is not a requirement for a cycle to have occurred Each cycle of a float has a unique number, increased by one after each ascent to shallow water. For most floats, this will be the cycle number transmitted by the float. In some cases, this number will need to be calculated by the operator.

#### `um:p016:s1.6:02:3d28d88a` (draft only)
UM p.16, 1.6 Argo float cycles

> A typical Argo float cycle during 3 years or more in the ocean. A more detailed cycle description is available in reference table 15 (https://vocab.nerc.ac.uk/collection/R15/), chapter §3.15. Cycle naming convention Float cycle numbers usually start at 1. The next cycles are increasing numbers (e.g. 2, 3,…N). If the float reports cycle number, this is what should be used in all Argo files. Very conveniently some floats transmit their configuration during the transmissions before they descend for profile 1. Cycle 0 contains the first surface drift with technical data transmission or configuration information. This data is reported in the technical data files. Cycle 0 may contain subsurface measurements if a descending/ascending profile is performed before any data transmission.

## m20 (partial)

**Question:** What is PSAL, and what is the average salinity between 200 and 1000 dbar for float 2900226, cycle 1?

**Draft:** um:p020:s2.2.2:13, um:p031:s2.3.2:12, um:p060:s2.4.5:37

**Blind:** um:p020:s2.2.2:12, um:p020:s2.2.2:13, um:p031:s2.3.2:12, um:p060:s2.4.5:37

**Recommendation:** Skip the extra: its text breaks off before defining PSAL.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `um:p020:s2.2.2:12:d08d2115` (blind only)
UM p.20, 2.2.2 Dimensions

> Comment WMO float identifier. WMO is the World Meteorological Organization. This platform number is unique. Example : 6900045 Name of the project that operates the float. Multiple projects can be separated by commas. Example: “GYROSCOPE, GMMC” Name of the principal investigator responsible for the profiling float. Example: “Julia UITZ”. Valid PI names are listed in reference table R40 ( https://vocab.nerc.ac.uk/collection/R40/). Multiple names can be concatenated, separated by commas. List of parameters contained in this profile. The parameter names are listed in reference table 3 (https://vocab.nerc.ac.uk/collection/R03/). Examples : TEMP, PSAL, CNDC TEMP : temperature PSAL :

#### `um:p020:s2.2.2:13:5806b354` (both)
UM p.20, 2.2.2 Dimensions

> practical salinity CNDC : conductivity Float cycle number. See §1.6: float cycle definition. Type of profile on which measurement occurs. A : ascending profile D : descending profile Code for the data centre in charge of the float data management. The data centre codes are described in the reference table 4 (https://vocab.nerc.ac.uk/collection/R04/). Example : “ME" for MEDS Unique identifier of the profile in the data centre. Data centres may have different identifier schemes. DC_REFERENCE is therefore not unique across data centres. Degree of processing the data has passed through. The data state indicator is described in the reference table 6 (https://vocab.nerc.ac.uk/collection/R06/).

#### `um:p031:s2.3.2:12:54de1843` (both)
UM p.31, 2.3.2 Dimensions and definitions

> "PRES"," TEMP", "PSAL", "CNDC", "DOXY", etc "PRES": pressure "TEMP" : temperature "PSAL" : practical salinity "CNDC" :electrical conductivity "DOXY" : dissolved oxygen Code for the data centre in charge of the float data management. The data centre codes are described in the reference table 4 (https://vocab.nerc.ac.uk/collection/R04/).
> DATA_STATE_INDICATOR PLATFORM_TYPE FLOAT_SERIAL_NO FIRMWARE_VERSION WMO_INST_TYPE POSITIONING_SYSTEM

#### `um:p060:s2.4.5:37:2b0fdea6` (both)
UM p.60, 2.4.5 Float deployment and mission information

> Comment Names of the parameters measured by float sensors or derived from float measurements. The parameter names are listed in reference table 3 (https://vocab.nerc.ac.uk/collection/R03/). Examples : TEMP, PSAL, CNDC TEMP : temperature in Celsius PSAL : practical salinity in psu CNDC : conductivity in mhos/m For multiple sensors and parameters, follow §3.3.1 rule.
> PARAMETER_S ENSOR
> char PARAMETER_SENSOR(N_PARAM, STRING128); PARAMETER:long_name = "Name of the sensor that measures this

## m21 (partial)

**Question:** Which parameters does a core Argo profile file contain, and how deep did float 1902673 go on cycle 15?

**Draft:** um:p067:s2.6:00, um:p090:s4.1:01

**Blind:** um:p017:s2.2:00, um:p090:s4.1:01

**Recommendation:** Add the direct statement of core parameters. Drop the draft chunk that omits pressure.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `um:p017:s2.2:00:688fb7cc` (blind only)
UM p.17, 2.2 Core-Argo profile format version 3.1

> An Argo single-cycle profile file contains a set of profiles from a single cycle. The minimum number is one profile per cycle. There is no defined maximum number of profiles per cycle. Core-Argo profile contains the CTD sensor parameters (pressure, temperature, salinity, conductivity) that are measured with the same vertical sampling scheme and at the same location and time. Additional parameters from other sensors are stored in a B-Argo profile file. The B-profile file is very similar to core-Argo profile file; its additional features are listed in §2.6 Some specialty floats collect additional profiles per cycle. These specialty profiles contain parameters measured at pressure levels that are different from the CTD levels, and can be at locations and time that are different from the primary profile.

#### `um:p067:s2.6:00:23b3cec9` (draft only)
UM p.67, 2.6 B-Argo profile format additional features

> A B-Argo profile/trajectory file contains all the parameters from a float, except the core-Argo parameters temperature, salinity, conductivity (TEMP, PSAL, CNDC). A float that performs only CTD measurements does not have B-Argo data files. To accommodate non-core parameters, a series of optional additions to core-Argo profile/trajectory formats are listed here.
> 2.6.1 Pressure axis management in core-Argo and b-Argo profile files This section contains information on pressure axis management for core-Argo and b-Argo profile and trajectory files. The vertical pressure levels PRES is the simple and unambiguous link between the parameters in the core- and b- profiles. The same PRES is recorded in the core-Argo and b-Argo profile files.

#### `um:p090:s4.1:01:5c8e46d8` (both)
UM p.90, 4.1 File naming convention on GDACs

> 4.1.1 Core-Argo individual profile files The individual profile files are provided by the DACs (Data Assembly Centres). The core-Argo profile files contain the core parameters provided by a float: pressure, temperature, salinity, conductivity (PRES, TEMP, PSAL, CNDC). All additional parameters are managed in B-Argo data files (see §0). For floats that collect no more than 1 ascending and 1 descending profile per cycle the file names for individual profiles are <R/D><FloatWmoID>_<XXX><D>.nc where : ● The initial R indicates Real-Time data, the initial D indicates Delayed-Mode data ● XXX is the cycle number ● The second D indicates a descending profile (profiles without this D are collected during ascent).

## m22 (partial)

**Question:** What is it called when a salinity sensor slowly reads too high or too low, and what is the minimum salinity in float 1900121, cycle 10?

**Draft:** qc:p052:s3.5.3:00, qc:p052:s3.5.3:01, qc:p061:s3.6.1:00

**Blind:** qc:p052:s3.5.3:00, qc:p052:s3.5.3:01, qc:p061:s3.6:00

**Recommendation:** Add the chunk that defines sensor drift. Drop the draft chunk that only uses the term.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p052:s3.5.3:00:86065709` (both)
QC p.52, 3.5.3 Evaluating salinity sensor drift and offset

> The free-moving nature of profiling floats means that most float salinity measurements are without accompanying in-situ “ground truth” data for absolute calibration (such as those afforded by shipboard CTD measurements). Therefore, Argo delayed-mode procedures for checking salinity sensor calibration drift and offset rely on reference datasets and linear regression analysis. However, since the ocean has inherent spatial and temporal variabilities, these adjustments are subject to uncertainties. Users should include the supplied error estimates in their usage of Argo delayed-mode salinity data. Sensor calibration drift and offset can be identified in the trend of DS over time, where DS is the difference in salinity between float-measured values and objective estimates.

#### `qc:p052:s3.5.3:01:e6e5390e` (both)
QC p.52, 3.5.3 Evaluating salinity sensor drift and offset

> If ΔS = a + bt, where t is time, then a is the offset and b is the drift rate. Note that these drifts and offsets can be sensor-related, or they can be real ocean events that appear like sensor drifts and offsets. Evaluation by ocean salinity experts is needed to distinguish between sensor errors and real ocean events.

#### `qc:p061:s3.6.1:00:b556f6b6` (draft only)
QC p.61, 3.6.1 Do not confuse natural variability with sensor drift

> Salinity sensor drift in profiling float data is diagnosed by comparing time series of float data to nearby reference data. The comparisons are best done on isotherms that have the least salinity variability. These are usually deep isotherms where water masses have relatively uniform salinity ranges that are stable over time. Ideally (even though this is not always possible), sensor drift should be diagnosed by examining multiple water masses, or multiple isotherms, so that natural variability in one water mass is not misinterpreted as sensor drift. Natural variability can include floats moving to another area with different water masses, or floats crossing oceanic fronts and eddies, or temporal variability in the reference data, etc. Tips:

#### `qc:p061:s3.6:00:837bed14` (blind only)
QC p.61, 3.6 Best practices and examples on how to treat salinity sensor drift in delayed-mode

> This section provides some examples on how to treat float salinity data that are affected by sensor drift in order to produce optimal adjustment in delayed-mode. More regional examples can be found in "DMQC Cookbook for core Argo parameters" (http://doi.org/10.13155/78994). Sensor drift is the temporal drift of measurements caused by physical changes in the sensor that progress over time. In addition to sensor drift, measurements can also be affected by random irregularities, such as spikes, that are caused by trapped particles or contamination, but these will usually clear with time. Please refer to Section 3.5 for the complete set of Argo delayed-mode procedures for salinity.

## m23 (partial)

**Question:** When might an expert decide to adjust a float's salinity readings, and what was the average salinity of float 1902670 over the top 100 dbar in cycle 5?

**Draft:** qc:p054:s3.5.4:00, qc:p054:s3.5.4:01, qc:p059:sfig59:01

**Blind:** qc:p054:s3.5.4:00, qc:p054:s3.5.4:01, qc:p057:s3.5.6:02, qc:p057:s3.5.6:03, qc:p059:sfig59:01, qc:p070:sfig70:00

**Recommendation:** Add the extras: each states the answer or a needed part of it, often the same rule in the other manual or the trajectory chapter.

- [ ] accept  - [ ] keep draft  - [ ] other: ______

#### `qc:p054:s3.5.4:00:219bb9de` (both)
QC p.54, 3.5.4 When to adjust float salinity for sensor drift and offset

> If the delayed-mode operator determines that salinity sensor drift and/or offset has occurred, then DS should be used to adjust float salinity, starting from when DS = 0 (or from cycle 0 for offsets), so as to model the continous nature of sensor drift. In general, the CTD_for_DMQC reference data can resolve sensor drift above background variability to 2000 dbar when the magnitude of sensor drift eventually exceeds 0.01 at some time in the float's life. For these general cases, if the sensor drift does not exceed the 0.01 uncertainty throughout the float's life, then it is recommended to not adjust float salinity. Please note that there are special cases where this uncertainty can be reduced; for example:

#### `qc:p054:s3.5.4:01:630fccfe` (both)
QC p.54, 3.5.4 When to adjust float salinity for sensor drift and offset

> if there are nearby high-quality contemporaneous CTD casts that can be used to check float salinity, or if the float is in an area of the world's oceans with very little T-S variability. For these special cases with reduced uncertainty, the decision to apply salinity adjustment can be refined and the delayed-mode operator may consider adjusting for salinity sensor drift of magnitude < 0.01. More examples on how to treat salinity sensor drift in delayed-mode can be found in Section 3.6. Additional resources can be found in "DMQC Cookbook for core Argo parameters" (http://doi.org/10.13155/78994).

#### `qc:p057:s3.5.6:02:ab126cfd` (blind only)
QC p.57, 3.5.6 Assigning adjusted salinity, error estimates, and QC flags

> For float salinity that are considered bad and unadjustable in delayed-mode For example, large jumps in salinity from one cycle to another, salinity offset that has significant verical variation, or extreme behavior where the relative vertical T-S shape does not match good data. These measurements are bad and unadjustable: PSAL_ADJUSTED = FillValue; PSAL_ADJUSTED_QC = ‘4’; PSAL_QC = '4'; PSAL_ADJUSTED_ERROR = FillValue. For float salinity affected by instrument errors that are considered adjustable in delayed-mode These are measurements that are affected by instrument errors whose effects can be rectified by delayed-mode adjustments.

#### `qc:p057:s3.5.6:03:65eb2d8f` (blind only)
QC p.57, 3.5.6 Assigning adjusted salinity, error estimates, and QC flags

> These include minor calibration offset and minor sensor drift that do not have significant vertical variation, where the data still retain a relative vertical T-S shape that is close to good data. When an adjustment has been applied: PSAL_ADJUSTED = original value + adjustment recommended by regression analysis, or adjustment provided by PI. PSAL_ADJUSTED_QC = ‘1’ or ‘2’. For PSAL_ADJUSTED_ERROR, if a measurement has been adjusted for more than one instrument error, operators should propagate the uncertainties from all the adjustments. PSAL_ADJUSTED_ERROR = maximum [ (∑adjustment_error2)1/2, 0.01], where “adjustment_error” is the uncertainty from each adjustment. These can be uncertainty from sensor drift adjustment, uncertainty from conductivity cell thermal mass adjustment, etc.

#### `qc:p059:sfig59:01:1ef87dcb` (both)
QC p.59, 3.5.7 Summary flowchart of salinity delayed-mode procedures

> no sensor error has been detected, or sensor drift and/or offset is not significant (less than max of 2 x statistical uncertainty and instrument accuracy): no adjustment needed; PSAL_ADJUSTED = PSAL (original value), PSAL_ADJUSTED_ERROR = max of the adjustment error term and 0.01, or uncertainty provided by the PI, PSAL_ADJUSTED_QC = 1, 2 or 3. Outcome B: sensor drift and/or offset has been detected and is significant (greater than max of 2 x statistical uncertainty and instrument accuracy): apply adjustment, or declare unadjustable. If adjusted:

#### `qc:p070:sfig70:00:a08b4f3b` (blind only)
QC p.70, 3.6.5 Summary: decision tree for how to treat salinity sensor drift

> Decision tree for how to treat salinity sensor drift. Question 1: delta S detected, sensor drift? No: good data, no adjustment needed, natural variability. Yes: question 2. Question 2: good profile-to-profile stability? No: bad data, not adjustable. Yes: question 3. Question 3: is delta S vertically uniform? No: bad data, not adjustable. Yes: adjustable data.

