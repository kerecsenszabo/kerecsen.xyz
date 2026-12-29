# [kerecsen.xyz](https://kerecsen.xyz)

[![CI](https://github.com/kerecsenszabo/kerecsen.xyz/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/kerecsenszabo/kerecsen.xyz/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-Apache--2.0-blue.svg)](LICENSE)

Personal site and CV of **Kerecsen Szabó** — AI Engineer.

- 📧 kerecsen.szabo@gmail.com
- 📞 +36 30 345 3195
- 📍 Budapest, Hungary
- 🔗 [linkedin.com/in/kerecsenszabo](https://linkedin.com/in/kerecsenszabo) · [github.com/kerecsenszabo](https://github.com/kerecsenszabo)

## Summary

I build production AI and machine-learning platforms on Azure, connecting models to trusted data with secure, observable engineering practices. My work spans RAG, agents, data pipelines, infrastructure as code and cloud operations.

Across 8+ years in software engineering, data, and machine learning, I have delivered an internal RAG assistant, end-to-end retrieval pipelines, governed SQL agents, and production forecasting and recommendation systems.

I provision cloud infrastructure, manage cost and capacity, and create reusable architectures, onboarding materials and technical guidance that help other teams build and operate AI solutions.

## Products & projects

### Lifemem — Your life, remembered by any AI

An open-source MCP server that gives any AI assistant a persistent, evidence-cited memory of your life. Local-first and LLM-free, it keeps a typed profile, timeline, notes and versioned documents in one SQLite store.

- **Links:** [GitHub](https://github.com/kerecsenszabo/lifemem) · [PyPI](https://pypi.org/project/lifemem/)
- **Tags:** MCP, Python, SQLite, Local-first

### AI Job Assistant — Evidence-first CV generation and job tailoring

A local CLI that generates and tailors two-page CVs from a PDF or JSON source, audits LLM rewrites, benchmarks Ollama models and optionally chats with your CV and job descriptions through Lifemem.

- **Links:** [GitHub](https://github.com/kerecsenszabo/ai-job-assistant) · [PyPI](https://pypi.org/project/ai-job-assistant/)
- **Tags:** Python, Ollama, LangChain, CLI

## Experience

### AI Engineer — Independent AI Projects (2026 - Present)

- Built a LangGraph-based data agent that routes requests between domain retrieval and governed SQL tools, returning cited answers, limitations, controlled refusals and execution traces.
- Implemented read-only SQL safeguards using AST validation, single-statement SELECT policies, row limits and approved tool paths, with deterministic answer validation and safe fallback when model output failed.
- Built an end-to-end RAG pipeline with chapter-aware chunking, local embeddings, cosine retrieval, metadata filters, structured generation and fail-closed citation verification.
- Added request tracing for model and embedding versions, retrieved and cited evidence, verification outcomes, fallback state and end-to-end latency.
- Built an evidence-first job-analysis system combining RAG, criterion extraction, requirement matching, audited LLM rewriting and model benchmarking for latency, token usage and estimated cost.

### Machine Learning Engineer — The Estée Lauder Companies Inc. (November 2025 - October 2026)

- Built an internal RAG assistant over Confluence documentation for a global sales forecasting platform.
- Extended the RAG assistant to retrieve forecast and sales-history data and answer questions from stakeholders and regional sales planners.
- Enabled chatbot users to read, add and modify local rule sets, overrides and custom sales logic to enhance forecasts.
- Provisioned and operated production data, ML and AI pipelines across the Microsoft Azure ecosystem, including Azure Databricks, storage, data processing, model serving and supporting platform services.
- Managed cloud costs through resource tagging, budgets, consumption alerts, per-team usage attribution and capacity forecasting.
- Coordinated cost optimisation by reviewing resource utilisation and capacity forecasts, resizing or removing unused resources, and tuning workloads to control spend and improve production reliability.
- Created reusable reference architectures, deployment patterns and shared infrastructure components for production AI and data solutions.
- Onboarded engineering and data teams to the Azure platform, answered technical questions and developed training and enablement materials for deployment, operations and security practices.
- Built a global sales forecasting platform at the lowest level of granularity using Python and PySpark on Azure Databricks.
- Developed advanced SQL transformations and validation logic using joins, window functions, DDL and DML.
- Owned market-specific forecasting requirements across regional markets.
- Built reusable forecasting capabilities for the global platform from market-specific requirements.
- Partnered with planning, supply-chain and commercial stakeholders to translate market needs into production workflows.
- Wrote automated unit tests for forecasting workflows with pytest.
- Applied test-driven development and clean-code practices across forecasting workflows.
- Supported live production services across application, data, integration and model layers.
- Diagnosed production incidents across application, data, integration and model layers.
- Led design and architecture reviews for forecasting workflows.
- Mentored engineers across forecasting workflows.
- Drove incremental technical-debt reduction through documentation, code reviews and clean-code improvements.
- Served as a GitHub code owner for final pull-request reviews and approvals.
- Coordinated monthly code releases across the forecasting platform.
- Tracked model experiments, lineage and production use through MLflow.
- Developed and supported scikit-learn and XGBoost forecasting models in production.
- Tuned Spark workloads and resource allocation to improve scalability and production reliability.

### Machine Learning Engineer — EPAM Systems Inc. (February 2023 - October 2025)

- Delivered ML and data-engineering work for multinational clients in agile teams.
- Rapidly prototyped an MVP for forecasting global vaccine needs using available data during a one-month project.
- Presented the vaccine-demand forecasting MVP to the client.
- Developed live API-based recommender models.
- Operated live API-based recommender models for two years.
- Built batch inference services supporting the recommender models.
- Iterated on recommender models using experiment tracking in MLflow.
- Iterated on feature engineering for recommender models using experiment tracking in MLflow.
- Wrote automated unit tests for ML and data services with pytest.
- Applied test-driven development and clean-code practices across ML and data services.
- Scheduled batch model inference and data pipelines with Apache Airflow.
- Built GitHub Actions workflows to automate model training and deployment.
- Deployed API-based and batch inference model services using BentoML and Docker containers on Kubernetes.
- Configured model-serving infrastructure using infrastructure-as-code practices.
- Operated live model services with logging and monitoring in Datadog.
- Implemented retries, timeouts, error handling and health checks for live model services.
- Built live feature-engineering pipelines using Spark Streaming and Kafka.
- Worked primarily in Python with some Scala.
- Supported production services to meet SLOs and SLAs.
- Diagnosed incidents across application, data, integration and model layers.
- Benchmarked live model serving to assess performance and production readiness.
- Performance-tested Spark workloads.
- Tuned Spark workloads and resource allocation for production performance.
- Tracked A/B experiments for model upgrades.
- Introduced model upgrades gradually to manage deployment risk.
- Managed cloud costs through resource tagging, budgets, alerts and usage attribution for production ML services.
- Forecast capacity, reviewed resource utilisation and coordinated resizing or removal of unused infrastructure with service owners.
- Created reusable reference architectures and deployment patterns for production ML services.
- Onboarded engineers and client teams to shared ML platform practices, answered technical questions and developed training and enablement materials.
- Migrated legacy on-premises data pipelines to cloud services during a six-month project.
- Performed data and feature engineering in Python for the cloud migration.
- Used SQL Server DDL and DML for database management during the cloud migration.

### Software Engineer — Drem Innovation and Consulting Ltd. (July 2018 - January 2023)

- Developed embedded microprocessor software in C within a startup incubator.
- Built PC applications in C++ for projects across multiple domains.
- Built time-critical actuator-control systems.
- Built server-based data-collection services.
- Built data-storage and data-visualization tools.
- Supported startups end to end across complete hardware and software solutions, from PCB design through PC applications.
- Collaborated with founders and domain experts to turn early-stage ideas into working products.
- Progressed from Junior Software Engineer to Software Engineer with increasing responsibility for architecture, implementation and delivery.

## Education

- **Óbuda University** — Master of Science (MSc), Computer Engineering (2020 - 2022)
- **Óbuda University** — Bachelor of Science (BSc), Mechatronics Engineering (2014 - 2018)

## Publications

- **Evaluating the Socioeconomic Status of a Large Social Event Attendees** — IEEE, 25 October 2022 ([DOI: 10.1109/SACI55618.2022.9919469](https://doi.org/10.1109/SACI55618.2022.9919469))

## Certifications

- Databricks Certified Associate Developer for Apache Spark 3.0 — Databricks

## Languages

- English — Fluent
- Hungarian — Native
- German — Basic

---

*This README and [kerecsen.xyz](https://kerecsen.xyz/) are generated from [`data/cv.json`](data/cv.json) for career facts and [`data/site.json`](data/site.json) for website content. `data/cv.json` is the canonical portable CV.*

## Governance and transparency

- [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)
- [Transparency](TRANSPARENCY.md): how the site is generated, who built what and what was verified

## License

Apache-2.0. See [LICENSE](LICENSE) and [NOTICE](NOTICE).
