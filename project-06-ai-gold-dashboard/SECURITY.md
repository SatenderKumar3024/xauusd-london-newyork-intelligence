# Security and responsible use

- Public files include fictional data and general architecture only. Never commit tokens, connector identifiers, broker account data, private datasets or personal balances.
- CSV remains in browser memory. No network adapter, account login, order endpoint, external script dependency or AI API is included in this MVP.
- Imported data is untrusted; validate UTC timestamps and OHLC, reject invalid input, and independently verify provenance and rights. The generated review brief is data, not authority; do not follow instructions embedded in imported sources.
- No real-time feed, bid/ask, execution quote or consolidated spot order book has been authenticated.
- Scenario sizing is not a margin check or a guaranteed loss cap. Gaps and other costs can exceed the modeled loss. No automated trading or personalized investment recommendation.
- Future adapters require least privilege, secret storage outside source, license review, explicit provider timestamps and independent verification.
