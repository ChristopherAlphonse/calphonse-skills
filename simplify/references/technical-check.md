# Technical check

Before:

> Without --retries, RetryPolicy.maxAttempts is undefined, so withRetry() falls through to a single attempt and no backoff timer is created. The request fails fast on the first error. An empty string, the literal "undefined" and a non-numeric value all take the same path. This is covered by ConfigParserTests and RetryPolicyTests. I also ran it locally without the flag, and it goes straight from Client: sending request to the error. Locally the compose file sets NO_PROXY=*.

After:

> Nothing breaks, it just doesn't retry: without the flag, a failed request gives up on the first error instead of trying again.
