# Location, language and sponsorship

## Search coverage

By default run separate India and international searches on Jobs and Posts using Past month for every query. For targeted searches use the saved focus countries. If unavailable, start with Germany, the Netherlands, Canada, the UAE (including Dubai), the UK, Ireland, the US, Australia, France, Spain, Portugal, Sweden, Denmark, Switzerland and Poland. These are search starting points. Keep eligible roles elsewhere, including global remote work, unless the user narrows the scope.

Use the actual place of work and employment terms. A foreign employer hiring someone to work from India can be an India-based job. A remote role restricted to one country can require a move and local sponsorship. Check permitted countries, residency, required office attendance and mandatory time-zone overlap. A recruiter location or a remote badge alone cannot establish eligibility.

## Screen the specific opening

Read the current employer listing, application questions and original posting. Interpret the original language, preserving distinctions such as relocation expenses versus visa assistance. Give the vacancy's explicit restrictions priority over general employer statements, past sponsorship or search labels. Apply these rules together in every country, including India.

| Evidence | Decision |
| --- | --- |
| A language other than English is mandatory at any level | Skip. The language in which the JD was written alone imposes no requirement. |
| Additional language optional, preferred or absent | Continue. Flag ambiguous requirements without claiming proficiency. |
| Work from the applicant's current home is permitted | Continue without applying a relocation requirement. Check the actual employment and authorization terms. |
| A move is required and employer relocation assistance is explicitly unavailable, or the applicant must cover the entire move | Skip when assistance is required by the applicant. |
| The job requires existing local rights or residence the applicant lacks, or explicitly denies sponsorship the applicant needs | Skip, even if the company has previously sponsored hires. |
| Relocation or sponsorship is offered | Continue if the applicant meets the terms. Check both benefits independently. |
| Relocation or sponsorship is unmentioned or unclear | Keep otherwise eligible roles in the application flow. Mark the unknown in the report. Never present missing support information as an offer or refusal. |

If restrictions conflict, check the current employer source. Keep unresolved wording visible in the report. An explicit disqualifier takes precedence over an unrelated positive condition. Recheck eligibility on the employer site after a redirect and when new details appear in a form.

## Use confirmed answers

Read `data/application_answers.json`. Match countries by their full names, including equivalent localized names. Use the latest user corrections first.

- `authorized_to_work_in` lists countries where the applicant currently has work rights. `requires_sponsorship_in` maps employment countries to yes/no, using `default` for countries without a specific value. Apply each answer to the country in the question. Keep current authorization, future sponsorship, citizenship and visa type separate. Never derive citizenship, a permit type or expiry date from these answers.
- When `relocation.requires_employer_assistance` is true, give a conditional answer such as “I’m open to relocating with employer assistance.” Answer yes to an assisted move and no to a self-funded move. If support is unknown and a required yes/no would commit the applicant to moving unconditionally, flag that field and continue with other jobs. Never claim the applicant already lives at the destination.
- Keep the actual home address on resumes and forms. For applications requiring a move abroad and sponsorship, state the relevant conditions concisely where appropriate in the tailored email, letter or free-text answer. For example, “I would need work visa sponsorship and relocation assistance to move to Berlin.” Adapt to the actual destination and confirmed needs. Omit irrelevant relocation requests for jobs performed from India.
- If an essential personal answer is missing or the employer requires an unsupported statement, leave that application unresolved and report the exact question. Do not use a technical-fit score, old example or search location to fill it.

## Check evidence for international applications

For each otherwise eligible overseas opening, check current employer careers or mobility information and official immigration sources for the employment country. Look for recent public employer sponsorship records or comparable vacancies where available. Reuse findings for the same employer and country during the run, checking each JD independently. Distinguish current vacancy terms, country rules and historical hiring. Sponsor registration or past filings alone cannot establish an offer for this role. Missing public evidence alone does not disqualify the opening.

Record a concise dated note in the local run report with the job link, country, work model, required languages, relocation and sponsorship terms, decision and supporting links. Separate confirmed facts from uncertainties. Mention India-specific hiring only with explicit evidence. Avoid guessed rates or personal visa odds. Keep this research out of recruiter correspondence.
