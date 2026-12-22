# Warden Smoke Deepscan Output

| Field | Value |
|-------|-------|
| Date | 2026-05-01 22:50:07 |
| Target | `/Users/alperduzgun/Development/Personal/freemcp.space-backend` |
| Warden version | v2.5.0 |
| Branch | feat/resilience-autoimprove-657 |
| HEAD | d268c6c |
| Frames | `resilience,security` |
| Level | standard |
| Duration | 120s |
| Exit code | 124 (TIMEOUT) |

## Cache Cleanup

  - cache: removed (3 files)
  - baseline: not present (skip)
  - intelligence: removed (3 files)


## Finding Counts (grep-based)

| Severity | Count |
|----------|-------|
| HIGH/CRITICAL | 0 |
| MEDIUM | 0 |
| LOW | 0 |
| INFO | 0 |
| Total finding refs | 0 |

## Raw Scan Output

```
2026-05-01 22:50:12 [debug    ] auto_generated_secret_key      key_length=43 message='SECRET_KEY was empty. Auto-generated a random key for development. Set SECRET_KEY in .env for production use.'
⚠️  No pre-computed intelligence found. Run 'warden init' first for optimal CI 
performance.

                                                             --               
                                                          -------             
                                                       -------------          
                                                    ---------  --------       
                                                ----------        ---------   
                                            -----------              ---------
                                      -------------                     ------
                            -------------------                              -
                     --------------------                                     
                     --------------                                           
                     ----                                     ---------       
                     ----                             --    ----------------  
                     ----                         -------------     ----------
                     ----                      ------------------------   ----
                     ----                    ---------- ----------------------
                     ----                 -------  --- ----  -----------------
                     ----                -------- --- ----  --- -------   ----
                     ----               ---- -------  ---- ----  --------     
                     ----              --------- --  ----  ---  ---- ------   
                     ----             ------------- ----  ----  ---    ------ 
                     ----            ------- ----------   ---  ----      -----
                     ----           ---- -------------------  ----         ---
                     ----           ------------   --------------            -
                     ----           -------------         ----------          
                     ----           ---------- --         -------------       
               ---   ----           -----------          ---   ----------     
             ------- ----            ------  ---         -  -------- ------   
            -------- ----             ----    ---         -----------   ----- 
           ---   --- ----             ----  -----        -----      -     ----
           ---   --- ----             ---- ------   --  ----                --
           ---   --- ----             ---- ------   ------------             -
           ---   --------             ---- ------    --------------           
     ----------   -------            ----- --------     ------------    ----- 
    -------------  ------           ------------------- ----        ----------
   ----      ----- ------           ---------------------        -------------
   ----------  ---- -----     ----------------     --------------------  -----
   ----------------  ----    ---------------      ---   -----------------  ---
   -----  ---------    ---   ----  -------------            ----    ----------
   ---          ---    ----  --------------------                   ----  ----
   -----------------   -----  -----------------                  ------  -----
    -----------------  -------  -------------------         --------- --------
    ---        --- --  -   -----     ------  ---------------------------------
    ---  ---------          -------    ---------------------------------------
    ------------   --        --------    -------------------------------------
     ----------------           ----------   ---------------------------------
       --------------              -------------------------------------------
            ------------               -----------  --------------------  ----
              ----------                    -------    ------------     ------
                ----------                 ---- ----                 ---------
                  -------------           ----   -----           --------  ---
                      --------         ------     ------   ------------    ---
                       ---------------------        ---------------        ---
                          -----------------            --------            ---
                                      -------                               --
                                        -------                             --
                                           -------                       -----
                                             ---------                --------
                                                ----------        ----------  
                                                   ----------------------     
                                                       --------------         
                                                           ------             

 Warden  v2.5.0  | freemcp.space-backend | 1 path | standard
────────────────────────────────────────────────────────────────────────

2026-05-01 22:50:16 [warning  ] llm_fallback_invalid           provider=claude_code warning='claude_code: Endpoint must use HTTP or HTTPS protocol'
2026-05-01 22:50:16 [warning  ] llm_fallback_invalid           provider=codex warning='codex: Endpoint must use HTTP or HTTPS protocol'
2026-05-01 22:50:16 [warning  ] llm_fallback_invalid           provider=qwen_cli warning='qwen_cli: Endpoint must use HTTP or HTTPS protocol'
2026-05-01 22:50:40 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=1200 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:40 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=1200 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:40 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=1200 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:40 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=1200 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:40 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=1200 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:40 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=1200 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:40 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=1200 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:40 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=1200 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:40 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=1200 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:40 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=1200 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:40 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=1200 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:40 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=1200 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:41 [error    ] triage_batch_failed            chunk_size=5 error='Smart tier failed: Qwen rate limited (429) — retry after 60s' scan_id=82c5777b
2026-05-01 22:50:41 [error    ] triage_batch_failed            chunk_size=5 error='Smart tier failed: Qwen rate limited (429) — retry after 60s' scan_id=82c5777b
2026-05-01 22:50:48 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:48 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:48 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:50:48 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:51:51 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:51:51 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:51:51 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:51:51 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:52:11 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
2026-05-01 22:52:11 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=82c5777b
```

SMOKE_DEEPSCAN_DONE exit=124
