---
name: linkedin-job-applier
description: Search recent LinkedIn job posts for QA automation, Python, DevOps/cloud, and AI roles, tailor a separate evidence-based resume PDF for each eligible JD, and prepare or send role-specific applications. Use when the user invokes $linkedin-job-applier or asks to run this LinkedIn application workflow.
---

# LinkedIn Job Applier

Search LinkedIn Posts for these role families, applying the site's **Past month** date filter:

- QA automation, QA engineer, SDET, and Playwright testing
- Python and backend developer
- DevOps and cloud engineer
- AI, machine learning, generative AI, and LLM engineer

Use one focused search per role family so results can be reviewed and deduplicated. Search more than the first screen or a fixed small batch when needed; inspect additional result pages/posts until the search is reasonably covered or the session limit is reached. Report how many results were actually reviewed. Prefer the connected MCP Explorer when available, then the configured Playwright MCP, then another already connected browser. Do not claim to have searched LinkedIn when no authenticated LinkedIn surface or search tool is available. If login is required, ask the user to sign in through the browser; never ask them to provide a password or session cookie in chat.

For each result, inspect the post and the actual job description when linked. Treat a job as eligible only when it is a real, current opening in one of the requested role families, its experience and location requirements fit the user's stated profile, and it has a usable application email for an email application. A QA job that mentions Python in its tools remains a QA application. A list of role families in a recruiter-services advertisement is not an opening for those developer roles. Exclude candidate marketing, staffing-service promotions, stale/closed roles, and posts with no direct application email. Do not infer or invent recruiter addresses. If a post has no email, report it separately as a potentially relevant non-email application instead of silently counting it as an email-eligible job.

## Resume per JD

Use the latest detailed resume configured by `APPLICANT_RESUME_PATH` as the source of truth. The user states four years of overall software engineering experience. Use that total where the JD fits, but do not turn it into four years in QA, Cloud, AI, or another specialty unless the resume supports that specific duration. Keep employers, titles, dates, education, certifications, technologies, and results factual.

For every eligible JD, make a separate tailored copy of the source resume as an **exactly one-page PDF**. Do not overwrite the source resume. Tailor the summary, skills order, relevant experience bullets, and project emphasis to the actual JD. Use skills and accomplishments already supported by the resume; do not add a JD keyword, tool, certification, metric, or responsibility as a claim when the source does not support it. You may emphasize listed skills/projects without presenting them as years of professional experience. Preserve the user's name and contact information, employment chronology, and education. Keep the strongest role-relevant material, concise bullets, and readable type; do not force one page by making text too small to read. Use the specific advertised title and company in a clear filename, for example `resumes/tailored/Company_QA_Automation_Engineer.pdf`. Keep generated resumes under the ignored `resumes/` directory and verify that each PDF opens, has exactly one page, and its extracted text matches the intended role before attaching it.

Create one tailored PDF for each distinct eligible role, including separate PDFs when one post advertises multiple openings. Match each email's subject, body, selected skills, and attachment to the same JD. Never attach the generic or another role's tailored resume when a JD-specific PDF is required. Run this as the direct LinkedIn automation workflow using the connected MCP/browser tools and an authenticated email sender that can attach the tailored PDF; do not route this workflow through `python run.py`, which attaches only the configured static resume. If no authenticated sender that accepts the tailored PDF is available, prepare the one-page PDFs and email drafts and report the sender limitation without sending the wrong attachment.

When tailoring QA resumes, prioritize the resume's actual Playwright, Pytest, API testing, unit/integration testing, and test automation evidence. When tailoring Cloud/DevOps, prioritize supported AWS, Docker, Kubernetes, CI/CD, Linux, and Python evidence. For AI, prioritize the listed AI/LLM/RAG/LangChain/LangGraph project and experience evidence. For Python/backend roles, prioritize Python, FastAPI, Flask, REST APIs, SQL/databases, integrations, and backend work. Never claim Terraform experience just because a JD lists it if the resume does not support it.

## Applications and email

Use the most specific advertised title in the subject and body. Before sending, select skills actually present in the resume, prioritizing overlap with the JD. Never claim a JD skill the resume does not support.

When the user asks to search and apply/send in the same request, send eligible applications in that run with their matching tailored PDFs, subject to the configured dry-run setting, recipient history, session limit, and rate limits. If the user asks only to search or review, prepare the eligible list, tailored PDFs, and email drafts without sending. Respect `EMAIL_DRY_RUN`; never change it to enable sending. A prior request to review does not authorize a later send. Deduplicate by recipient plus role so a previous QA application does not suppress a Python or AI application to the same recruiter.

Prefer the repository's existing `auto-job-applier` workflow when it can preserve role parsing, resume-based skill selection, recipient exclusions, rate limiting, sent-email tracking, and the matching tailored attachment. Inspect current input and history before updating them. Avoid replacing existing job posts; retain source content and add only newly reviewed, eligible posts. If the app, resume, LinkedIn access, email sender, or PDF creation capability is unavailable, state the specific limitation and prepare what can be completed without it.

After a run, report counts by role family, how many were skipped and why, which applications were sent or remain in dry-run, each tailored PDF created, and any access or configuration limitation. Do not expose recruiter email addresses in the summary unless the user asks for them.
