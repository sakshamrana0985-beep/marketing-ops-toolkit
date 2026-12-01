"""
Worked example 2: doing it in-house with tooling, against hiring an agency.

This is the same spend question pointed at myself. An agency is a cost with
an output. So am I. The honest comparison is what each costs per year and
what each produces, and then the number that matters: what the agency would
have to charge for the decision to be close.

Fill in your own figures at the bottom. The defaults are placeholders.
"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import rupees  # noqa: E402


def annual_inhouse_cost(salary_inr, tool_costs_monthly_inr, ai_spend_monthly_inr):
    return salary_inr + (tool_costs_monthly_inr + ai_spend_monthly_inr) * 12


def annual_agency_cost(retainer_monthly_inr, project_fees_inr=0):
    return retainer_monthly_inr * 12 + project_fees_inr


def compare(inhouse, agency, scope_lines):
    saving = agency - inhouse
    print("Scope being compared")
    for line in scope_lines:
        print("  - " + line)
    print()
    print("  In-house, me plus tooling      %14s a year" % rupees(inhouse))
    print("  Agency retainer                %14s a year" % rupees(agency))
    print("  " + "-" * 48)
    if saving > 0:
        print("  Difference                     %14s a year in our favour" % rupees(saving))
        print("\n  The agency would have to come down to %s a month before this"
              % rupees(inhouse / 12))
        print("  is even a close call, and that is before the eight tools, which")
        print("  stay with the company and do not stop when a retainer ends.")
    else:
        print("  Difference                     %14s a year against us" % rupees(-saving))
        print("\n  On cost alone the agency wins. The case for in-house then has to")
        print("  rest on something else: speed, or knowing the products, or the")
        print("  tooling staying when the contract does not.")
    print("\n  What this does not count: my time has a ceiling and an agency's does")
    print("  not. If the scope doubles, the agency bills more and carries on. I")
    print("  cannot. That is the honest limit of this comparison.")


if __name__ == "__main__":
    # ---- fill these in with your real numbers before using this anywhere ----
    MY_SALARY = 900000          # placeholder: your annual cost to the company
    TOOLS_MONTHLY = 12000       # Vercel, Supabase, HubSpot, Apollo, Semrush, n8n
    AI_MONTHLY = 6000           # Claude API and the rest
    AGENCY_RETAINER_MONTHLY = 250000   # typical B2B retainer for this scope in India

    inhouse = annual_inhouse_cost(MY_SALARY, TOOLS_MONTHLY, AI_MONTHLY)
    agency = annual_agency_cost(AGENCY_RETAINER_MONTHLY)

    compare(inhouse, agency, [
        "Eight product lines, eleven offices, four regions",
        "Newsletter, four LinkedIn posts a week, blogs, landing pages",
        "Expos, seminars and webinars end to end",
        "Target account lists and lead routing for three sales regions",
        "Eight internal tools, built and maintained",
    ])
