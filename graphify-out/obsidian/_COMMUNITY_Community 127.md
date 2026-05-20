---
type: community
cohesion: 0.05
members: 41
---

# Community 127

**Cohesion:** 0.05 - loosely connected
**Members:** 41 nodes

## Members
- [[.test_cgnat_100_127_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_cgnat_100_64_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_dns_failure_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_empty_url_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_ipv4_mapped_ipv6_loopback_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_ipv4_mapped_ipv6_metadata_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_ipv6_loopback_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_ipv6_unique_local_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_link_local_169_254_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_localhost_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_loopback_ip_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_metadata_goog_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_metadata_google_internal_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_multicast_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_multicast_ipv6_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_no_hostname_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_non_cgnat_100_allowed()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_private_10_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_private_172_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_private_192_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_public_ip_allowed()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_public_url_allowed()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_unexpected_error_fails_closed()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[.test_unspecified_address_blocked()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[0.0.0.0 — unspecified address, can bind to all interfaces.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[100.0.0.1 is NOT in CGNAT range (100.64.0.010), should be allowed.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[100.64.0.010 (CGNATShared Address Space) is NOT covered by         ipaddress.i]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[ffff127.0.0.1 — IPv4-mapped IPv6 loopback.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[ffff169.254.169.254 — IPv4-mapped IPv6 cloud metadata.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[DNS failures now fail closed — block the request.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[Direct tests for the _is_blocked_ip helper.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[Multicast addresses (224.0.0.04) not caught by is_private.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[TestIsBlockedIp]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[TestIsSafeUrl]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[Tests for SSRF protection in url_safety module.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[Unexpected exceptions should block, not allow.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[Upper end of CGNAT range (100.127.255.255).]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[fc007 — IPv6 unique local addresses.]] - rationale - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[test_allowed_ips()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[test_blocked_ips()]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py
- [[test_url_safety.py]] - code - /home/tsukii0607/.hermes/hermes-agent/tests/tools/test_url_safety.py

## Live Query (requires Dataview plugin)

```dataview
TABLE source_file, type FROM #community/Community_127
SORT file.name ASC
```
