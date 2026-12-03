import pytest
import desktop.spellcheck as mod

CASES = [
    ("spc_offset_remap", (1,)),
    ("spc_dict_recheck", (1,)),
    ("spc_result_generation", (1,)),
    ("spc_doc_cancel", (1,)),
    ("spc_dict_recover", (1,)),
    ("spc_status_hint", (1,)),
    ("load_spellcheck", (1,)),
    ("build_spellcheck", (1,)),
    ("render_spellcheck", (1,)),
    ("validate_spellcheck", (1,)),
    ("metrics_spellcheck", (1,)),
    ("audit_spellcheck", (1,)),
    ("fallback_spellcheck", (1,)),
    ("determinism_spellcheck", (1,)),
    ("replay_spellcheck", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
