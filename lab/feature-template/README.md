# Feature name

## Build

Describe the feature and how to start one instance. Keep its implementation in this folder.

## Topology

Document the client, load balancer, service instances, data store, cache, and queues actually used. Each service instance should set `X-Lab-Instance` to a stable, distinct value.

## Data

Document how to seed 100, 10,000, and 1,000,000 records locally once the data schema exists. Include cleanup and disk-use estimates. Keep generated data out of Git.

## Experiments

For each run, record code version, data size, instance count, load balancing policy, request rate, p95 latency, errors, bottleneck, and your next change.
