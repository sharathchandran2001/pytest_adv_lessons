import pytest

@pytest.mark.integration
def test_command_line_input(cli_values):
    val1, val2 = cli_values
    print(f"      [#14b] [TEST] Received Val1: {val1}")
    print(f"      [#14b] [TEST] Received Val2: {val2}")
    assert val1 is not None
    assert val2 is not None



import pytest

# --- BOOTSTRAP (#1 - #4) ---
def pytest_addoption(parser):
    print("\n[#1] [HOOK] pytest_addoption: Registering flags")
    parser.addoption("--val1", action="store", default="Alpha")
    parser.addoption("--val2", action="store", default="Beta")

def pytest_configure(config):
    # Register the marker to avoid warnings
    config.addinifile_line("markers", "integration: custom marker for integration tests")
    v1 = config.getoption("--val1")
    v2 = config.getoption("--val2")
    print(f"[#2] [HOOK] pytest_configure: Configured with {v1}, {v2}")

def pytest_sessionstart(session):
    print("[#3] [HOOK] pytest_sessionstart: Session begins")

def pytest_report_header(config):
    return f"CLI Values: val1={config.getoption('--val1')}, val2={config.getoption('--val2')}"

# --- FIXTURE (Now in conftest) ---
@pytest.fixture
def cli_values(pytestconfig):
    v1 = pytestconfig.getoption("--val1")
    v2 = pytestconfig.getoption("--val2")
    print(f"\n    [#14a] [FIXTURE] Setup: Extracting CLI values...")
    yield v1, v2
    print(f"    [#14c] [FIXTURE] Teardown: Done with CLI values")

# --- COLLECTION (#5 - #9) ---
def pytest_collection(session):
    print("[#5] [HOOK] pytest_collection: Collection begins")

def pytest_collectstart(collector):
    print(f"[#6] [HOOK] pytest_collectstart: Collecting {collector}")

def pytest_make_collect_report(collector):
    print(f"[#7] [HOOK] pytest_make_collect_report: Finished collecting {collector}")

def pytest_collection_modifyitems(session, config, items):
    print(f"[#8] [HOOK] pytest_collection_modifyitems: Collected {len(items)} items")

def pytest_collection_finish(session):
    print("[#9] [HOOK] pytest_collection_finish: Collection complete")

# --- RUNTEST PROTOCOL (#10 - #18) ---
def pytest_runtest_protocol(item, nextitem):
    print(f"\n[#10] [HOOK] pytest_runtest_protocol: START {item.name}")

def pytest_runtest_logstart(nodeid, location):
    print(f"[#11] [HOOK] pytest_runtest_logstart: Start logging")

def pytest_runtest_setup(item):
    print(f"[#12] [HOOK] pytest_runtest_setup: Setup phase")

def pytest_runtest_call(item):
    print(f"[#13] [HOOK] pytest_runtest_call: > Calling test function...")

def pytest_runtest_teardown(item):
    print(f"[#16] [HOOK] pytest_runtest_teardown: Teardown phase")

def pytest_runtest_makereport(item, call):
    if call.when == "setup":
        print(f"[#12b] [HOOK] makereport(setup): Setup finished")
    elif call.when == "call":
        print(f"[#15] [HOOK] makereport(call): Test function finished")
    elif call.when == "teardown":
        print(f"[#17] [HOOK] makereport(teardown): Teardown finished")

def pytest_runtest_logfinish(nodeid, location):
    print(f"[#18] [HOOK] pytest_runtest_logfinish: End logging")

# --- SESSION TEARDOWN (#19 - #21) ---
def pytest_terminal_summary(terminalreporter, exitstatus, config):
    print("\n[#19] [HOOK] pytest_terminal_summary: Final Summary")

def pytest_sessionfinish(session, exitstatus):
    print("[#20] [HOOK] pytest_sessionfinish: Session ending")

def pytest_unconfigure(config):
    print("[#21] [HOOK] pytest_unconfigure: Cleanup & Exit")
