# Releases

A release runs the pending migrations first, each file in one transaction. If a file fails, the release stops there.

When the migrations pass, the 12 application instances are replaced one at a time. That takes about 20 minutes, and
the old version keeps serving until its instance is replaced.
