# open-service-quotes

**Developer preview · MIT**

## Purpose

Build versioned service quotes from line items.

## Run

Requires Python 3.12 or later. Run `python app.py` from a fresh working directory, enter one command per line, and type `quit` when finished.

The application saves state atomically in `open-service-quotes.json`. Use `show` to inspect it, `backup` to replace the previous snapshot, and `restore` to replace current state from that trusted local snapshot.

## Commands

`line QUOTE LABEL QTY PRICE`, `total QUOTE`, and `accept QUOTE`.

## Test

Run `python -m unittest -v`. The test completes a user journey, reopens saved state, damages a temporary state file, restores its backup, and verifies that a rejected command does not change recovered data.

## Limitations

Integer minor units in one currency. No contracts, tax, signatures, invoices, or customer data. This preview supports one local writer. State and backup files are plaintext. Keep personal data and credentials out of both files.

## Project documents

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [MIT License](LICENSE)

