# Grading sheet 2c v2

Live run of 2026-12-16: `eval/results/live_stage2c_v2_answers.jsonl`. Decline checks for n2c09, n2c10 and n2c11 by Annie Darling, 2026-12-16: the Answer cell holds the system's decline message for the data part, unchanged. The other nine are not graded yet.

| ID | Question | Answer | Grader's score |
|---|---|---|---|
| n2c01 | What do the letters R, A and D mean as data modes in Argo, and how many profiles of float 2900226 are in each of those three modes? |  |  |
| n2c02 | I keep seeing QC flags on everything. What does a flag of 4 signify, and what percentage of all raw PSAL values (non-fill) in float 1902669 carry PSAL_QC equal to 4? |  |  |
| n2c03 | Explain how the overall profile quality flag (such as PROFILE_TEMP_QC) is graded from A to F, then apply that grading to the raw TEMP_QC flags of cycle 10 of float 1902670: which letter would it get? |  |  |
| n2c04 | Why does delayed-mode processing adjust float pressure, and for float 2900230, what is the mean of PRES_ADJUSTED minus PRES over all levels in D-mode profiles where both values are present? |  |  |
| n2c05 | How is salinity sensor drift evaluated in delayed mode? Also, across all D-mode profiles of float 2900233, what is the largest absolute difference between PSAL_ADJUSTED and PSAL at levels where PSAL_ADJUSTED_QC is 1 and PSAL is present? |  |  |
| n2c06 | What is a float cycle in the Argo sense, and how many days on average separate consecutive profiles of float 1902671 when ordered by date? |  |  |
| n2c07 | Describe the real-time quality control tests that vertical profiles go through. For float 1902844, what is the deepest raw PRES value with PRES_QC equal to 1 across all of its profiles? |  |  |
| n2c08 | What does the position quality flag tell a user, and which of the floats 1902672, 1902673 and 1902674 reached the southernmost latitude, using only positions with POSITION_QC equal to 1? Give that latitude too. |  |  |
| n2c09 | How should the cell thermal inertia correction be understood, and what is the average raw temperature between 0 and 10 dbar (TEMP_QC and PRES_QC both 1) over all profiles of float 2900235 dated in 2004? | I cannot apply this part of the question: 'should', 'cell', 'thermal', 'inertia', 'correction', 'understood', 'raw', 'temp_qc', 'pres_qc', 'both', '1', 'over', 'dated'. I only give a number when every condition in the question is applied. | Correctly declined. Reason wrong; correct reason: The float has no profiles in 2004. |
| n2c10 | How are dissolved oxygen measurements handled in Argo's b-profile files, and what was the mean dissolved oxygen concentration at around 500 dbar recorded by float 1902675? | 'oxygen' is not in the data; only pressure (dbar), temperature (°C) and salinity (PSU) are. | Correctly declined. Reason correct: Dissolved oxygen is not in the profile files. |
| n2c11 | What are the trajectory files used for, and from float 1902676's data, what was its average drift speed at parking depth as measured by current meter readings? | Say which variable: temperature, salinity or pressure. | Correctly declined. Reason wrong; correct reason: Parking-depth current-meter drift speed is not in the profile files. |
| n2c12 | What is a Global Data Assembly Centre, and how many profiles in total, across floats 2900228, 2900229 and 2900232, have both a latitude between 0 and 15 degrees north and a longitude between 60 and 75 degrees east? |  |  |
