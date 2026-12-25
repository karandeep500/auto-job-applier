---
name: linkedin-job-applier
description: Search recent LinkedIn job posts for QA automation, Python, DevOps/cloud, and AI roles, assess each opening against the user's resume, and prepare or send role-specific applications. Use when the user invokes $linkedin-job-applier or asks to run this LinkedIn application workflow.
---

# LinkedIn Job Applier

Search LinkedIn Posts for these role families, applying the site's **Past month** date filter:

- QA automation, QA engineer, SDET, and Playwright testing
- Python and backend developer
- DevOps and cloud engineer
- AI, machine learning, generative AI, and LLM engineer

Use one focused search per role family so results can be reviewed and deduplicated. Prefer the connected MCP Explorer when available. If it is unavailable, use an already connected browser with Playwright when available, or the available computer-use browser controls. Do not claim to have searched LinkedIn when no authenticated LinkedIn surface or search tool is available. If login is required, ask the user to sign in through the browser; never ask them to provide a password or session cookie in chat.

For each result, inspect the post and the actual job description when linked. Treat a job as eligible only when it is a real, current opening in one of the requested role families, the applicant's resume supports the relevant role, the experience requirement fits the configured eligibility rules, and the post provides a usable application email. A QA job that mentions Python in its tools remains a QA application. A list of role families in a recruiter-services advertisement is not an opening for those developer roles. Exclude candidate marketing, staffing-service promotions, stale/closed roles, and posts with no direct application email. Do not infer or invent recruiter addresses.

Use the most specific advertised title for the subject and body. When a post lists several distinct openings, create a separate application for each eligible opening if the application email is explicit. Before sending, use the configured resume to choose only skills actually present in it, prioritizing skills that also appear in that opening's description. Never claim a JD skill that the resume does not support.

When the user asks to apply or send during this invocation, send only eligible applications through the project's configured email workflow or another explicitly connected sender. If the user asks only to search or preview, prepare a review list and do not send. Respect the configured dry-run setting, session limit, recipient history, and rate limits. Deduplicate by recipient plus role so a previous QA application does not suppress a Python or AI application to the same recruiter. Never change the user's dry-run setting to enable sending.

Prefer the repository's existing `auto-job-applier` workflow when it is available: preserve its role parsing, resume-based skill selection, recipient exclusions, rate limiting, and sent-email tracking. Inspect the current input and history before updating them. Avoid replacing existing job posts; retain the user's source content and add only newly reviewed, eligible posts. If the app, email configuration, resume, or LinkedIn access is unavailable, state the specific missing connection or configuration and prepare what can be completed without it.

After a run, report counts by role family, how many were skipped and why, which applications were sent or remain in dry-run, and any access or configuration limitation. Do not expose recruiter email addresses in the summary unless the user asks for them.
