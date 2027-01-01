# Price import

A shop changes many prices at once by sending a spreadsheet with the columns `sku` and `price`. Prices change only when
every row is right. If any row is wrong, nothing changes and the page lists the
[row errors](../decisions/0007-import-errors.md#row-errors-promise).

An import can be tried again after a [system error](../decisions/0007-import-errors.md#system-errors-promise) when the
error says so.
