# Lesson 3.6 Notes: Tool response shaping and parameter disambiguation

- **Exam mapping:** CCDV-F v1.1 · Domain 8 — Tools and MCP (10%), Skill 1: Tool Design and Response Shaping (including Official Sample 3)
- **Baseline:** `anthropic-version: 2026-10-21`, Python SDK `2.16.0`, `claude-haiku-5-5`

## 1. Tool response shaping & explicit pagination cursors

Returning an untouched upstream REST response dumps internal UUIDs, audit trails, raw billing payloads, and shipping metadata straight into the conversation history—where every wasted token is **re-billed on every remaining turn** of the agent loop.

### Measured savings (`messages.count_tokens`)
| Payload | Size | Input tokens | Notes |
|---|---:|---:|---|
| Raw 50-record CRM dump | 44,297 bytes | 21,926 | Noise re-billed every turn |
| Minimal shaped + paginated JSON | **305 bytes** | **170** | **21,756 tokens saved (99.2% smaller)** |

Include explicit pagination metadata alongside the trimmed `items` list:
```json
{"returned": 3, "total_count": 50, "has_more": true, "next_cursor": "cursor_page_2_offset_3"}
```
Claude sees that more records exist and fetches page 2 only when the user asks.

## 2. Parameter disambiguation & `is_error: true` recovery (Official Sample 3)

**Failure pattern:** A vague `get_order_status` description (*"Looks up an order"*) lets Claude pass a customer name (e.g. `"Jordan Lee"`) into `order_id`, hit an error, and falsely tell the customer the order does not exist.

**Production & exam fix:**
1. **Document format & counter-examples in the tool definition:** State that `order_id` is an alphanumeric identifier (`ORD-XXXXX`, e.g. `ORD-48291`), **never a customer name or email**, and tell Claude to ask for it or call `search_orders(account_id=...)` first when missing.
2. **Enforce schema constraints:** Add `"pattern": "^ORD-[0-9]{5}$"` on `order_id` and clear boolean flags like `include_tracking`.
3. **Return actionable `is_error: true` tool results:** When validation fails, return `is_error: True` with a structured error message naming the expected `ORD-XXXXX` format and the `search_orders(account_id=...)` recovery path—triggering clean multi-turn self-correction (`search_orders` -> `get_order_status` -> accurate reply).

### Why Sample 3 rejects three common distractors
- **Generic system-prompt reminder:** Weaker than putting format rules and examples right next to the parameter names inside the tool schema.
- **Forcing `tool_choice`:** Forces another call to the same tool without fixing the invalid argument.
- **Adding `get_order_status_by_name`:** Expands tool surface, risks returning the wrong customer's order when names collide, and hides missing-identifier validation.

## 3. Tool-set sizing & `defer_loading: true`

Every upfront tool definition consumes input tokens on **every turn** and increases tool-selection confusion between overlapping verbs—even if Claude never invokes the extra tools.

### Measured schema overhead (`toolset_sizing.py`)
| Configuration | Input tokens | Delta |
|---|---:|---:|
| 3 focused support tools | **590** | Baseline |
| 33 tools all loaded upfront (3 support + 30 ERP) | 4,698 | `+4,108` overhead/turn |
| 3 loaded + 30 ERP tools with `defer_loading: True` (+ `tool_search_tool_regex_20251119`) | **974** | **Saved 3,724 tokens/turn** |

**Rule of thumb:** Scope tool sets per agent role first, and apply `defer_loading: true` with tool search whenever a large catalog must stay reachable on demand.
