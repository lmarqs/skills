# logsift

## History

logsift started in 2021 as an internal script at our company when we were migrating between logging vendors. Over time it grew and we decided to open source it. It is written in Rust and has been rewritten twice.

## Architecture

logsift uses a streaming parser with a plugin system. Each plugin implements the Filter trait.

## Installation

cargo install logsift

## About

logsift reads log files or stdin and removes lines that match rules you write, such as health checks and debug noise, before the logs are shipped to a paid logging vendor. Teams use it to cut their ingestion bill. It handles about 1.2 GB per minute on one core. Rules live in a YAML file. It does not ship logs itself; you pipe its output to your shipper.
