---
name: ats-ai-resume-ranker
description: Parse, screen, and rank PDF candidate resumes against job descriptions or required skills using semantic AI matching, career timeline detection, and multi-factor ATS scoring. Outputs structured ranking leaderboards and recruiter assessments in JSON or Markdown.
---

# ATS AI Resume Ranker

This skill enables AI agents to evaluate, screen, and rank candidate PDF resumes against specific job requirements. It uses token-boundary matching to prevent false positives, a semantic domain taxonomy to recognize related technologies (e.g., granting credit for Python when a candidate lists Django or FastAPI), detects years of career experience and educational degrees, and generates multi-factor ATS scores and recruiter summaries.

## Local Requirements (Buyer's Machine)
* **Python**: 3.8 or higher.
* **Dependencies**: Requires `pymupdf` for extracting text streams from PDF files.
  ```bash
  pip install pymupdf
  ```
* **API Keys**: **None required.** This skill runs 100% locally on the agent's/buyer's machine with zero external API dependencies or fees.

---

## How to Run This Skill

### Method 1: Command-Line Execution (CLI)
Agents can execute the standalone evaluation script using a shell command:

```bash
python scripts/rank_resumes.py --skills "<SKILLS>" --resumes "<PATH>" [--job-title "<TITLE>"] [--format <json|markdown>] [--output "<FILE>"]
```

#### Arguments:
| Argument | Required | Default | Description |
| :--- | :--- | :--- | :--- |
| `--skills` | **Yes** | - | Comma-separated required skills (e.g., `"Python, Flask, MySQL, Docker"`) |
| `--resumes` | **Yes** | - | Path to a single PDF resume file OR a folder containing multiple PDF resumes |
| `--job-title` | No | `""` | Optional job title (e.g., `"Senior Backend Engineer"`) |
| `--format` | No | `json` | Output format: `json` or `markdown` |
| `--output` | No | stdout | Optional path to write output file (e.g., `results.json` or `report.md`) |

#### Examples:

**Example 1: Rank a folder of resumes and get a Markdown leaderboard:**
```bash
python scripts/rank_resumes.py --job-title "Backend Developer" --skills "Python, Django, PostgreSQL, Docker" --resumes "path/to/resumes_folder" --format markdown
```

**Example 2: Evaluate a single resume in JSON format:**
```bash
python scripts/rank_resumes.py --skills "React, TypeScript, Tailwind" --resumes "path/to/candidate_resume.pdf" --format json
```

---

### Method 2: Python Module Import
If the agent is running inside an interactive Python session:

```python
import fitz
from scripts.ai_engine import evaluate_resume_ai

# 1. Extract text from PDF
doc = fitz.open("candidate_resume.pdf")
text = "".join([page.get_text() for page in doc])
doc.close()

# 2. Evaluate
required_skills = ["python", "flask", "docker", "mysql"]
result = evaluate_resume_ai(text, required_skills, job_title="Backend Developer")

print(f"Score: {result['score']}%")
print(f"Recommendation: {result['recommendation']}")
print(f"Matched Skills: {result['all_matched']}")
print(f"Missing Skills: {result['missing_skills']}")
print(f"AI Summary: {result['ai_summary']}")
```

---

## Scoring Model & Evaluation Criteria

The overall ATS Score (0–100%) is calculated using a multi-factor formula:

$$\text{ATS Score} = (65\% \times \text{Skills}) + (20\% \times \text{Experience}) + (15\% \times \text{Education \& Structure})$$

1. **Skills Relevance (65% Weight)**:
   - **Direct Token Match (100% value)**: Strict word boundaries `(?<![a-zA-Z0-9])skill(?![a-zA-Z0-9])` ensure short acronyms like `"C"` or `"R"` don't match common words like `"education"`.
   - **Semantic Inference (75% value)**: Uses a technical knowledge taxonomy to award credit for domain-adjacent skills (e.g., candidate listing *Django/FastAPI* receives credit for *Python*; *PostgreSQL* receives credit for *SQL*).
2. **Experience Depth (20% Weight)**:
   - Regex extraction detects stated experience (e.g., `5+ years stated`) and calculates career duration from employment date ranges.
3. **Education & Structure (15% Weight)**:
   - Identifies candidate degrees (Ph.D., Master's, Bachelor's) and standard ATS resume sections (Experience, Skills, Education, Projects).

### Match Tiers:
* 🟢 **Strong Match** ($\ge 75\%$): Exceeds core technical requirements with strong experience.
* 🟡 **Moderate Match** ($50\% - 74\%$): Meets several requirements or demonstrates adjacent skills.
* 🔴 **Low Match** ($< 50\%$): Significant technical skill gaps.

---

## Output Schema (JSON)

```json
{
  "job_title": "Python Backend Engineer",
  "required_skills": ["python", "flask", "mysql", "docker"],
  "total_candidates": 2,
  "candidates": [
    {
      "file_name": "candidate.pdf",
      "file_path": "/path/to/candidate.pdf",
      "score": 92,
      "recommendation": "Strong Match",
      "matched_direct": ["python", "flask", "mysql", "docker"],
      "matched_semantic": [],
      "all_matched": ["python", "flask", "mysql", "docker"],
      "missing_skills": [],
      "experience_detected": "4+ years stated",
      "education_detected": "Bachelor's Degree",
      "ai_summary": "Demonstrates competence in python, flask, mysql. Experience: 4+ years stated. Meets all requested core technical criteria."
    }
  ]
}
```

---

## Author & Support
* **Developer**: CHARITH DILSHAN
* **Email**: charithdilshan1119@gmail.com
* **Contact / WhatsApp**: +94768451336
* **GitHub**: https://github.com/CharithDilshan19

