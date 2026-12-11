I cannot write the weekly summary from data/sample_tickets_missing_col.csv. The file is missing the required column **first_response_at**, so the script stopped without computing any numbers.

Its columns are: ticket_id, created_at, resolved_at, category, priority. The script also needs first_response_at (the time of the first response to each ticket) to calculate first-response times and SLA breaches.

Please re-export the tickets with the first_response_at column included and I will run the summary for the week starting 2026-11-30.
