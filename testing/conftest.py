def pytest_addoption(parser):
    parser.addoption("--subject", action="store", default=None,
                     help="Subject slug (accepted for consistency; this test is platform-wide).")
    parser.addoption("--all", action="store_true", default=True,
                     help="Run platform-wide contract check (default).")
