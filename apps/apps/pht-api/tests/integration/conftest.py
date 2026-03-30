from os import environ

environ["POSTGRES_DB"] = environ.get("POSTGRES_DB_FOR_INTEGRATION_TESTS", "pht__integration_tests")
