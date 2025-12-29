import pytest

# --- BOOTSTRAP (#1 - #4) ---
def pytest_addoption(parser):
    print("\n[#1] [HOOK] pytest_addoption: Registering flags")
    parser.addoption("--val1", action="store", default="Alpha")
    parser.addoption("--val2", action="store", default="Beta")

def pytest_configure(config):
    config.addinifile_line("markers", "integration: custom marker")
    print(f"[#2] [HOOK] pytest_configure: Configured")

# --- XDIST / DISTRIBUTED HOOKS (#4a - #4c) ---
# These trigger when you run with -n <num>
def pytest_xdist_setupnodes(config, nodes):
    print("[#4a] [XDIST] pytest_xdist_setupnodes: Workers being created")

def pytest_xdist_node_collection_finished(node, ids):
    print(f"[#4b] [XDIST] pytest_xdist_node_collection_finished: Node {node.gateway.id} found {len(ids)} tests")

def pytest_sessionstart(session):
    print("[#3] [HOOK] pytest_sessionstart: Session begins")

def pytest_report_header(config):
    return f"CLI Values: val1={config.getoption('--val1')}"

# --- FIXTURE ---
@pytest.fixture
def cli_values(pytestconfig):
    v1 = pytestconfig.getoption("--val1")
    v2 = pytestconfig.getoption("--val2")
    print(f"\n    [#14a] [FIXTURE] Setup: Extracting CLI values...")
    yield v1, v2
    print(f"    [#14c] [FIXTURE] Teardown: Done")

# --- COLLECTION (#5 - #9) ---
def pytest_collection(session):
    print("[#5] [HOOK] pytest_collection: Collection begins")

def pytest_collectstart(collector):
    print(f"[#6] [HOOK] pytest_collectstart: Collecting {collector}")

def pytest_collection_modifyitems(session, config, items):
    print(f"[#8] [HOOK] pytest_collection_modifyitems: Collected {len(items)} items")

def pytest_collection_finish(session):
    print("[#9] [HOOK] pytest_collection_finish: Collection complete")

# --- RUNTEST PROTOCOL (#10 - #18) ---
def pytest_runtest_protocol(item, nextitem):
    print(f"\n[#10] [HOOK] pytest_runtest_protocol: START {item.name}")

def pytest_runtest_setup(item):
    print(f"[#12] [HOOK] pytest_runtest_setup: Setup phase")

def pytest_runtest_call(item):
    print(f"[#13] [HOOK] pytest_runtest_call: > Calling test function...")

def pytest_runtest_teardown(item):
    print(f"[#16] [HOOK] pytest_runtest_teardown: Teardown phase")

def pytest_runtest_makereport(item, call):
    if call.when == "call":
        print(f"[#15] [HOOK] makereport(call): Test finished")

# --- XDIST TEARDOWN (#18a) ---
def pytest_xdist_node_runtest_batch(node, reports):
    print(f"[#18a] [XDIST] pytest_xdist_node_runtest_batch: Node {node.gateway.id} finished a batch")

# --- SESSION TEARDOWN (#19 - #21) ---
def pytest_terminal_summary(terminalreporter, exitstatus, config):
    print("\n[#19] [HOOK] pytest_terminal_summary: Final Summary")

def pytest_sessionfinish(session, exitstatus):
    print("[#20] [HOOK] pytest_sessionfinish: Session ending")

def pytest_unconfigure(config):
    print("[#21] [HOOK] pytest_unconfigure: Cleanup & Exit")


