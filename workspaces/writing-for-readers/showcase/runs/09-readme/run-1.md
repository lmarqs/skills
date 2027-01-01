# logsift

A paid logging vendor bills for every line it ingests. But many of those lines are health checks and debug noise. So logsift removes the lines that match the user's rules before the logs are shipped, and teams use it to cut their ingestion bill.

logsift does not ship logs itself: it reads log files or stdin, and you pipe its output to your shipper.

## Installation

```sh
cargo install logsift
```

## Rules and throughput

Rules live in a YAML file. logsift parses its input as a stream and handles about 1.2 GB per minute on one core.

## Plugins

logsift is written in Rust and has a plugin system. Each plugin implements the `Filter` trait.
