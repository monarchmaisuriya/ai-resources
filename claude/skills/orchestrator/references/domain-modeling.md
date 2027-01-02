# When two terms might mean different things

Use this guide when the meaning of a term could change a rule, a module boundary, a public contract or an acceptance test. For an ordinary name change with no ambiguity, follow local conventions.

## Find the distinction

1. Read the nearest project glossary and relevant decision records if they exist. If the project maps terms by area, follow that map. Compare the definition with a concrete write, a reader that acts on it and a test. Distinguish documented intent, current behaviour and the requested change.
2. Look for a case where the meanings diverge. Can one event happen without the other? Can two records share the same owner but have different lifetimes? Use the smallest example that would change an outcome.
3. If the evidence settles it, use the project's term. If a product choice remains, give the example and ask which outcome is intended under the current playbook's decision rules. Keep unresolved meanings visible. A proposed definition alone does not authorize a migration.

## Keep the rule near its owner

Use the local term within each area. At a boundary, name the fact being exchanged, what establishes it and what the receiver can safely conclude. Where a translation loses information, show the missing case. Keep a public name stable until its callers have a migration path.

For example, a sender may call a message “sent” when a provider accepts it. A support screen may use “sent” to mean the destination confirmed delivery. A provider can accept a message and later report a bounce. Both the acceptance and the bounce remain true.

| Evidence | Accepted by provider | Delivery status |
| --- | --- | --- |
| Acceptance only | Yes | Unknown |
| Acceptance followed by bounce | Yes | Failed |
| Acceptance followed by delivery receipt | Yes | Delivered |

In this example, keep the old acceptance field for existing readers. A reader needing delivery status must use delivery evidence. An old record carrying only acceptance cannot prove delivery or failure. Test the case through the operation the reader uses.

## Record the result once

When documentation is in scope, update the existing glossary with the term, its scope, a short definition and a distinguishing example. Put implementation details in the appropriate contract or design document. If there is no glossary, use the current brief or plan unless a glossary was requested. Keep read-only work in the reply.

Carry the distinguishing example into acceptance criteria and tests. A decision record is useful when there was a consequential tradeoff a future maintainer could otherwise miss. Follow the project's existing rules for creating and superseding records.
