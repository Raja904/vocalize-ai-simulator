# Lead Tracking Schema

## Purpose

Track call progress and conversion outcomes in a simple sheet so the team can measure performance and prioritize follow-up.

## Recommended Columns

| Column | Description |
|---|---|
| Lead ID | Unique identifier |
| Name | Student or parent name |
| Phone | Phone number |
| Source | Offline / NAT payment not done / College Dost / other |
| Class | 11th / 12th / other |
| Lead Priority | High / medium / low |
| Call Attempted | Yes / no |
| Call Connected | Yes / no |
| Interest Level | Hot / warm / cold |
| Call Outcome | Interested / callback / not interested / wrong number / no answer |
| Objection | Main concern raised |
| Next Action | Send link / callback / manual follow-up / close |
| Assigned To | CBA or automated queue |
| Registration Status | Not started / link shared / registered |
| Notes | Free-text call summary |

## Example Rows

| Lead ID | Name | Phone | Source | Class | Lead Priority | Call Attempted | Call Connected | Interest Level | Call Outcome | Objection | Next Action | Assigned To | Registration Status | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L001 | Aarav | 98XXXXXXXX | Offline | 12th | High | Yes | Yes | Hot | Interested | None | Send link | AI Agent | Link shared | Wants details on timing |
| L002 | Sara | 97XXXXXXXX | NAT Payment not done | 11th | High | Yes | Yes | Warm | Callback | Need parental approval | Callback tomorrow | AI Agent | Not started | Asked to speak later |
| L003 | Imran | 96XXXXXXXX | College Dost | 12th | Medium | Yes | No | - | No answer | - | Retry later | AI Agent | Not started | No pickup on first attempt |

## Metrics to Report

- total leads tapped
- calls connected
- interested leads
- registrations completed
- callback conversion rate
- no-answer rate
- objection categories

