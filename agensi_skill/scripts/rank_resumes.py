#!/usr/bin/env python3
"""
ATS AI Resume Ranker CLI
Evaluates and ranks PDF resumes against job requirements using semantic skill inference.

Author: CHARITH DILSHAN
Email: charithdilshan1119@gmail.com
Contact: +94768451336
GitHub: https://github.com/CharithDilshan19
"""

import argparse
import json
import os
import sys

# Ensure UTF-8 output on all systems including Windows cmd/powershell
if hasattr(sys.stdout, "reconfigure"):
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

# Ensure local scripts directory is in path
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
if CURRENT_DIR not in sys.path:
    sys.path.insert(0, CURRENT_DIR)

try:
    import pymupdf as fitz
except ImportError:
    try:
        import fitz
    except ImportError:
        print("ERROR: PyMuPDF is not installed. Please run: pip install pymupdf", file=sys.stderr)
        sys.exit(1)

from ai_engine import evaluate_resume_ai

def extract_text_from_pdf(pdf_path):
    """Extracts raw text from a PDF file."""
    try:
        doc = fitz.open(pdf_path)
        text = "".join([page.get_text() for page in doc])
        doc.close()
        return text
    except Exception as e:
        print(f"Warning: Failed to extract text from {pdf_path}: {e}", file=sys.stderr)
        return ""

def collect_resumes(resume_target):
    """Collects all PDF files from a file path or directory."""
    pdf_files = []
    if os.path.isfile(resume_target):
        if resume_target.lower().endswith(".pdf"):
            pdf_files.append(resume_target)
    elif os.path.isdir(resume_target):
        for root, _, files in os.walk(resume_target):
            for file in sorted(files):
                if file.lower().endswith(".pdf"):
                    pdf_files.append(os.path.join(root, file))
    return pdf_files

def main():
    parser = argparse.ArgumentParser(description="Rank candidate resumes against job skills using Semantic ATS AI.")
    parser.add_argument("--skills", required=True, help="Comma-separated required skills (e.g., 'Python, Flask, Docker')")
    parser.add_argument("--job-title", default="", help="Optional job title (e.g., 'Senior Backend Engineer')")
    parser.add_argument("--resumes", required=True, help="Path to a PDF resume file or directory containing resumes")
    parser.add_argument("--format", choices=["json", "markdown"], default="json", help="Output format: json or markdown")
    parser.add_argument("--output", default="", help="Optional path to write output file")

    args = parser.parse_args()

    # Parse required skills
    skills_list = [s.strip().lower() for s in args.skills.split(",") if s.strip()]
    if not skills_list:
        print("ERROR: No valid skills provided.", file=sys.stderr)
        sys.exit(1)

    pdf_files = collect_resumes(args.resumes)
    if not pdf_files:
        print(f"ERROR: No PDF resumes found at '{args.resumes}'.", file=sys.stderr)
        sys.exit(1)

    results = []
    for pdf_path in pdf_files:
        filename = os.path.basename(pdf_path)
        raw_text = extract_text_from_pdf(pdf_path)
        if not raw_text.strip():
            continue

        eval_data = evaluate_resume_ai(raw_text, skills_list, job_title=args.job_title)
        results.append({
            "file_name": filename,
            "file_path": os.path.abspath(pdf_path),
            "score": eval_data["score"],
            "recommendation": eval_data["recommendation"],
            "matched_direct": eval_data["matched_direct"],
            "matched_semantic": eval_data["matched_semantic"],
            "all_matched": eval_data["all_matched"],
            "missing_skills": eval_data["missing_skills"],
            "experience_detected": eval_data["experience_detected"],
            "education_detected": eval_data["education_detected"],
            "ai_summary": eval_data["ai_summary"]
        })

    # Sort descending by ATS Score
    results.sort(key=lambda x: x["score"], reverse=True)

    if args.format == "markdown":
        output_str = f"# ATS Resume Ranking Leaderboard\n\n"
        if args.job_title:
            output_str += f"**Target Role:** {args.job_title}\n\n"
        output_str += f"**Required Skills:** {', '.join(skills_list)}\n\n"
        output_str += "| Rank | Candidate File | ATS Score | Match Tier | Experience | Matched Skills | Missing Skills |\n"
        output_str += "| :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n"
        for idx, r in enumerate(results, start=1):
            matched_str = ", ".join(r["all_matched"]) if r["all_matched"] else "None"
            missing_str = ", ".join(r["missing_skills"]) if r["missing_skills"] else "None"
            output_str += f"| {idx} | **{r['file_name']}** | **{r['score']}%** | {r['recommendation']} | {r['experience_detected']} | {matched_str} | {missing_str} |\n"
        
        output_str += "\n## AI Recruiter Summaries\n\n"
        for r in results:
            output_str += f"### {r['file_name']} (Score: {r['score']}% - {r['recommendation']})\n"
            output_str += f"- **Experience:** {r['experience_detected']}\n"
            output_str += f"- **Education:** {r['education_detected']}\n"
            output_str += f"- **Assessment:** {r['ai_summary']}\n\n"
    else:
        output_str = json.dumps({
            "job_title": args.job_title,
            "required_skills": skills_list,
            "total_candidates": len(results),
            "candidates": results
        }, indent=2)

    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output_str)
        print(f"Results saved to {args.output}")
    else:
        print(output_str)

if __name__ == "__main__":
    main()
