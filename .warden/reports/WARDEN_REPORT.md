# Warden Scan Report

**Status:** FAIL  
**Quality Score:** 8.7/10  
**Total Findings:** 1

## Frame Results

| Frame | Status | Findings |
|-------|--------|----------|
| security | failed | 0 |
| spec | skipped | 0 |
| antipattern | passed | 0 |
| architecture | passed | 0 |
| resilience | passed | 0 |
| orphan | passed | 0 |
| config | passed | 0 |
| fuzz | warning | 1 |
| property | passed | 0 |

## Findings

### [HIGH] fuzz-taint-fuzz-user_input-cursor.execute

**Location:** `freemcp_tp_control.py:9`  
**Message:** Taint source at line 9 flows to cursor.execute — high-priority fuzz target


## Baseline Summary

| Metric | Count |
|--------|-------|
| New findings | 1 |
| Existing debt | 1 |
| Score (all findings) | 8.7/10 |

