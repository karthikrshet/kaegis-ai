# Changelog

## 2.0.0

A new program. Version 1 was a prototype whose results were sample data: the compliance scores, benchmarks, agents, search results and SAML login were not real. All of it is gone.

- A gateway in the chat completions format
- Personal data is hidden from the provider and put back into the answer
- Secrets stop a request
- Budgets per key that hold when many requests arrive at once
- The next provider is tried when one fails, and a failure is reported as one
- A log in which changes are noticed
