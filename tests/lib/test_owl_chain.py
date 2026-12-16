"""`lib/owl_chain.py`: whether an environment holds Owlery's Owl Chain (#1691).

Owlery's daemon sets `OWLERY_CHAIN` in a Claude Code pane that carries its
Owl Chain and in no other process. The module reads only the environment it
is handed, so the cases hand it one. The hook's own cases, which run the
command `hooks/hooks.json` registers with the variable set, stand in
`tests/hooks/test_core_start.py`.
"""

from conftest import census_case, load_lib_module

TARGET = "lib/owl_chain.py"


def owl_chain():
    return load_lib_module("owl_chain.py", "owl_chain_for_its_cases")


class Test_holds:
    def test_accepts_a_value_of_one_character_or_more_whatever_it_is(self):
        """A pane's value is a launcher's path, and a value of any other
        shape, a single character among them, is still a value."""
        chain = owl_chain()
        assert chain.VARIABLE == "OWLERY_CHAIN"
        for value in ("/run/owl/chain", "x", "0", " ", "false", "C:\\owl\\chain.cmd"):
            assert chain.holds({"OWLERY_CHAIN": value}), value

    def test_refuses_an_environment_with_no_value_for_the_variable(self):
        """An absent variable, an empty value and no environment at all hold
        no chain, so the hook prints as it does outside a pane."""
        chain = owl_chain()
        for environ in ({}, {"OWLERY_CHAIN": ""}, {"OWLERY_CHAIN": None}, None):
            assert not chain.holds(environ), environ

    def test_refuses_the_variables_of_a_pane_on_the_direct_route(self):
        """A pane of a work item on the direct route and a shell pane hold
        the pane variables and none of the chain's, so the plugin cannot tell
        them from a shell and still prints there. A name that only holds the
        variable's as a prefix or a suffix is no chain either."""
        chain = owl_chain()
        direct = {
            "OWLERY_PANE_ID": "7",
            "OWLERY_HOOK_SOCKET": "/run/owl/hook.sock",
            "OWLERY_RUN": "/run/owl/owl-run",
            "OWLERY_BASE": "main",
            "OWLERY_ROUTE": "direct",
            "OWLERY_CHAIN_X": "/run/owl/chain",
            "X_OWLERY_CHAIN": "/run/owl/chain",
        }
        assert not chain.holds(direct), direct

    def test_accepts_the_process_environment_as_a_mapping(self, monkeypatch):
        """`os.environ` is what the hook hands in, so its lookup is the one
        the module reads."""
        import os

        chain = owl_chain()
        monkeypatch.setenv("OWLERY_CHAIN", "/run/owl/chain")
        assert chain.holds(os.environ)
        monkeypatch.delenv("OWLERY_CHAIN")
        assert not chain.holds(os.environ)


test_census = census_case(TARGET)
