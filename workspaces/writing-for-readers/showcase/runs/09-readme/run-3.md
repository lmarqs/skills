# logsift

Health checks and debug noise add to your bill when you ship logs to a paid logging vendor. So logsift removes them before they are shipped: it reads log files or stdin and drops every line that matches the user's rules, which live in a YAML file.

logsift does not ship logs itself; you pipe its output to your shipper. It handles about 1.2 GB per minute on one core.

## Installation

```sh
cargo install logsift
```

## Architecture

logsift is written in Rust and built on a streaming parser with a plugin system. Each plugin implements the `Filter` trait.
