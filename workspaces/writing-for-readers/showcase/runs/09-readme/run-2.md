# logsift

A paid logging vendor bills for the logs it ingests, but many of those lines are health checks and debug noise. So logsift removes the lines that match your rules before the logs are shipped, and teams use it to cut their ingestion bill.

## Installation

```sh
cargo install logsift
```

## Filtering logs

Write your rules in a YAML file. logsift reads log files or stdin and handles about 1.2 GB per minute on one core. It does not ship logs itself; pipe its output to your shipper.

## Architecture

logsift is written in Rust, with a streaming parser and a plugin system. Each plugin implements the `Filter` trait.
