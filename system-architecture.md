# System Architecture

The platform uses a modular cloud-native architecture with Monitoring, Automation, AI, and Visualization layers.

## Component Diagram (Textual)

```
                +-------------------------+
                |      EC2 Instances      |
                +-------------------------+
                          |
         +----------------+----------------+
         |                                 |
 +------------------+             +-------------------+
 | Metrics Exporter  |             | CloudWatch Agent  |
 +------------------+             +-------------------+
         |                                 |
         +----------------+----------------+
                          |
                   +--------------+
                   |  Prometheus  |
                   +--------------+
                          |
            +-------------+-------------+
            |                           |
+----------------------+      +----------------------+
| Anomaly Detection AI |      | Alerting & Automation|
+----------------------+      +----------------------+
            |                           |
            +-------------+-------------+
                          |
                  +---------------+
                  | Grafana Dash  |
                  +---------------+
```

## Notes
- Loose coupling for modularity
- Scalable for multiple instances
- Free-tier friendly
