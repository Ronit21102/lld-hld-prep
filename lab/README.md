# System Design Lab

This is a reusable workspace for **building one feature at a time** and observing its behavior under load. No application feature is implemented here yet.

## Layout

```text
lab/
  feature-template/       Copy this when starting a feature
  features/               One folder per feature you build
  scripts/traffic.py      Controlled HTTP traffic generator
  scripts/dashboard.py    Local live metrics dashboard
  dashboard/index.html    Browser view of traffic and routing
  runs/                   Generated traces (ignored by Git)
```

A future feature folder contains its implementation, `lab.json`, data generation instructions, and experiments. For example, `features/profile/` would own the profile API and its scale experiments. Keep each feature independently runnable so the observations belong to the code you wrote.

Each feature template has separate places for application code, local infrastructure, data generation, observability, and experiment results. These parts can be connected gradually as you learn them. The shared lab provides traffic generation and visualization; the feature folder supplies the actual implementation and topology.

## First experiment workflow

1. Copy `feature-template` to `features/<feature-name>` and implement the feature there.
2. Run **two or more instances** locally behind a load balancer. Have each instance return its own ID in `X-Lab-Instance`. The load balancer should pass that header through. Document the topology in the feature's README.
3. Set the local load balancer URL and request paths in `lab.json`.
4. In separate terminals, run:

   ```sh
   python3 lab/scripts/dashboard.py --results lab/runs/first-run.jsonl
   python3 lab/scripts/traffic.py --config lab/features/<feature-name>/lab.json --rps 10 --duration 30 --output lab/runs/first-run.jsonl
   ```

5. Open [http://127.0.0.1:8765](http://127.0.0.1:8765). Change the instance count, load balancing policy, cache, or data volume; run again with a new trace file and compare the results.

The traffic script records each request's elapsed time, status, and `X-Lab-Instance`. The dashboard shows throughput, latency, error rate, and distribution across instances. A missing instance header is shown as `unknown`; the dashboard cannot infer an internal routing decision from the outside.
The dashboard keeps the latest 120 seconds of chart data and calculates its headline p95 from the most recent 10,000 requests. The full request history stays in the JSONL trace.

## What each experiment can reveal

| Aspect | Change in the feature folder | Observe |
| --- | --- | --- |
| Load balancing | Add/remove instances or change routing policy | Request distribution and uneven latency |
| Traffic growth | Raise request rate and concurrency | Throughput, p95 latency, errors |
| Data growth | Seed larger local datasets | Query time and storage bottlenecks |
| Caching | Enable/disable a cache | Hit rate, database load, latency |
| Queues | Move slow work into a queue | Queue depth and response time |
| Failure handling | Stop one instance or data dependency | Error rate and recovery |
| Scaling | Change replica count or add autoscaling | Capacity before and after the change |

The current dashboard measures HTTP outcomes and instance distribution. CPU, memory, cache hit rate, queue depth, and autoscaling decisions require instrumentation from the feature's components; the `observability/` folder is reserved for those adapters.

## Scale ladder

Use the same feature with progressively larger workloads. Record the code version, instance count, data size, request rate, and observed p95 latency for each run in that feature's `experiments/` folder.

| Stage | Data | Traffic | Question |
| --- | ---: | ---: | --- |
| Baseline | 100 records | 1 request/s | Is the feature correct? |
| Growth | 10,000 records | 10 requests/s | Does indexing or caching matter? |
| Large local dataset | 1,000,000 records | 50 requests/s | Which resource saturates first? |
| Burst | Same dataset | Short, higher rate | What queues, times out, or fails? |

The million-record stage means **locally generated data in a real store**, not a million requests to a free hosted service. The feature's data generator will be added when its schema exists. Synthetic traffic demonstrates a local system's behavior; it does not prove the system supports one million production users.

## Free-tier strategy

Run the load generator, large datasets, and multi-instance experiments on your computer. This avoids provider quotas and makes the results repeatable. A static dashboard can be hosted for sharing traces later; a deployed Java service can be added when a feature is ready. Render currently offers free web services, but they spin down after 15 minutes of inactivity, so cold-start results must be kept separate from steady-state results: [Render free plan](https://render.com/docs/free). GitHub Pages can host a static dashboard, subject to its [usage limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits).

The lab deliberately does not select a database, cache, message queue, or cloud provider for every feature. Add each component when the feature gives us a measurable reason to test it.
