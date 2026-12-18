from enum import StrEnum


class Scope(StrEnum):
    PoolStatusRead = "interuss.pool_status.read"
    PoolStatusHeartbeatWrite = "interuss.pool_status.heartbeat.write"
