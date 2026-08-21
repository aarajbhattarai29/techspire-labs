````markdown
# Sales Lead Agent

A CrewAI-based AI agent that analyzes job candidates, scores them against a job description, allows human review, and generates personalized follow-up emails.

## Features

- Loads candidates from `leads.csv`
- Uses CrewAI to score candidates
- Shows the top 3 candidates for human review
- Allows re-scoring with additional feedback
- Generates personalized emails for every candidate
- Selected candidates receive an interview invitation
- Rejected candidates receive a polite rejection email
- Validates candidate names, job titles, company names, and email decisions
- Saves emails in the `email_responses/` folder

## Project Flow

```text
leads.csv
   ↓
Candidate Scoring
   ↓
Top 3 Candidates
   ↓
Human Review
   ↓
Personalized Email Generation
   ↓
email_responses/
````

## Requirements

* Python 3.11+
* CrewAI
* Required LLM/API credentials

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file and add the required API keys/configuration.

## Run

From the project root:

```bash
crewai run
```

Or run the application directly:

```bash
python -m sales_lead_agent.main
```

## Human Review

After scoring, the system displays the top 3 candidates:

```text
1. Quit
2. Redo lead scoring with additional feedback
3. Proceed with writing emails to all leads
```

Choose:

* `1` to exit
* `2` to provide additional scoring feedback
* `3` to generate emails

## Output

Generated emails are saved in:

```text
sales_lead_agent/email_responses/
```

Example:

```text
email_responses/
├── Daniel Martinez.txt
├── Emily Davis.txt
├── James Wilson.txt
└── ...
```

Each email is personalized using the candidate's information and the hiring decision.

```
```
