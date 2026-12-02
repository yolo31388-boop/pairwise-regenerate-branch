import pytest
import ai.regenerate as mod

CASES = [
    ("rgn_replace_keep", (1,)),
    ("rgn_branch_append", (1,)),
    ("rgn_context_isolate", (1,)),
    ("rgn_stream_owner", (1,)),
    ("rgn_order_fixed", (1,)),
    ("rgn_fail_revert", (1,)),
    ("load_regenerate", (1,)),
    ("build_regenerate", (1,)),
    ("render_regenerate", (1,)),
    ("validate_regenerate", (1,)),
    ("metrics_regenerate", (1,)),
    ("audit_regenerate", (1,)),
    ("fallback_regenerate", (1,)),
    ("determinism_regenerate", (1,)),
    ("replay_regenerate", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
