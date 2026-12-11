# SOP: Month-End Usage Review Before Invoicing

**Owner:** Billing Analyst
**Frequency:** Monthly, at month end
**Deadline:** Finish before invoices go out on the **3rd of the month**

## Purpose
Find customers whose vehicle count is well above their contract, so the account manager can deal with it before invoices go out.

## Roles
| Role | Responsibility |
|---|---|
| Billing Analyst | Exports usage, compares it to contracts, raises flags |
| Account Manager (AM) | Handles flagged customers and confirms which count to use when a contract is mid-renewal |

## Systems
- Admin portal (usage export)
- Salesforce (contracted vehicle counts)

## Procedure
1. **Export usage** for the month from the admin portal.
2. **For each customer, compare** the active vehicle count in the export with the **contracted vehicle count** in Salesforce.
3. **Check whether the contract is mid-renewal.**
   - If it is, **ask the AM which vehicle count to use** before doing the comparison.
4. **Work out the overage:** (actual vehicles - contracted vehicles) / contracted vehicles.
5. **If the customer is more than 10% over** the contracted count, **flag it to the AM** with:
   - Customer name
   - Contracted count and actual count
   - % over
6. **Make sure every flag reaches its AM before invoices go out on the 3rd.**

## Example
Contracted 50, actual 56: (56 - 50) / 50 = 12%. **Flag it.**
Contracted 50, actual 54: 8%. No flag.

## Checklist
- [ ] Usage exported from the admin portal
- [ ] Each customer compared to their Salesforce contract
- [ ] AMs asked about contracts that are mid-renewal
- [ ] Customers over 10% flagged to their AM
- [ ] Everything done before invoices go out on the 3rd

## Open items to confirm
- What does the AM do after a flag: change the invoice, contact the customer, or start an upsell? Does billing wait for an answer before invoicing?
- Is there a cutoff date for AMs to answer mid-renewal questions?
- Should we also flag customers who are well **under** their contracted count?
