"""Performance benchmark test configuration."""

from unittest.mock import patch

import pytest

pytestmark = pytest.mark.integration


@pytest.fixture(autouse=True)
def disable_lsp_auto_install():
    """Disable LSP auto-install during benchmarks — avoids ~10s pip subprocess overhead."""
    with patch("warden.lsp.manager.LSPManager._auto_install_lsp_servers"):
        yield


@pytest.fixture(autouse=True)
def disable_ast_process_isolation(monkeypatch):
    """Force ASTPreParser to run in-process — avoids ~8s ProcessPoolExecutor spawn overhead.

    Process isolation is a crash-safety feature, not scan logic.
    Benchmarks measure scan performance, not process startup time.
    """
    from warden.pipeline.application.orchestrator import ast_pre_parser as _mod

    original_init = _mod.ASTPreParser.__init__

    def patched_init(self, timeout=_mod._DEFAULT_TIMEOUT, *, use_process_isolation=True, max_workers=None):
        original_init(self, timeout, use_process_isolation=False, max_workers=max_workers)

    monkeypatch.setattr(_mod.ASTPreParser, "__init__", patched_init)
