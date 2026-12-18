from enum import StrEnum


class Scope(StrEnum):
    Inject = "rid.inject_test_data"
    Observe = "dss.read.identification_service_areas"
