# Scoring Rubric & Domain Taxonomy Reference

## Technical Taxonomy for Semantic Skill Matching

The ATS AI Resume Ranker uses a domain taxonomy to evaluate semantic relationships between technical skills. Even if a candidate omits an exact term specified by the job poster, the engine awards credit if the candidate demonstrates competency in recognized frameworks or equivalent tooling.

### Supported Domain Mappings:

| Category | Primary Competency | Inferred Equivalent & Framework Competencies |
| :--- | :--- | :--- |
| **Python Ecosystem** | `python` | `flask`, `django`, `fastapi`, `pandas`, `numpy`, `scipy`, `pytorch`, `tensorflow`, `celery`, `pydantic`, `pytest`, `sqlalchemy` |
| **Java Ecosystem** | `java` | `spring`, `spring boot`, `hibernate`, `maven`, `gradle`, `jpa`, `jvm`, `j2ee`, `microservices` |
| **JavaScript / TypeScript** | `javascript` | `typescript`, `react`, `vue`, `angular`, `node`, `nodejs`, `express`, `nextjs`, `redux`, `svelte` |
| **Databases (RDBMS)** | `mysql` / `sql` | `postgresql`, `postgres`, `sqlite`, `mariadb`, `rdbms`, `relational database`, `queries` |
| **NoSQL Databases** | `mongodb` / `nosql` | `document database`, `mongoose`, `redis` |
| **Containers & Orchestration** | `docker` | `kubernetes`, `k8s`, `containers`, `containerization`, `docker-compose`, `podman`, `helm` |
| **Cloud Platforms** | `aws` / `cloud` | `ec2`, `s3`, `lambda`, `cloudformation`, `iam`, `dynamodb`, `azure`, `gcp` |
| **Frontend Technologies** | `frontend` | `html`, `html5`, `css`, `css3`, `javascript`, `react`, `vue`, `tailwind`, `bootstrap` |
| **DevOps & CI/CD** | `devops` | `ci/cd`, `docker`, `kubernetes`, `jenkins`, `github actions`, `terraform`, `ansible` |

---

## Scoring Weight Breakdown

1. **Skills Relevance (65%)**:
   - Direct match: 1.0 per skill
   - Semantic inferred match: 0.75 per skill
   - Formula: $\min(1.0, \frac{\text{direct} \times 1.0 + \text{semantic} \times 0.75}{\text{total required}}) \times 65$

2. **Experience Stated / Duration (20%)**:
   - Demonstrated experience timeline: 20 points
   - Entry level / unspecified: 8 points

3. **Education Credentials & ATS Structure (15%)**:
   - Master's / Ph.D.: 10 points
   - Bachelor's / Diploma: 8 points
   - Structural Section Headings (Experience, Education, Skills, Projects, Summary): +1 point each up to 5 points.
