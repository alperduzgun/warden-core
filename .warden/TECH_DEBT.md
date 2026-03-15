# Warden Technical Debt

Last updated: 2026-03-15 by warden scan

## God Classes (500+ lines)

| Class | File | Lines | Status |
|-------|------|-------|--------|
| anonymous | frame_runner.py | 1186 | Open |
| PreAnalysisPhase | pre_analysis_phase.py | 1070 | Open |
| FrameRunner | frame_runner.py | 1055 | Open |
| SecurityFrame | frame.py | 1021 | Open |
| anonymous | pipeline_phase_runner.py | 997 | Open |
| LLMOrphanFilter | llm_orphan_filter.py | 994 | Open |
| CustomRuleValidator | rule_validator.py | 971 | Open |
| PipelinePhaseRunner | pipeline_phase_runner.py | 922 | Open |
| ResilienceFrame | resilience_frame.py | 890 | Open |
| ReportGenerator | generator.py | 791 | Open |
| ProjectStructureAnalyzer | project_structure_analyzer.py | 777 | Open |
| anonymous | config.py | 731 | Open |
| OrphanFrame | orphan_frame.py | 716 | Open |
| anonymous | pipeline_context.py | 662 | Open |
| LlmContextAnalyzer | llm_context_analyzer.py | 640 | Open |
| LLMPhaseBase | llm_phase_base.py | 606 | Open |
| PropertyFrame | property_frame.py | 586 | Open |
| anonymous | llm_classification_phase.py | 580 | Open |
| PipelineContext | pipeline_context.py | 555 | Open |
| anonymous | models.py | 554 | Open |
| FortificationPhase | fortification_phase.py | 548 | Open |
| BaselineManager | baseline_manager.py | 546 | Open |
| LLMClassificationPhase | llm_classification_phase.py | 542 | Open |
| anonymous | orchestrator.py | 535 | Open |
| PythonTaintStrategy | taint_python.py | 529 | Open |
| LanguageServerClient | client.py | 528 | Open |
| LLMFortificationGenerator | llm_fortification_generator.py | 501 | Open |

## Large Files (1000+ lines)

| File | Lines | Notes |
|------|-------|-------|
| init_steps.py | 1399 |  |
| pre_analysis_phase.py | 1240 |  |
| frame_runner.py | 1186 |  |
| init_helpers.py | 1147 |  |
| scan.py | 1143 |  |
| resilience_frame.py | 1136 |  |
| frame.py | 1064 |  |
| llm_orphan_filter.py | 1051 |  |
| rule_validator.py | 1002 |  |

## Recently Resolved

| Item | Resolution | Date |
|------|------------|------|
| `AntiPatternFrame` (1142 lines) | Split into modular detectors | 2026-02-05 |
| `WardenService` (1386 lines) | No longer detected | 2026-02-27 |
| `FrameExecutor` (1044 lines) | No longer detected | 2026-02-27 |
| `PreAnalysisPhase` (961 lines) | No longer detected | 2026-02-27 |
| `PhaseOrchestrator` (700 lines) | No longer detected | 2026-02-27 |
| `ProjectStructureAnalyzer` (682 lines) | No longer detected | 2026-02-27 |
| `LlmContextAnalyzer` (629 lines) | No longer detected | 2026-02-27 |
| `BaselineManager` (560 lines) | No longer detected | 2026-02-27 |
| `FileContextAnalyzer` (561 lines) | No longer detected | 2026-02-27 |
| `LLMPhaseBase` (555 lines) | No longer detected | 2026-02-27 |
| `LanguageServerClient` (548 lines) | No longer detected | 2026-02-27 |
| `LLMAnalysisPhase` (543 lines) | No longer detected | 2026-02-27 |
| `LLMClassificationPhase` (540 lines) | No longer detected | 2026-02-27 |
| `ProjectDetector` (507 lines) | No longer detected | 2026-02-27 |
| `FortificationPhase` (506 lines) | No longer detected | 2026-02-27 |
| grpc/generated/warden_pb2_grpc.py (2529 lines) | No longer detected | 2026-02-27 |
| pipeline/application/orchestrator/frame_executor.py (1078 lines) | No longer detected | 2026-02-27 |
| services/ci_manager.py (1046 lines) | No longer detected | 2026-02-27 |
| analysis/application/pre_analysis_phase.py (1023 lines) | No longer detected | 2026-02-27 |
| validation/frames/orphan/llm_orphan_filter.py (1003 lines) | No longer detected | 2026-02-27 |
