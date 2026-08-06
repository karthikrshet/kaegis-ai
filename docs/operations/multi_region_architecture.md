# Aegis AI Platform - Multi-Region Architecture & Geo Routing

```mermaid
graph TD
    User[Global Enterprise Users] --> Route53[AWS Route 53 / Azure Traffic Manager Latency Routing]
    
    Route53 --> US[US Region Primary Cluster - East US]
    Route53 --> EU[EU Region Secondary Cluster - Frankfurt]
    Route53 --> IN[India Region Failover Cluster - Mumbai]

    subgraph Cross-Region Data Layer
        US --> DB_Master[(PostgreSQL Primary Master)]
        DB_Master -. Async Replication .-> DB_EU[(PostgreSQL EU Read Replica)]
        DB_Master -. Async Replication .-> DB_IN[(PostgreSQL India Read Replica)]
    end
```

## Geo Routing & Failover Protocol
1. **Health Probes**: Latency routing checks `/healthz` endpoints every 10 seconds.
2. **Auto Failover**: If primary region experiences 3 consecutive health check failures, traffic automatically redirects to nearest healthy region.
3. **Database Read Replicas**: Read queries for RAG vector search, prompts, and agent definitions served locally from nearest regional read replica.
