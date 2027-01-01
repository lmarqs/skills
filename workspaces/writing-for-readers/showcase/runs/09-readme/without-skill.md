# logsift

logsift removes log lines you don't want to pay for, such as health checks and debug noise, before your logs reach a paid logging vendor. Teams use it to cut their ingestion bill.

It reads log files or stdin and drops every line that matches rules you write in a YAML file. It does not ship logs itself; you pipe its output to your shipper. It handles about 1.2 GB per minute on one core.

## Installation

```
cargo install logsift
```

## Architecture

logsift is written in Rust. It uses a streaming parser with a plugin system; each plugin implements the `Filter` trait.

## History

logsift started in 2021 as an internal script at our company, when we were migrating between logging vendors. It grew over time, has been rewritten twice, and is now open source.
