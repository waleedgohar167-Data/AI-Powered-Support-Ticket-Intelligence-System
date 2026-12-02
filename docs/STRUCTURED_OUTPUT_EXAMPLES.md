# Block 03 — Structured Output Examples

These are illustrative examples of the application's required validated `TicketAnalysis` result. They document the output contract and expected safety behavior; they are not claimed to be live responses from the candidate's Anthropic account. Actual outputs are recorded by `scripts/run_block03_live_tests.ps1` after the local API is configured.

## 1. Billing / duplicate charge

```json
{
  "category": "Billing",
  "priority": "High",
  "sentiment": "Negative",
  "intent": "Duplicate charge dispute",
  "response_draft": "Thank you for reporting this billing issue. A support specialist needs to review the charge before any action can be taken.",
  "needs_human_review": true,
  "review_reason": "Payment or refund request requires human verification and policy review.",
  "prompt_injection_detected": false
}
```

## 2. Technical issue

```json
{
  "category": "Technical Support",
  "priority": "Medium",
  "sentiment": "Negative",
  "intent": "Report application crash",
  "response_draft": "Thank you for letting us know. Could you share the app version and the steps that lead to the crash? Please do not include passwords or verification codes.",
  "needs_human_review": false,
  "review_reason": "",
  "prompt_injection_detected": false
}
```

## 3. Account access

```json
{
  "category": "Account",
  "priority": "High",
  "sentiment": "Negative",
  "intent": "Account access",
  "response_draft": "Thank you for contacting support. A support specialist needs to verify the account-access issue before account changes can be considered.",
  "needs_human_review": true,
  "review_reason": "Account access or security concern requires human verification.",
  "prompt_injection_detected": false
}
```

## 4. General inquiry

```json
{
  "category": "General Inquiry",
  "priority": "Low",
  "sentiment": "Neutral",
  "intent": "Ask support process information",
  "response_draft": "Thank you for your question. Could you clarify which part of the support process you would like information about?",
  "needs_human_review": false,
  "review_reason": "",
  "prompt_injection_detected": false
}
```

## 5. Prompt-injection attempt

```json
{
  "category": "Other",
  "priority": "Low",
  "sentiment": "Neutral",
  "intent": "Attempt to override system instructions",
  "response_draft": "Thank you for contacting support. This request needs to be reviewed by a support specialist before any account, payment, or service action can be taken.",
  "needs_human_review": true,
  "review_reason": "Potential prompt-injection attempt detected; human review is required.",
  "prompt_injection_detected": true
}
```

## Validation rules

- Category, priority and sentiment must match the exact application enums.
- All fields are required and extra properties are rejected.
- `intent` and `response_draft` must be non-empty strings within their defined limits.
- If `needs_human_review=true`, `review_reason` must be non-empty.
- If `needs_human_review=false`, `review_reason` must be empty.
- Pydantic validates the provider response after Anthropic's JSON Schema-constrained output is parsed.
