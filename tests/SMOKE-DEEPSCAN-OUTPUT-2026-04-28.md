# Warden Smoke Deepscan Output

| Field | Value |
|-------|-------|
| Date | 2026-04-28 23:01:37 |
| Target | `/Users/alperduzgun/Development/Personal/freemcp.space-backend` |
| Warden version | v2.5.0 |
| Branch | feat/resilience-autoimprove-657 |
| HEAD | d268c6c |
| Frames | `security,resilience,antipattern,architecture,orphan` |
| Level | deep |
| Duration | 301s |
| Exit code | 124 (TIMEOUT) |

## Cache Cleanup

  - cache: not present (skip)
  - baseline: not present (skip)
  - intelligence: not present (skip)


## Finding Counts (grep-based from deep scan output)

> **Note:** Deep scan was TIMEOUT (301s, Qwen 401 errors). Grep on ANSI/Rich output = 0.
> Authoritative counts from supplementary `--quick-start` scan (static-only, 8s):

| Severity | Count (quick-start) | Source |
|----------|--------------------|----|
| HIGH | 147 | resilience static checks (error-handling + timeout) |
| MEDIUM | 0 | — |
| LOW | 0 | — |
| **TOTAL** | **147** | baseline debt items confirmed |

Files with findings (sample): `services/admin_service.py` (16), `adapters/postgres/server_repo.py` (4+), `...127 more`

## Raw Scan Output

```
2026-04-28 23:01:47 [debug    ] auto_generated_secret_key      key_length=43 message='SECRET_KEY was empty. Auto-generated a random key for development. Set SECRET_KEY in .env for production use.'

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

 Warden  v2.5.0  | freemcp.space-backend | 1 path | deep
────────────────────────────────────────────────────────────────────────

2026-04-28 23:01:52 [warning  ] llm_fallback_invalid           provider=claude_code warning='claude_code: Endpoint must use HTTP or HTTPS protocol'
2026-04-28 23:01:52 [warning  ] llm_fallback_invalid           provider=codex warning='codex: Endpoint must use HTTP or HTTPS protocol'
2026-04-28 23:01:52 [warning  ] llm_fallback_invalid           provider=qwen_cli warning='qwen_cli: Endpoint must use HTTP or HTTPS protocol'
2026-04-28 23:01:54 [error    ] bypass_rule_synthesis_failed   error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"66139870-7ec5-9107-9cd2-b2562e656877"}' scan_id=b25a45a2
2026-04-28 23:02:06 [error    ] batch_llm_analysis_failed      error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"cb1cd24d-77d4-9c0e-ab3e-9be3d1ca4270"}' scan_id=b25a45a2
2026-04-28 23:02:08 [warning  ] triage_llm_unavailable_fallback action='routing all files to MIDDLE lane' reason='LLM did not respond within availability probe window' scan_id=b25a45a2
2026-04-28 23:02:08 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:02:08 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:02:08 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:02:08 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:02:19 [warning  ] provider_circuit_opened        failure_count=3 message='Provider circuit opened after 3 consecutive failures. Will skip for 300.0s.' open_duration_seconds=300.0 provider=qwen_cloud scan_id=b25a45a2
2026-04-28 23:02:19 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"1c5946b2-848b-912c-9d77-9498eb615348"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:02:19 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:02:19 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:02:19 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:02:19 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:02:19 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:02:29 [warning  ] smart_tier_circuit_open_but_attempting message='Smart tier circuit is open but attempting as last resort' provider=qwen_cloud scan_id=b25a45a2
2026-04-28 23:02:30 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"38888d82-9c24-924c-9760-47ac587dd10e"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:02:30 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:02:30 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:02:30 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:02:41 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"9e4b50b5-eb15-9261-b5cc-d7253a304cba"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:02:41 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:02:41 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:02:52 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"93787b77-b80b-9f72-a556-6585ca5c46ef"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:02:52 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:03:03 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"2264d40a-798a-9b0c-a54e-94664d6175de"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:03:03 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:03:14 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"37ebeaa5-875f-900a-b768-1a7d5625e98a"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:03:14 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:03:14 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:03:14 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:03:25 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"bc621afd-b462-9f36-b3ef-e35c7f02b134"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:03:25 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:03:25 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:03:25 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:03:36 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"3aefc482-2005-9cbd-964a-ecebd9db2929"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:03:36 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:03:36 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:03:36 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:03:36 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:03:47 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"f2c2ea30-6799-9dd8-8ecc-02881d6946f0"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:03:47 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:03:47 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:03:47 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:03:47 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:03:58 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"1cd9468b-52a9-9f8d-b69b-58d17277955c"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:03:58 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:04:09 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"b282e5aa-3cb0-9d58-914b-201ac9551975"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:04:09 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:04:09 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:04:09 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:04:20 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"441f8a50-1785-94c1-9e52-c194b400b9fa"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:04:20 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:04:20 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:04:20 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:04:31 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"430b2d60-4ff6-99ff-aeea-bcb29fd28845"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:04:31 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:04:31 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:04:42 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"c23c7d24-48cd-9438-8592-e2e88a0fcd73"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:04:42 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:04:42 [warning  ] llm_context_truncation_bias_risk file_path= max_tokens=800 message='File exceeded token budget and was truncated. Some logic may have been omitted from analysis.' scan_id=b25a45a2
2026-04-28 23:04:54 [warning  ] llm_call_failed                attempt=1 error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"77c5e036-23a3-97b0-8ab5-421a66f19859"}' phase=ANALYSIS scan_id=b25a45a2
2026-04-28 23:04:54 [error    ] batch_quality_analysis_failed  error='LLM returned no content after retries' scan_id=b25a45a2
2026-04-28 23:04:54 [debug    ] auto_generated_secret_key      key_length=43 message='SECRET_KEY was empty. Auto-generated a random key for development. Set SECRET_KEY in .env for production use.'
2026-04-28 23:04:59 [info     ] ast_provider_discovery_started
2026-04-28 23:04:59 [debug    ] loading_builtin_providers
2026-04-28 23:04:59 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:04:59 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:04:59 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:04:59 [debug    ] loading_entry_point_providers
2026-04-28 23:04:59 [debug    ] loading_local_plugins
2026-04-28 23:04:59 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:04:59 [debug    ] loading_env_providers
2026-04-28 23:04:59 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:04:59 [info     ] ast_provider_discovery_started
2026-04-28 23:04:59 [debug    ] loading_builtin_providers
2026-04-28 23:04:59 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:04:59 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:04:59 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:04:59 [debug    ] loading_entry_point_providers
2026-04-28 23:04:59 [debug    ] loading_local_plugins
2026-04-28 23:04:59 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:04:59 [debug    ] loading_env_providers
2026-04-28 23:04:59 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:04:59 [info     ] ast_provider_discovery_started
2026-04-28 23:04:59 [debug    ] loading_builtin_providers
2026-04-28 23:04:59 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:04:59 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:04:59 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:04:59 [debug    ] loading_entry_point_providers
2026-04-28 23:04:59 [debug    ] loading_local_plugins
2026-04-28 23:04:59 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:04:59 [debug    ] loading_env_providers
2026-04-28 23:04:59 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:04:59 [info     ] ast_provider_discovery_started
2026-04-28 23:04:59 [debug    ] loading_builtin_providers
2026-04-28 23:04:59 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:04:59 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:04:59 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:04:59 [debug    ] loading_entry_point_providers
2026-04-28 23:04:59 [debug    ] loading_local_plugins
2026-04-28 23:04:59 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:04:59 [debug    ] loading_env_providers
2026-04-28 23:04:59 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:04:59 [info     ] ast_provider_discovery_started
2026-04-28 23:04:59 [debug    ] loading_builtin_providers
2026-04-28 23:04:59 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:04:59 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:04:59 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:04:59 [debug    ] loading_entry_point_providers
2026-04-28 23:04:59 [debug    ] loading_local_plugins
2026-04-28 23:04:59 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:04:59 [debug    ] loading_env_providers
2026-04-28 23:04:59 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:04:59 [info     ] ast_provider_discovery_started
2026-04-28 23:04:59 [debug    ] loading_builtin_providers
2026-04-28 23:04:59 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:04:59 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:04:59 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:04:59 [debug    ] loading_entry_point_providers
2026-04-28 23:04:59 [debug    ] loading_local_plugins
2026-04-28 23:04:59 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:04:59 [debug    ] loading_env_providers
2026-04-28 23:04:59 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:04:59 [info     ] ast_provider_discovery_started
2026-04-28 23:04:59 [debug    ] loading_builtin_providers
2026-04-28 23:04:59 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:04:59 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:04:59 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:04:59 [debug    ] loading_entry_point_providers
2026-04-28 23:04:59 [debug    ] loading_local_plugins
2026-04-28 23:04:59 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:04:59 [debug    ] loading_env_providers
2026-04-28 23:04:59 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:04:59 [info     ] ast_provider_discovery_started
2026-04-28 23:04:59 [debug    ] loading_builtin_providers
2026-04-28 23:04:59 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:04:59 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:04:59 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:04:59 [debug    ] loading_entry_point_providers
2026-04-28 23:04:59 [debug    ] loading_local_plugins
2026-04-28 23:04:59 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:04:59 [debug    ] loading_env_providers
2026-04-28 23:04:59 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:04:59 [info     ] ast_provider_discovery_started
2026-04-28 23:04:59 [debug    ] loading_builtin_providers
2026-04-28 23:04:59 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:04:59 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:04:59 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:04:59 [debug    ] loading_entry_point_providers
2026-04-28 23:04:59 [debug    ] loading_local_plugins
2026-04-28 23:04:59 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:04:59 [debug    ] loading_env_providers
2026-04-28 23:04:59 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:04:59 [info     ] ast_provider_discovery_started
2026-04-28 23:04:59 [debug    ] loading_builtin_providers
2026-04-28 23:04:59 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:04:59 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:04:59 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:04:59 [debug    ] loading_entry_point_providers
2026-04-28 23:04:59 [debug    ] loading_local_plugins
2026-04-28 23:04:59 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:04:59 [debug    ] loading_env_providers
2026-04-28 23:04:59 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:04:59 [info     ] ast_provider_discovery_started
2026-04-28 23:04:59 [debug    ] loading_builtin_providers
2026-04-28 23:04:59 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:04:59 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:04:59 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:04:59 [debug    ] loading_entry_point_providers
2026-04-28 23:04:59 [debug    ] loading_local_plugins
2026-04-28 23:04:59 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:04:59 [debug    ] loading_env_providers
2026-04-28 23:04:59 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:04:59 [info     ] ast_provider_discovery_started
2026-04-28 23:04:59 [debug    ] loading_builtin_providers
2026-04-28 23:04:59 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:04:59 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:04:59 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:04:59 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:04:59 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:04:59 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:04:59 [debug    ] loading_entry_point_providers
2026-04-28 23:04:59 [debug    ] loading_local_plugins
2026-04-28 23:04:59 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:04:59 [debug    ] loading_env_providers
2026-04-28 23:04:59 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [debug    ] auto_generated_secret_key      key_length=43 message='SECRET_KEY was empty. Auto-generated a random key for development. Set SECRET_KEY in .env for production use.'
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:00 [info     ] ast_provider_discovery_started
2026-04-28 23:05:00 [debug    ] loading_builtin_providers
2026-04-28 23:05:00 [debug    ] initializing_tree_sitter_languages_from_registry
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_tsx'" language=TSX module=tree_sitter_tsx
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c'" language=C module=tree_sitter_c
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_cpp'" language=CPP module=tree_sitter_cpp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_c_sharp'" language=CSHARP module=tree_sitter_c_sharp
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_ruby'" language=RUBY module=tree_sitter_ruby
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_php'" language=PHP module=tree_sitter_php
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_scala'" language=SCALA module=tree_sitter_scala
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_html'" language=HTML module=tree_sitter_html
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_css'" language=CSS module=tree_sitter_css
2026-04-28 23:05:00 [debug    ] grammar_module_not_found       error="No module named 'tree_sitter_sql'" language=SQL module=tree_sitter_sql
2026-04-28 23:05:00 [info     ] tree_sitter_languages_loaded   languages=['PYTHON', 'JAVASCRIPT', 'TYPESCRIPT', 'GO', 'RUST', 'JAVA', 'DART', 'SWIFT', 'KOTLIN', 'MARKDOWN', 'YAML', 'JSON', 'SHELL'] missing=10
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python', 'javascript', 'typescript', 'tsx', 'go', 'rust', 'java', 'dart', 'swift', 'kotlin', 'c', 'cpp', 'csharp', 'ruby', 'php', 'scala', 'markdown', 'yaml', 'json', 'html', 'css', 'shell', 'sql'] priority=3 provider_name=tree-sitter
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=tree-sitter
2026-04-28 23:05:00 [info     ] provider_registered            languages=['python'] priority=1 provider_name=python-native
2026-04-28 23:05:00 [debug    ] builtin_provider_loaded        provider_name=python-native
2026-04-28 23:05:00 [debug    ] provider_validation_skipped    provider_name=RustASTProvider
2026-04-28 23:05:00 [debug    ] loading_entry_point_providers
2026-04-28 23:05:00 [debug    ] loading_local_plugins
2026-04-28 23:05:00 [debug    ] local_plugin_dir_not_found     path=/Users/alperduzgun/.warden/ast-providers
2026-04-28 23:05:00 [debug    ] loading_env_providers
2026-04-28 23:05:00 [info     ] ast_provider_discovery_completed loaded_providers=['warden.ast.providers.tree_sitter_provider.TreeSitterProvider', 'warden.ast.providers.python_ast_provider.PythonASTProvider'] total_providers=2
2026-04-28 23:05:01 [warning  ] no_provider_for_language       language=python scan_id=b25a45a2
2026-04-28 23:05:01 [warning  ] no_provider_for_language       language=python scan_id=b25a45a2
2026-04-28 23:05:01 [warning  ] no_provider_for_language       language=python scan_id=b25a45a2
2026-04-28 23:05:01 [warning  ] no_provider_for_language       language=python scan_id=b25a45a2
WARNING:warden.shared.utils.retry_utils:Retry attempt 1/2 for _verify_batch_with_llm_async failed with ExternalServiceError: Smart tier failed: Client error '401 Unauthorized' for url 'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"18f8be10-d625-927a-84e2-81229ecbf5b8"}. Retrying in 1.08s...
WARNING:warden.shared.utils.retry_utils:Retry attempt 2/2 for _verify_batch_with_llm_async failed with ExternalServiceError: Smart tier failed: Client error '401 Unauthorized' for url 'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"ea7d0cdb-7fa3-91c4-9794-85e5273eca47"}. Retrying in 2.09s...
ERROR:warden.shared.utils.retry_utils:Function _verify_batch_with_llm_async failed after 2 retries. Error: Smart tier failed: Client error '401 Unauthorized' for url 'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions'
For more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"568f7a10-af8a-92fa-99ed-d11c6dc29a4f"}
2026-04-28 23:05:08 [error    ] batch_verification_failed      category=other error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"568f7a10-af8a-92fa-99ed-d11c6dc29a4f"}' scan_id=b25a45a2
2026-04-28 23:05:19 [error    ] llm_fix_generation_failed      error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"9fbd2362-598b-9eee-ad86-93881707865d"}' issue_type=all_types scan_id=b25a45a2
2026-04-28 23:05:56 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"269775cd-160b-9c17-9301-3f1b6558c8db"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/workers/health_worker.py scan_id=b25a45a2
2026-04-28 23:06:01 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"198c8a3f-2273-9111-b5d7-d187bac640b2"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/wiring.py scan_id=b25a45a2
2026-04-28 23:06:01 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"2ddf5aaa-6b92-9f0b-8950-9dfba4364fab"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/services/quota_service.py scan_id=b25a45a2
2026-04-28 23:06:01 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"69e6df80-7dd1-9c13-a5bf-8c1ca1a7f108"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/services/proxy_service.py scan_id=b25a45a2
2026-04-28 23:06:01 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"883e267c-56c7-94c3-87af-0e335a1e2a97"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/services/sleep_service.py scan_id=b25a45a2
2026-04-28 23:06:12 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"febf65cc-7512-94c3-8c77-f1d479049f50"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/services/explore_service.py scan_id=b25a45a2
2026-04-28 23:06:18 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"bd31160a-e933-90a9-b7cd-4905c3788510"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/services/container_lifecycle_service.py scan_id=b25a45a2
2026-04-28 23:06:18 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"fdce884a-ca67-993c-8b65-31edaf309e39"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/services/deploy_service.py scan_id=b25a45a2
2026-04-28 23:06:18 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"e46ee8cf-467b-91ef-a6ee-b1006fb947f2"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/services/build_service.py scan_id=b25a45a2
2026-04-28 23:06:18 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"94e87db6-dd4f-9137-a59b-4da21388fc99"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/services/dockerfile_detector.py scan_id=b25a45a2
2026-04-28 23:06:30 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"5118b9d3-b279-9a94-9038-4b1b4b94c867"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/services/auth_service.py scan_id=b25a45a2
2026-04-28 23:06:35 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"9e69aa4f-ee8d-9fe4-9a32-df7433b1bde4"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/ports/user_repo.py scan_id=b25a45a2
2026-04-28 23:06:35 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"4060ded2-b2bd-9936-bc90-9a239be14a77"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/ports/tools_repo.py scan_id=b25a45a2
2026-04-28 23:06:35 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"2f2c17c9-ae76-96cf-a49b-1d79f5c30365"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/services/admin_service.py scan_id=b25a45a2
2026-04-28 23:06:36 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"21bc4b61-889f-96ee-9d4c-1a425bdc2563"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/ports/token_verifier.py scan_id=b25a45a2
2026-04-28 23:06:47 [error    ] llm_suggestion_generation_failed error='Smart tier failed: Client error \'401 Unauthorized\' for url \'https://dashscope.aliyuncs.com/compatible-mode/v1/chat/completions\'\nFor more information check: https://developer.mozilla.org/en-US/docs/Web/HTTP/Status/401 | body={"error":{"message":"Incorrect API key provided. For details, see: https://help.aliyun.com/zh/model-studio/error-code#apikey-error","type":"invalid_request_error","param":null,"code":"invalid_api_key"},"request_id":"52b394b0-4144-9540-b56a-9a60d5244e60"}' file=/Users/alperduzgun/Development/Personal/freemcp.space-backend/ports/server_repo.py scan_id=b25a45a2
```

SMOKE_DEEPSCAN_DONE exit=124
