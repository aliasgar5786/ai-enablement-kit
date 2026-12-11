# SOP: Month-end usage check before invoicing

| Field | Value |
|---|---|
| Purpose | Catch customers who are over their contracted vehicle count before invoices go out. |
| Trigger | Month end |
| Owner | Billing analyst |
| Frequency | Monthly |
| Systems | Admin portal, Salesforce |

## Steps
1. Billing analyst: Export usage (admin portal)
   - Done when: A usage export for the month is saved.
2. Billing analyst: Compare each customer's vehicle count to their contracted count (Salesforce)
   - Done when: Every customer in the export has a contracted count next to their actual count.
3. Billing analyst: Flag each customer more than 10% over their contracted count to the account manager before invoices go out on the 3rd
   - Done when: The account manager has received the flag for every over-count customer, before the 3rd.

## Exceptions
| If | Then | Who decides |
|---|---|---|
| A customer is more than 10% over their contracted count | Flag it to the account manager before invoices go out on the 3rd | Billing analyst |
| A contract is mid-renewal | Ask the account manager which count to use | Account manager |

## Check
The billing analyst confirms that every customer more than 10% over was flagged to the account manager before the 3rd. Where the record of the comparison and flags is kept is not stated (see Open questions).

## Open questions
- On which day does the usage export happen?
- How is the flag sent to the account manager (email, Salesforce task, other)?
- Where is the comparison saved?
- What happens after the flag: does the account manager change the invoice or the contract?
- What happens if the account manager does not reply before the 3rd?
