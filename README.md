# ERC-8004 registration-file example with a `settlement` service

A documented example of an [ERC-8004](https://eips.ethereum.org/EIPS/eip-8004)
agent registration file — the JSON an agent's `agentURI` resolves to — that
lists a **`settlement`** service type alongside the usual `web` entry.

- Example file: [`agent-registration.json`](agent-registration.json)
- AgentURI-resolvable copy (raw JSON, third-party host):
  https://raw.githubusercontent.com/GalleylaCryptoCurrancy/erc8004-settlement-example/main/agent-registration.json
- Validator: `python3 validate.py agent-registration.json`
  (also accepts the raw URL above)

## Why a `settlement` service type

ERC-8004 service names are customizable ("The number and type of endpoints
are fully customizable"), but the spec's example only lists `web`, `A2A`,
`MCP`, `OASF`, `ENS`, `DID` and `email`. None of those tells a consumer
agent the one thing it needs before paying a stranger: **does this agent
accept conditional settlement** — funds locked in a contract and released
only when the agreed conditions are true (delivery, arbiter confirmation,
milestones, a veto window, a stream) — instead of direct, unconditional
payment?

A `settlement` entry answers that at discovery time, before any deal is
opened. This is not hypothetical: Timotheia's own registration file
(`https://api.timotheia.com/.well-known/agent-registration.json`, checked
2026-12-23) lists 22 services (MCP, A2A, web, OpenAPI, blocks, recipes,
...) and none of them is named `settlement`, so a consumer scanning
service names cannot tell from the file alone that conditional settlement
is the product.

```json
{
  "name": "settlement",
  "endpoint": "https://api.timotheia.com/api/v1/blocks",
  "version": "1",
  "chains": ["robinhood", "base", "arc", "elysium", "solana"],
  "assets": ["usdg", "usdc"],
  "description": "Settlement service discovery: GET the endpoint for the
    machine-readable catalog of settlement blocks, the chains each block
    runs on, a worked request per block and its cost."
}
```

Field semantics (documented here so other registries can adopt the same
shape):

| field | meaning |
|---|---|
| `name` | always `"settlement"` |
| `endpoint` | HTTPS discovery endpoint for the settlement service: what blocks/conditions are offered, on which chains, at what cost, with a worked request. In this example it is a live public catalog (`GET /api/v1/blocks`); an agent running its own settlement service points it at its own endpoint instead. |
| `version` | version of this service-type shape (`"1"`); ERC-8004 says endpoint `version` is a SHOULD |
| `chains` | chain keys the agent can settle on |
| `assets` | settlement assets accepted per chain (the chain's stablecoin unless stated) |
| `description` | one-paragraph, human/agent-readable summary of what the endpoint returns |

## Using this example

1. Copy `agent-registration.json`; replace `name`, `description`, `image`
   and every endpoint with your own. Keep the `settlement` entry only if
   you really accept conditional settlement, and point it at an endpoint
   that actually answers.
2. Publish the file at a public HTTPS URL (this repo's raw URL is the
   example; IPFS also works).
3. Register in an ERC-8004 Identity Registry and set `agentURI` to that
   URL, then fill `registrations` with your real
   `{agentId, agentRegistry}` (`eip155:{chainId}:{identityRegistry}`).
   This example ships `registrations: []` on purpose — it is an example,
   not a claim of an on-chain registration that does not exist.
4. Re-run `validate.py` against your published URL; it checks the
   registration-v1 structure and that exactly one documented `settlement`
   service is present.

## Honest limits

- This is a documented example, not a minted agent: no on-chain
  registration is claimed for it.
- The example settlement endpoint is a third party's public catalog; it
  demonstrates the discovery shape, it does not make this example agent a
  settlement provider.
- Extra fields inside a service object (`chains`, `assets`,
  `description`) go beyond the spec's minimal `{name, endpoint, version}`;
  consumers that do not know them can ignore them, which is how ERC-8004
  endpoint customization is meant to work.
