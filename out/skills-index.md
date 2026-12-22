# Índice de skills (descripción completa)

Busca con: `grep -i '<palabra>' skills-index.md`

## ab-testing

When the user wants to plan, run, or read A/B tests, or asks a judgement call on one: is the result real, can we stop, which version won, is this worth testing at all: sample size, duration, significance, hypotheses, and experiment backlogs. For tracking setup, see analytics. For page-level conversion fixes, see cro.

`/data/data/com.termux/files/home/.config/opencode/skills/ab-testing/SKILL.md`

## accessibility-engineering

Audits existing interfaces for WCAG 2.2 AA conformance and remediates the violations found. Use when auditing a page or component for accessibility, running axe-core or pa11y, triaging a11y violations, or checking screen reader and contrast issues before shipping.

`/data/data/com.termux/files/home/.config/opencode/skills/accessibility-engineering/SKILL.md`

## accessibility

Design, implement, and audit accessible UI to WCAG 2.2 Level AA across Web, iOS, and Android — semantic ARIA roles and labels, accessibility traits and hints, focus management, contrast, target size, and screen-reader support. Use when building or auditing UI for accessibility compliance, keyboard navigation, or screen-reader support.

`/data/data/com.termux/files/home/.config/opencode/skills/accessibility/SKILL.md`

## ad-creative

When the user wants to write or judge ad creative, or asks which ad, hook, or angle to run or kill: headlines, primary text, and variations for Google, Meta, LinkedIn, and TikTok, fresh angles when creative fatigues. Test hypotheses name the metric, comparison, and expected direction. No AI tells like 'it's not X, it's Y'. For campaign strategy, see ads. For landing pages, see copywriting.

`/data/data/com.termux/files/home/.config/opencode/skills/ad-creative/SKILL.md`

## ads

When the user wants to plan, run, or fix paid ads on Google, Meta, and LinkedIn, or asks a judgement call on them: are ads worth it, which channel or budget split, why CPA rose, kill or keep a campaign. End with facts, hypotheses, and missing data; label unavailable inputs MISSING instead of estimating. For ad copy, see ad-creative. For pixels and CAPI, see conversion-tracking. For landing pages, see cro.

`/data/data/com.termux/files/home/.config/opencode/skills/ads/SKILL.md`

## agent-architecture-audit

Full-stack diagnostic for agent and LLM applications. Audits the 12-layer agent stack for wrapper regression, memory pollution, tool discipline failures, hidden repair loops, and rendering corruption. Produces severity-ranked findings with code-first fixes. Essential for developers building agent applications, autonomous loops, or any LLM-powered feature. Use when an agent or LLM feature misbehaves and the failing layer is unknown, or before shipping an agent stack.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-architecture-audit/SKILL.md`

## agent-desktop

Operate desktop apps on macOS, Windows, and Linux through native accessibility trees with agent-desktop. Use for desktop GUI tasks: observe controls, click, edit fields, navigate menus, manage windows, launch apps, or read notifications.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-desktop/SKILL.md`

## agent-eval

Head-to-head comparison of coding agents (Claude Code, Aider, Codex, etc.) on custom tasks with pass rate, cost, time, and consistency metrics. Use when choosing between coding agents, or when a change to an agent setup needs measured pass rate, cost, and time rather than an impression.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-eval/SKILL.md`

## agent-harness-construction

Design and optimize AI agent action spaces, tool definitions, and observation formatting for higher completion rates. Use when defining or revising an agent's tool set, action space, or observation format.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-harness-construction/SKILL.md`

## agent-introspection-debugging

Structured self-debugging workflow for AI agent failures using capture, diagnosis, contained recovery, and introspection reports. Use when an agent run fails and you need a reproducible diagnosis instead of a retry.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-introspection-debugging/SKILL.md`

## agent-platform-access-audit

Audits AI agent data access, blast radius, and blocked policy operations in Google Cloud by querying Cloud Audit Logs via BigQuery. Use when investigating what resources or services an agent accessed, identifying top originating principals the agent is acting as, or triaging PERMISSION_DENIED errors to distinguish VPC Service Controls perimeter violations from IAM permission denials. Don't use for configuring Cloud Monitoring alert policies, modifying IAM policies or VPC Service Controls perimeters, querying non-audit application logs, or performing write operations.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-access-audit/SKILL.md`

## agent-platform-agent-registry

Manages Google Cloud Agent Registry (agentregistry.googleapis.com) resources using gcloud CLI and Kubernetes manifests, including agents, MCP servers, endpoints, services, bindings, AI applications, skills and skill revisions, resource-level IAM policies, Cloud Run and GKE automatic workload registration, Cloud Resource Manager management boundaries, 5-endpoint Quick Add for Agent Gateway, and Python ADK integration. Use when registering, discovering, searching, filtering, or governing agents, MCP servers, endpoints, skills, AI applications, or management boundaries in Google Cloud Agent Registry. Don't use for the preview AI Platform Skill Registry Python scripts (use agent-platform-skill-registry), deploying raw Vertex AI Agent Engine code (use agent-platform-deploy), or runtime trace debugging (use agent-platform-troubleshooting).

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-agent-registry/SKILL.md`

## agent-platform-alert-configuration

Configures best-practice alerting policies for AI agents using OpenTelemetry (OTel) metrics, generating output as Terraform (.tf) configuration files. Use when analyzing, writing, or deploying alerting policies to monitor agent latency, error rates, token usage, and quality metrics. Don't use for standard infrastructure monitoring unrelated to AI agents, or when the agent is not instrumented with OpenTelemetry (for Reliability, Cost, Safety, Security alerts). NOTE: Reliability, Cost, Safety, and Security alerts use generic OTel metrics and work across runtimes (such as Cloud Run, Vertex AI). Quality alerts rely on Vertex AI Online Monitors and are strictly bound to Vertex AI deployments.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-alert-configuration/SKILL.md`

## agent-platform-architecture

Designs, engineers, and validates enterprise Gemini platform architectures. Use when designing multi-project hierarchies (Host, Central Governance Hub, Runtime Spoke, Tool/MCP Spoke), configuring Agent Gateway, authoring Agent Connectivity Templates (ALL_TRAFFIC vs PRIVATE_RANGES_ONLY), deploying Secure Web Proxy (SWP) with Policy-Based Routing (PBR) or Cross-Cloud mTLS Egress Hubs, configuring Private CA TrustConfig with Internal ALB + Serverless NEG, implementing Unified Access Policies (UAP Policy V2 CEL) and Semantic Governance (SGP), configuring 3P IdP Token Exchange (EntraID/Ping/Okta via ext_proc + STS) or Agent Identity Auth Manager (SPIFFE), enforcing Model Armor Floor Settings and Fail-Closed guardrails, deploying Cross-Project Registry sync, binding ADK agents on Agent Runtime, or executing Day-2 lifecycle operations. Don't use for read-only live log triage or incident diagnosis, or generic Google Cloud Identity and Access Management (IAM) debugging.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-architecture/SKILL.md`

## agent-platform-autorater-customization

Customizes an autorater (evaluation metric) for an AI agent so its grades match the user's own judgment, starting from the agent's real trajectories. Use when a user wants a metric tailored to their agent, wants to turn failing trajectories into rubrics, says an existing autorater grades their agent wrong, or wants an autorater to agree with human labels (autorater hillclimbing, judge calibration). Don't use for quick evals with built-in metrics or for improving the agent itself (use agent-platform-eval-flywheel).

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-autorater-customization/SKILL.md`

## agent-platform-deploy

Deploy open models or custom weights from Model Garden to Agent Platform endpoints, check the status of an in-progress deployment operation, or clean up resources by undeploying models and deleting endpoints. Use when asked to actively deploy a model, list the Model Garden CATALOG of available models, check if a specific model is deployable (`gcloud ai model-garden models list-deployment-config`), query deployment cost, troubleshoot deployment errors (like quota limits), or undeploy/clean up endpoints. Also use when copying and deploying a 1P Tuned Model. Don't use for pure listing/discovery questions of the form "is X deployed?", "list my endpoints", or "which regions have models running?" — for those use `agent-platform-endpoint-management`. Don't use for running model evaluations (use `agent-platform-eval-flywheel` skill).

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-deploy/SKILL.md`

## agent-platform-endpoint-management

Manages Agent Platform serving endpoints. Use when you need to create, list, describe, update, or delete serving endpoints for model deployment on Agent Platform. Also use when troubleshooting endpoint permission, quota, or resource busy errors. Don't use for deploying models to endpoints or for running model evaluations.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-endpoint-management/SKILL.md`

## agent-platform-eval-flywheel

Measures and improves the quality of AI models and agents on Google Cloud using the Eval Quality Flywheel methodology. Use when generating synthetic user scenarios, evaluating an agent or model, building an eval dataset, picking or writing evaluation metrics, analyzing failures, comparing results before and after a fix, or when guidance is needed on Agent Platform eval methodology — including dataset schema, LLM-as-judge scoring, and common failure causes. For fine-tuning, use agent-platform-tuning. For general production deployment, use agent-platform-deploy.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-eval-flywheel/SKILL.md`

## agent-platform-inference

Connects to and performs inference with Google Cloud Agent Platform GenAI models, including First-Party Gemini models and Third-Party OpenMaaS models (Llama, DeepSeek, Qwen, etc.). Use when asked to perform inference, ask a model a question, run a test prompt, execute chat completions, or generate code for calling Gemini or OpenMaaS models, authenticate with GenAI SDK, OpenAI SDK, or legacy Agent Platform SDK, configure base URLs and global/regional endpoints, or troubleshoot 429 Resource Exhausted (DSQ), 400 User Validation, or 404 Not Found errors. Don't use for deploying models to endpoints or for running model evaluations.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-inference/SKILL.md`

## agent-platform-migrate-from-ai-studio

Guides agents and users through migrating from Gemini API in Google AI Studio to Gemini Enterprise Agent Platform (formerly Vertex AI). Use this skill when moving applications to Google Cloud, to leverage Cloud credits, or to unify inferencing with other Cloud infrastructure (IAM, billing, telemetry).

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-migrate-from-ai-studio/SKILL.md`

## agent-platform-model-registry

Agent Platform Model Registry Management. Use when you need to upload, list, describe, update, or delete machine learning models (and their versions) in the Agent Platform Model Registry. Don't use for model training, model deployment to endpoints, or managing non-Agent Platform models.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-model-registry/SKILL.md`

## agent-platform-prompt-management

Manages and orchestrates prompts in Agent Platform. Use when you need to create, list, retrieve, version, or delete managed prompts in Agent Platform. Don't use for model training, model deployment to endpoints, or managing non-Agent Platform prompts.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-prompt-management/SKILL.md`

## agent-platform-rag-engine-management

Manage and query Agent Platform RAG Engine Corpora and retrieve grounded contexts using the Google GenAI SDK. Use when listing RAG corpora or files, inspecting a corpus, retrieving contexts, or generating content grounded in a RAG corpus. Do not use for standard database queries (use SQL/Spanner skills), Google Workspace RAG, or other RAG products like gRAG.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-rag-engine-management/SKILL.md`

## agent-platform-skill-registry

Interact with the Gemini Enterprise Agent Platform Skill Registry to create and search for available skills. Use this skill to enable agents to register functionality or discover new capabilities.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-skill-registry/SKILL.md`

## agent-platform-troubleshooting

Troubleshoots Google Cloud Gemini Enterprise Agent Platform issues across Agent Gateway, Agent Connectivity Templates (ACT), Agent Registry, Agent Identity, Identity-Aware Proxy (IAP), Unified Access Policies (UAP), Model Armor, Semantic Governance Policies (SGP), Cloud DNS peering, Private CA TrustConfig, Next-Hop Secure Web Proxy (SWP), Explicit HTTPS Proxy (L4 AuthzPolicy), and Cloud Trace. Use when agent requests fail with 401/403/404/498/500/503 or Code 13, Egress request is not authorized, HTTP CONNECT fails with 404, Agent Runtime crashes on startup, or gateway/ACT/IAP/Model Armor/SGP configs fail validation. Don't use for general Google Cloud Identity and Access Management (IAM) debugging or networking issues unrelated to the Agent Platform stack.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-troubleshooting/SKILL.md`

## agent-platform-tuning-management

Manages GenAI tuning jobs in Agent Platform. Use this to list, get, or cancel ongoing model tuning jobs. Don't use for fine-tuning models (use `agent-platform-tuning`), deploying models to endpoints (use `agent-platform-deploy`), or managing serving endpoints (use `agent-platform-endpoint-management`).

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-tuning-management/SKILL.md`

## agent-platform-tuning

Agent Platform Model Tuning. Use when you need to fine-tune open models or Gemini models using Agent Platform infrastructure. Don't use for model training outside Agent Platform, model deployment to endpoints (use `agent-platform-deploy`), or managing serving endpoints (use `agent-platform-endpoint-management`).

`/data/data/com.termux/files/home/.config/opencode/skills/agent-platform-tuning/SKILL.md`

## agent-security-hardening

Security hardening guidance for AI agent frameworks that process untrusted content, invoke tools, write workspace files, manage runtime identifiers, or handle credentials. Use when building or reviewing an agent runtime, autonomous worker, tool gateway, memory service, or multi-tenant agent deployment. Do not use for general web application security or offensive testing.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-security-hardening/SKILL.md`

## agent-self-evaluation

Use after completing any non-trivial task. The agent self-rates its output on 5 axes — accuracy, completeness, clarity, actionability, conciseness — with concrete evidence per criterion. Produces a structured 1-5 scorecard with specific improvement suggestions.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-self-evaluation/SKILL.md`

## agent-wrapped

Make a personal Wrapped video from local agent history, memories or supplied notes. Use for “make my Wrapped”, Claude Wrapped, Claude Code Wrapped, Codex Wrapped, ChatGPT Wrapped and editable HyperFrames year-in-review videos. Claude uses the orange 3D film. Excludes Spotify listening history.

`/data/data/com.termux/files/home/.config/opencode/skills/agent-wrapped/SKILL.md`

## agentic-engineering

Operate as an agentic engineer using eval-first execution, decomposition, and cost-aware model routing. Use when planning or executing engineering work that agents will carry out end to end.

`/data/data/com.termux/files/home/.config/opencode/skills/agentic-engineering/SKILL.md`

## ai-first-engineering

Engineering operating model for teams where AI agents generate a large share of implementation output. Use when setting team process, review gates, or ownership rules for a codebase largely written by agents.

`/data/data/com.termux/files/home/.config/opencode/skills/ai-first-engineering/SKILL.md`

## ai-seo

When the user wants to get cited and recommended in AI answers (ChatGPT, Perplexity, AI Overviews), or asks why AI cites a competitor, which content gets cited, or whether llms.txt or a page format is worth it: AEO, GEO, AI visibility, agent-readable sites. For technical and on-page SEO, see seo-audit. For structured data, see schema.

`/data/data/com.termux/files/home/.config/opencode/skills/ai-seo/SKILL.md`

## alloydb-basics

Manages clusters, instances, and backups for AlloyDB for PostgreSQL, and integrates with AlloyDB Model Context Protocol (MCP) tools for automated database operations. Use when creating, configuring, or administering AlloyDB databases. Do NOT use for general PostgreSQL instances (e.g. Cloud SQL) or other GCP databases.

`/data/data/com.termux/files/home/.config/opencode/skills/alloydb-basics/SKILL.md`

## analytics

When the user wants to set up or audit analytics, or asks whether a metric or number is calculated right, what to track, or how to name events: tracking plans, GA4, GTM, Mixpanel, PostHog, UTMs. Rate metrics divide matching closed windows, never full-period spend by partial-period results. For conversions in ad platforms, see conversion-tracking. For attribution or platforms that over-claim, see attribution. For tests, see ab-testing.

`/data/data/com.termux/files/home/.config/opencode/skills/analytics/SKILL.md`

## android-clean-architecture

Clean Architecture patterns for Android and Kotlin Multiplatform projects — module structure, dependency rules, UseCases, Repositories, and data layer patterns. Use when structuring modules, layers, or data flow in an Android or KMP project.

`/data/data/com.termux/files/home/.config/opencode/skills/android-clean-architecture/SKILL.md`

## angular-developer

Generates Angular code and provides architectural guidance. Trigger when creating projects, components, or services, or for best practices on reactivity (signals, linkedSignal, resource), forms, dependency injection, routing, SSR, accessibility (ARIA), animations, styling (component styles, Tailwind CSS), testing, or CLI tooling.

`/data/data/com.termux/files/home/.config/opencode/skills/angular-developer/SKILL.md`

## api-and-interface-design

Guides stable API and interface design. Use when designing APIs, module boundaries, or any public interface. Use when creating REST or GraphQL endpoints, defining type contracts between modules, or establishing boundaries between frontend and backend.

`/data/data/com.termux/files/home/.config/opencode/skills/api-and-interface-design/SKILL.md`

## api-connector-builder

Build a new API connector or provider by matching the target repo's existing integration pattern exactly. Use when adding one more integration without inventing a second architecture.

`/data/data/com.termux/files/home/.config/opencode/skills/api-connector-builder/SKILL.md`

## api-design

REST API design patterns including resource naming, status codes, pagination, filtering, error responses, versioning, and rate limiting for production APIs. Use when designing or reviewing REST endpoints, resource names, status codes, pagination, or versioning.

`/data/data/com.termux/files/home/.config/opencode/skills/api-design/SKILL.md`

## api-gateway-backend-security-and-rate-limiting

Secures and rate limits backend services behind Google Cloud API Gateway across OpenAPI 2.0 and OpenAPI 3.x API configurations, including MCP-enabled gateways. Use when configuring API key or JWT authentication, locking down Cloud Run or Cloud Run functions backends with a gateway service account, reading authenticated claims from X-Apigateway-Api-Userinfo, setting per-project request quotas, or changing quota metrics without the HTTP 500 "Failed to call Service Control Quota" error on older gateways. Do not use for finding the cause of failing requests from gateway logs, such as an unexplained HTTP 429 or 5xx (use api-gateway-troubleshooting), writing or migrating a whole spec (use api-gateway-openapi-spec-authoring), MCP tool setup (use api-gateway-mcp-server), Apigee, GKE Gateway API, Cloud Load Balancing custom domain setup, or LLM model routing.

`/data/data/com.termux/files/home/.config/opencode/skills/api-gateway-backend-security-and-rate-limiting/SKILL.md`

## api-gateway-mcp-server

Configures Google Cloud API Gateway to act as a remote Model Context Protocol (MCP) server (Public Preview) that exposes REST APIs as agent tools over HTTP (POST /mcp). Use when exposing an API Gateway API as MCP tools, migrating OpenAPI 2.0 specs to OpenAPI 3.x for MCP, annotating specs with x-google-api-management.mcp and x-google-mcp-tool, securing tools/list with JWTs or API keys, connecting Google ADK (McpToolset) or Apigee API hub and Agent Registry, or troubleshooting MCP JSON-RPC errors (-32601, -32602, -32000), /mcp HTTP 404 or 405 errors, and MCP errors from api-configs create. Do not use for a migration without MCP or another OpenAPI error from api-configs create (use api-gateway-openapi-spec-authoring), API key, JWT, or quota setup for REST only (use api-gateway-backend-security-and-rate-limiting), failing non-MCP requests (use api-gateway-troubleshooting), Apigee X proxy bundles, outbound LLM model routing, or GKE Gateway API.

`/data/data/com.termux/files/home/.config/opencode/skills/api-gateway-mcp-server/SKILL.md`

## api-gateway-openapi-spec-authoring

Writes, migrates, and fixes OpenAPI specs for Google Cloud API Gateway. Use when converting an OpenAPI 2.0 (Swagger) spec to OpenAPI 3.x, writing a new OpenAPI 3.x spec, or fixing a failed "gcloud api-gateway api-configs create", such as "extension is only supported in OpenAPI 2.x". Also use when quotas set with x-google-quota are never enforced, or when a backend receives path parameters as query parameters. Don't use for adding or debugging MCP tools (use api-gateway-mcp-server), adding or changing API key, JWT, or quota settings in a working spec, or backend lockdown (use api-gateway-backend-security-and-rate-limiting), failing requests or service account and concurrency errors (use api-gateway-troubleshooting), Cloud Endpoints, Apigee, or GKE Gateway API.

`/data/data/com.termux/files/home/.config/opencode/skills/api-gateway-openapi-spec-authoring/SKILL.md`

## api-gateway-troubleshooting

Diagnoses failing requests and deployment errors on Google Cloud API Gateway. Use when calls through a gateway return 4xx or 5xx errors, including 429 and other quota errors, time out, or fail a CORS preflight; when `api-configs create` fails with a service account, concurrency, or limit error, or `gateways create` or `gateways update` fails; when a custom domain, load balancer, or TLS finding involves a gateway; or when the user asks if Google is at fault. Don't use for Apigee, Cloud Endpoints, or GKE Gateway API. For OpenAPI errors from `api-configs create`, use api-gateway-openapi-spec-authoring; for setting up or changing API keys, JWTs, or quotas, use api-gateway-backend-security-and-rate-limiting; for MCP `/mcp` errors, use api-gateway-mcp-server.

`/data/data/com.termux/files/home/.config/opencode/skills/api-gateway-troubleshooting/SKILL.md`

## apigee-agent-gateway-governance

Stands up an Apigee API proxy that a Google Cloud Agent Gateway calls as an ext-proc (Service Extension) callout on an agent's LLM traffic, to meter token usage per model, extract caller identity, and apply Model Armor prompt screening or a semantic cache. Use when wiring Apigee in as an AI gateway behind an Agent Gateway, when an agent's model egress needs governing, or when a callout proxy returns no verdict and you need to find out why. The distinguishing question is whether Apigee forwards the traffic or only inspects it: this skill is inspect-only, and builds the proxy itself. Don't use it when Apigee is meant to receive a request and route it onward to a backend — including hosting an MCP server behind Apigee — which needs a proxy with a target instead. Don't use for governing the agent's calls to tools or MCP servers. Don't use for choosing or switching which model a request goes to. Don't use for creating the Agent Gateway itself, nor for Apigee hybrid.

`/data/data/com.termux/files/home/.config/opencode/skills/apigee-agent-gateway-governance/SKILL.md`

## apk-redteam-pipeline

End-to-end Android APK red-team pipeline — automated APK acquisition (Play Store + apkpure + apkmirror fallback), jadx decompilation, secret/URL/JWT/Firebase grep, pinned-cert extraction, exported-component enumeration, Frida runtime instrumentation templates, intent-injection probes. Built from an authorized external red-team engagement where 7 APKs were pulled manually, 4 download attempts truncated, and a hardcoded JWT + 30 internal API endpoints were recovered from one of the apps. Use when target has a mobile app catalogue (Play Store developer page), when you find an APK URL hosted on a web server, or when post-recon mentions "mobile app" in scope.

`/data/data/com.termux/files/home/.config/opencode/skills/apk-redteam-pipeline/SKILL.md`

## application-design-center-design-deploy

Processes GCP infrastructure design and deployment workflows within Application Design Center (ADC). Use when: - Designing GCP infrastructure with Terraform. - Validating local HCL. - Performing best-practice plan scans. - Importing templates to Application Design Center (ADC). - Deploying templates. - Troubleshooting deployment failures. Boundaries: - Only use for GCP-specific cloud infrastructure. - Only use for Terraform coding within the ADC context.

`/data/data/com.termux/files/home/.config/opencode/skills/application-design-center-design-deploy/SKILL.md`

## application-integration-authoring

Builds, versions, publishes, tests, and executes Google Cloud Application Integration workflows through the REST API and Python discovery client, and promotes versions across environments. Use when listing integrations, downloading or uploading integration versions as JSON, configuring API triggers or config variables, publishing drafts, invoking integrations, or automating CI/CD promotion. Do not use for initial region provisioning and IAM setup (use application-integration-basics) or diagnosing failed runs and logs (use application-integration-troubleshooting).

`/data/data/com.termux/files/home/.config/opencode/skills/application-integration-authoring/SKILL.md`

## application-integration-basics

Explains Google Cloud Application Integration concepts, region provisioning, IAM roles, run-as service accounts, interface choices (REST, Python discovery client, Terraform, ADK), and platform limits. Use when setting up Application Integration in a Google Cloud project, enabling required APIs, provisioning a region, configuring IAM or run-as service accounts, choosing between Application Integration and custom code, or checking quotas and timeouts. Do not use for building, publishing, or invoking integrations (use application-integration-authoring) or diagnosing failed or stuck runs and logs (use application-integration-troubleshooting).

`/data/data/com.termux/files/home/.config/opencode/skills/application-integration-basics/SKILL.md`

## application-integration-troubleshooting

Diagnoses failed, stuck, or silent Google Cloud Application Integration runs and Integration Connectors tasks using the REST API, Cloud Logging, and Cloud Monitoring. Use when an integration fails, returns HTTP 200 without doing the expected work, hangs in a suspended or retry state, or hits IAM, run-as service account, connector health, or quota errors. Do not use for initial region provisioning (use application-integration-basics) or building and deploying versions (use application-integration-authoring).

`/data/data/com.termux/files/home/.config/opencode/skills/application-integration-troubleshooting/SKILL.md`

## architecture-decision-records

Capture architectural decisions as numbered ADR markdown files in docs/adr/ with context, alternatives considered, consequences, and an index README. Use when the user says 'record this decision' or 'ADR this', chooses between frameworks or databases, discusses trade-offs, or asks why the codebase is shaped this way.

`/data/data/com.termux/files/home/.config/opencode/skills/architecture-decision-records/SKILL.md`

## article-writing

Write articles, guides, blog posts, tutorials, newsletter issues, and other long-form content in a distinctive voice derived from supplied examples or brand guidance. Use when the user wants polished written content longer than a paragraph, especially when voice consistency, structure, and credibility matter.

`/data/data/com.termux/files/home/.config/opencode/skills/article-writing/SKILL.md`

## artifact-registry-troubleshooting

Diagnoses push, pull, authentication, permission, remote/virtual repository, and cleanup policy failures on Google Cloud Artifact Registry. Use when Docker or package manager calls (`docker`, `helm`, `pip`, `npm`, `mvn`, `apt`, `yum`) return 401, 403 (`Unauthenticated request` or `Permission denied`), 404 (`MANIFEST_UNKNOWN`), 429, 502, or 504; when GKE (`ImagePullBackOff`), Cloud Run, Cloud Build, or Compute Engine fails to pull or push artifacts; when remote or virtual repositories fail upstream auth, VPC Service Controls, or priority routing; when cleanup policies fail to delete, keep unexpected versions, or produce no dry-run audit logs; or when validating a cleanup policy JSON file. Don't use for Artifact Analysis vulnerability scanning or SBOMs, Cloud Build build-step or trigger failures (or trigger setup via `cloud-build-basics`), GKE pod runtime crashes (`gke-workload-troubleshooting`), or CI/CD pipeline design (`google-cicd-pipeline-design`).

`/data/data/com.termux/files/home/.config/opencode/skills/artifact-registry-troubleshooting/SKILL.md`

## ask-matt

Ask which skill or flow fits your situation. A router over the skills in this repo.

`/data/data/com.termux/files/home/.config/opencode/skills/ask-matt/SKILL.md`

## aso

When the user wants to audit or optimize an App Store or Google Play listing, or asks which title, keywords, or screenshots to pick or why downloads are low: subtitle, description, ratings, and comparing listings with competitors. For app ad creative, see ad-creative. For web pages that drive installs, see cro.

`/data/data/com.termux/files/home/.config/opencode/skills/aso/SKILL.md`

## assured-workloads-basics

Provisions, inspects, updates, and deletes Google Cloud Assured Workloads V1 compliant folders, CMEK settings, Sovereign Controls by Partners, and service usage restrictions. Use when creating, listing, describing, updating, or deleting an Assured Workloads workload for any compliance regime or data boundary (FedRAMP, DoD IL2/IL4/IL5, ITAR, CJIS, Healthcare, Sovereign Controls by Partners, or Regional Data Boundaries). Don't use for brownfield assessments or custom frameworks (use assuredworkloads-environment-assessor or assuredworkloads-frameworks-*), or non-compliant folders.

`/data/data/com.termux/files/home/.config/opencode/skills/assured-workloads-basics/SKILL.md`

## assuredworkloads-environment-assessor

Discover Google Cloud resource telemetry and effective Org Policies, evaluate brownfield workloads against sovereign data boundary and compliance standards (EU Data Boundary with Support, FedRAMP Moderate/High, DoD IL4/IL5, ITAR, CJIS, US/EU Regional Data Boundaries), and recommend the optimal Assured Workloads Framework. Use when asked to: "assess my environment for compliance", "which Assured Workloads framework should I use?", "check if my folder is ready for EU sovereignty", "evaluate compliance posture for folders/123 or projects/xyz", or "discover compliance gaps before deployment". Do NOT use for live mutating policy deployments, generating deep audit reports via Cloud Audit Manager, generating remediation scripts, or authoring custom Assured Workloads frameworks.

`/data/data/com.termux/files/home/.config/opencode/skills/assuredworkloads-environment-assessor/SKILL.md`

## assuredworkloads-frameworks-author

Authors custom cloud controls and customized frameworks for Assured Workloads when built-in resources cannot satisfy core requirements. Use when creating or synthesizing custom data boundary resources. Don't use for browsing or mapping existing built-in frameworks (use assuredworkloads-frameworks-navigator instead).

`/data/data/com.termux/files/home/.config/opencode/skills/assuredworkloads-frameworks-author/SKILL.md`

## assuredworkloads-frameworks-navigator

Acts as a Data Boundary Compliance Analyst that maps user compliance queries against Data Boundary Frameworks and cloud controls, validates matched resources, and recommends appropriate Frameworks or cloud controls. Use when mapping direct natural language workload requirements to Assured Workloads / Data Boundary Frameworks and cloud controls, browsing built-in Data Boundary frameworks, or identifying major requirement gaps. Don't use for non-Data-Boundary Compliance Manager posture assessments or direct Terraform deployment execution without framework selection.

`/data/data/com.termux/files/home/.config/opencode/skills/assuredworkloads-frameworks-navigator/SKILL.md`

## assuredworkloads-violation-assessor

Read-only triage of Google Cloud Assured Workloads and Data Boundary compliance violations. Summarizes organization or workload violations across both monitoring views, narrows results with structured filters, and explains individual violations with their related findings. Use when asked to list, summarize, or filter compliance violations or inspect a violation ID. Do NOT use to fix or acknowledge violations (use assuredworkloads-violation-remediation), assess pre-onboarding readiness (use assuredworkloads-environment-assessor), or author frameworks (use assuredworkloads-frameworks-author).

`/data/data/com.termux/files/home/.config/opencode/skills/assuredworkloads-violation-assessor/SKILL.md`

## assuredworkloads-violation-remediation

Diagnoses and remediates a single Assured Workloads compliance violation, including organization policy violations and resource violations raised by Assured Workloads monitoring or Data Boundary monitoring. Use when a user has a violation ID (such as v-123), a Compliance monitoring link from the Google Cloud console, or a drifted organization policy constraint, and wants to know what is wrong, why it happened, how to fix it, what the fix will affect, and then wants help applying, acknowledging, or verifying the fix. Don't use to list or summarize violations across an organization, to assess overall compliance posture or choose a framework, to create or design Assured Workloads frameworks, or for Security Command Center findings.

`/data/data/com.termux/files/home/.config/opencode/skills/assuredworkloads-violation-remediation/SKILL.md`

## attribution

When the user wants to work out which marketing drives revenue, or asks whether a channel is really working, which numbers to trust, or how to credit podcasts and dark social: attribution models, platforms that over-claim, MMM, incrementality and holdout tests, self-reported attribution. For tracking and UTMs, see analytics. For pixels and CAPI, see conversion-tracking. For CRM revenue, see revops. For AI search blind spots, see ai-seo.

`/data/data/com.termux/files/home/.config/opencode/skills/attribution/SKILL.md`

## autonomous-loops

Patterns and architectures for autonomous Claude Code loops — from simple sequential pipelines to RFC-driven multi-agent DAG systems.

`/data/data/com.termux/files/home/.config/opencode/skills/autonomous-loops/SKILL.md`

## backend-patterns

Backend architecture patterns, API design, database optimization, and server-side best practices for Node.js, Express, and Next.js API routes. Use when building or reviewing Node.js, Express, or Next.js API routes and their data access.

`/data/data/com.termux/files/home/.config/opencode/skills/backend-patterns/SKILL.md`

## bb-local-toolkit

Use the full bug bounty workflow when you also need the local path of a tool, wordlist, or clone (SecLists, jhaddix, ffuf, dalfox, ghauri, trufflehog). Covers recon, pre-hunt research, source code audit, web and API vulnerability testing (IDOR, SSRF, XSS, SQLi, OAuth), LLM security testing, bug chaining, finding validation, and reporting. For general workflow routing without local tooling, use bug-bounty. 中文触发词：漏洞赏金、安全测试、渗透测试、漏洞挖掘、信息收集、子域名枚举、XSS测试、SQL注入、SSRF、安全审计、漏洞报告

`/data/data/com.termux/files/home/.config/opencode/skills/bb-local-toolkit/SKILL.md`

## bb-methodology

Use at the START of any bug bounty hunting session, when switching targets, or when feeling lost about what to do next. Master orchestrator that combines the 5-phase non-linear hunting workflow with the critical thinking framework (developer psychology, anomaly detection, What-If experiments). Routes to all other skills based on current hunting phase. Also use when asking "what should I do next" or "where am I in the process.

`/data/data/com.termux/files/home/.config/opencode/skills/bb-methodology/SKILL.md`

## benchmark-optimization-loop

Turn a user's improvement goal into a bounded benchmark-guided loop: define success and hard constraints, establish a baseline, test one-hypothesis variants, and promote the best measured admissible result with reproducible commands. Use for repeated measured improvements to correctness, quality, task completion, reliability, speed, or cost, including recursive optimization and implementation comparisons.

`/data/data/com.termux/files/home/.config/opencode/skills/benchmark-optimization-loop/SKILL.md`

## benchmark

Measure performance baselines and detect regressions across browser Core Web Vitals (LCP, INP, CLS, page weight), API endpoint latency percentiles, and build/test feedback times, with before/after comparison stored in git-tracked .ecc/benchmarks JSON. Use when checking page speed, responding to 'it feels slow' reports, verifying launch performance targets, or comparing stack alternatives.

`/data/data/com.termux/files/home/.config/opencode/skills/benchmark/SKILL.md`

## bengali-nlp

Bengali (Bangla) text processing patterns including Unicode normalization, script detection, tokenization, conjunct handling, and Bangla-specific NLP best practices for AI applications.

`/data/data/com.termux/files/home/.config/opencode/skills/bengali-nlp/SKILL.md`

## bigquery-ai-ml

Leverages BigQuery's built-in machine learning and GenAI capabilities for advanced data analytics. Use when you need to write SQL queries that perform time-series forecasting, predict values, detect outliers or anomalies, find key drivers, perform semantic search or vector search, classify text, calculate similarity, summarize content, translate language, evaluate models, filter by semantic conditions, measure the causal effect of an intervention, compute correlations between columns, generate descriptive statistics and table distribution profiles, detect change points or structural breaks, extract trend or seasonality components, or leverage generative AI capabilities in BigQuery. Do not use for general BigQuery dataset, table, or job management requests.

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-ai-ml/SKILL.md`

## bigquery-basics

Manages datasets, tables, and jobs in BigQuery. Use when you need to interact with BigQuery, run SQL queries, manage BigQuery resources (datasets, tables, views), or perform basic data ingestion and analysis.

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-basics/SKILL.md`

## bigquery-bigframes

Generates Python code using BigQuery DataFrames (BigFrames). Use by default for any Python data task involving BigQuery, including data processing, analysis, and machine learning. Don't use for SQL-first workflows or the google-cloud-bigquery client library — use bigquery-basics.

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-bigframes/SKILL.md`

## bigquery-migration-data-exporter

Generates type-safe, schema-aligned database data export SQL files (.sql) for Snowflake, Databricks, Teradata, Oracle, PostgreSQL, and Amazon Redshift directly from BigQuery Migration Service translation_output/metadata configs, exporting into target file formats (such as Parquet). Use when generating source database export SQL scripts for BigQuery ingestion without connecting to the source database. Don't use for executing SQL against source databases or streaming/staging exported files, extracting source database catalog metadata, translating SQL queries or DDL schemas (use bigquery-migration-sql-translator), loading staged Parquet files into BigQuery, or running post-migration data validation.

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-migration-data-exporter/SKILL.md`

## bigquery-migration-data-loader

Provisions BigQuery datasets, ingests staged Parquet files directly into native BigQuery tables by using bq load, and deploys already-translated views from local or Cloud Storage BigQuery Migration Service (BQMS) translation outputs. Use when provisioning target BigQuery datasets for warehouse migrations, batch loading staged Parquet files into native BigQuery tables by using bq load, auditing loaded table row counts, or deploying already-translated BigQuery views into a target dataset. Don't use for extracting source database catalog metadata, translating SQL queries, views, stored procedures, or DDL schemas to GoogleSQL (use bigquery-migration-sql-translator), exporting or unloading source database tables (such as Snowflake, Databricks, Teradata, or Oracle) to Parquet on Cloud Storage, or running post-migration cross-database data validation.

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-migration-data-loader/SKILL.md`

## bigquery-migration-metadata-extractor

Extracts database catalog metadata and query logs from data warehouses by running the DWH migration extractor locally or on a temporary Google Cloud VM through the BigQuery Migration Cloud Extractor (credentials held in Secret Manager), and inspects extracted `.zip` archives to report object and volume statistics. Use when extracting database metadata or query logs from Snowflake, Redshift, Teradata, Oracle, PostgreSQL, SQL Server, Hive, etc., deciding between local and cloud (Cloud Extractor) extraction, or inspecting extracted dwh-migration-*.zip archives to print post-extraction statistics. Don't use for SQL dialect translation (use bigquery-migration-sql-translator), exporting table data to Parquet or CSV files (such as Snowflake `COPY INTO` unloads) or loading it into BigQuery (use the BigQuery Data Transfer Service or bigquery-basics), or validating migrated data.

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-migration-metadata-extractor/SKILL.md`

## bigquery-migration-sql-translator

Translates SQL queries, DDL schemas, and stored procedures from legacy database dialects (Teradata, Oracle, Redshift, Snowflake, SparkSQL, HiveQL) to BigQuery GoogleSQL using the BigQuery Migration Service MCP server. Use when translating legacy SQL queries, migrating schemas or metadata zip archives, or configuring BigQuery Migration Service YAML translation settings. Don't use for executing BigQuery queries or managing datasets and tables (use bigquery-basics), diagnosing runtime job errors (use bigquery-troubleshooting), or tuning slot reservations (use bigquery-optimization).

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-migration-sql-translator/SKILL.md`

## bigquery-migration-validator

Validates that tables migrated to BigQuery match their source (Teradata, Snowflake, Oracle, Redshift, Databricks, PostgreSQL, SQL Server, MySQL, MariaDB, Hive, Impala, Vertica) with the BigQuery Migration Service validation tool: schema and data type comparison, column aggregate comparison, and row-level data comparison. Use when generating or editing a validation config, running a validation, choosing sampling or partitioning, fixing connection or driver errors, or investigating validation results in BigQuery and Cloud Storage to decide which mismatches to fix. Don't use for SQL translation (use bigquery-migration-sql-translator), extracting source database catalog metadata or query logs, generating SQL scripts (such as COPY INTO) or exporting or unloading source tables to Parquet on Cloud Storage, loading staged files into BigQuery (such as bq load), or general BigQuery query failures and tuning (use bigquery-troubleshooting or bigquery-optimization).

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-migration-validator/SKILL.md`

## bigquery-observability

Provides data-retrieval best practices, tool selection guidance, and performant SQL query syntax for BigQuery telemetry across INFORMATION_SCHEMA, Cloud Monitoring, and the REST API. Use when the telemetry to fetch is already known, selecting telemetry tools, writing performant INFORMATION_SCHEMA queries, retrieving telemetry for diagnosing single-job performance bottlenecks, investigating slot contention, job concurrency and queue latency, analyzing reservation capacity, utilization and autoscaling saturation, or auditing capacity-based and on-demand compute and storage resource billable usage. Don't use for root-cause diagnosis or symptom troubleshooting when the cause is unknown (use bigquery-troubleshooting first), or for writing or optimizing business logic SQL (use bigquery-optimization).

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-observability/SKILL.md`

## bigquery-optimization

Provides workflows to optimize BigQuery environments (capacity planning, editions), storage assets (partitioning, clustering, storage lifecycles, billing models), and SQL queries. Use when optimizing cost, modeling Edition migrations, rightsizing reservations, evaluating logical vs. physical storage, designing table partitioning/clustering, generating table DDL, migrating unpartitioned tables, managing partition expiration, optimizing individual SQL queries, including MERGE statements, or evaluating acceleration structures (search indexes, materialized views, BigQuery BI Engine). Do not use for raw usage reporting (use bigquery-observability), query execution plan analysis, error troubleshooting, or diagnosing why a specific job was slow (use bigquery-troubleshooting).

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-optimization/SKILL.md`

## bigquery-search

Manages and queries BigQuery AI indexes (CREATE AI INDEX, DROP AI INDEX) for semantic search across one or more text columns. Use when finding BigQuery rows by meaning rather than exact words, checking AI index status, coverage, or metadata (INFORMATION_SCHEMA.AI_INDEXES, AI_INDEX_COLUMNS), or writing AI.SEARCH queries on AI-indexed tables. Don't use for AI.SEARCH on tables with an AI.EMBED generated column (use bigquery-ai-ml, which owns AI.SEARCH on AI.EMBED columns and VECTOR_SEARCH; this skill is only for CREATE AI INDEX); for SEARCH() keyword lookups (use bigquery-optimization); or for finding datasets and tables.

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-search/SKILL.md`

## bigquery-troubleshooting

Provides diagnostic workflows and step-by-step root-cause analysis procedures for actively broken, failing, or slow BigQuery jobs, 403 Access Denied, PERMISSION_DENIED, or 401 UNAUTHENTICATED errors (IAM, authorized objects, column/row security, organization policy, VPC Service Controls, CMEK), execution graph and query plan stage bottlenecks, system performance issues, or unexpectedly expensive workloads. Use when interpreting symptoms, isolating bottlenecks, diagnosing permission failures or verifying pre-flight access, diagnosing cost spikes (on-demand query spend, capacity slot autoscaling, storage growth), execution graph stages or substep variables, identifying root causes, and determining remediation steps. Don't use for writing or optimizing SQL, proactive capacity planning, or storage layout design (use bigquery-optimization), or when the user already knows which telemetry they want and just needs the query (use bigquery-observability).

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-troubleshooting/SKILL.md`

## bigquery-udfs

Creates, deploys, and troubleshoots BigQuery User-Defined Functions (UDFs) and Remote Functions across SQL, JavaScript, Python, and Cloud Run endpoints. Use when writing custom scalar or aggregate functions in BigQuery, installing PyPI packages or Cloud Storage libraries in a Python or JavaScript UDF, or calling Google Cloud and external APIs from a Python UDF (WITH CONNECTION) or Remote Function. Don't use for standard BigQuery table/dataset CRUD (use bigquery-basics), DataFrames client workflows (use bigquery-bigframes), or BigQuery ML models (use bigquery-ai-ml).

`/data/data/com.termux/files/home/.config/opencode/skills/bigquery-udfs/SKILL.md`

## bigtable-basics

Assists in provisioning instances/tables, designing performant schemas, querying data, and analyzing workload access patterns in Bigtable. Use when designing Bigtable row keys, configuring column families, writing SQL queries or client library code (Java, Go, Python) for Bigtable, diagnosing performance, latency, or hotspotting issues, analyzing Data API access patterns (`query_type` metrics, sparse reads, reverse scans, read efficiency), or qualifying workloads for the in-memory tier or Data Boost. Also use when provisioning Bigtable clusters using gcloud or cbt CLIs. Don't use for generic Cloud SQL administration.

`/data/data/com.termux/files/home/.config/opencode/skills/bigtable-basics/SKILL.md`

## blueprint

Turn a one-line objective into a step-by-step construction plan for multi-session, multi-agent engineering projects: one-PR-sized steps with self-contained context briefs, dependency graph with parallel-step detection, adversarial review gate, and plan mutation protocol. Use when planning a large feature, refactor, or roadmap that spans multiple PRs or sessions; not for single-PR tasks or when the user says \"just do it\".

`/data/data/com.termux/files/home/.config/opencode/skills/blueprint/SKILL.md`

## browser-testing-with-devtools

Tests in real browsers via Chrome DevTools MCP. Use when building or debugging anything that runs in a browser. Use when you need to inspect the DOM, capture console errors, analyze network requests, profile performance, or verify visual output with real runtime data. Requires the chrome-devtools MCP server to be configured.

`/data/data/com.termux/files/home/.config/opencode/skills/browser-testing-with-devtools/SKILL.md`

## bug-bounty

Guide a bug bounty task from recon and HackerOne scope through research, vulnerability testing, finding validation, and reporting. Use for subdomain and asset discovery, fingerprinting, disclosed report research, threat modeling, source code audit, web and API bugs (IDOR, SSRF, XSS, SQLi, OAuth, request smuggling), LLM and AI security testing, bug chaining, proof-of-concept validation, CVSS, or preparing a submission. For local tool and wordlist paths, use bb-local-toolkit. 中文触发词：漏洞赏金、安全测试、渗透测试、漏洞挖掘、信息收集、子域名枚举、XSS测试、SQL注入、SSRF、安全审计、漏洞报告

`/data/data/com.termux/files/home/.config/opencode/skills/bug-bounty/SKILL.md`

## bugcrowd-reporting

Bugcrowd-specific reporting tactics complementing report-writing: VRT category search-and-fallback strategy when no exact match exists, manual severity override when VRT defaults underrate impact, severity-request paragraph as first body section, OOS-clause rebuttal templates (rate limiting on auth-flow endpoints, debug-info framing, user-enumeration with sensitive PII, theoretical-issue counter), chained-finding cross-reference patterns, target selection for QA-vs-prod programs, researcher-side hygiene (Bugcrowdninja email alias, account state restoration, friendly-tester posture). Use when filing a Bugcrowd submission, when VRT default seems wrong, when triager closes as OOS or downgrades severity, when chaining linked submissions, or when scope distinguishes production from QA. Pairs with report-writing and triage-validation.

`/data/data/com.termux/files/home/.config/opencode/skills/bugcrowd-reporting/SKILL.md`

## bun-runtime

Bun as runtime, package manager, bundler, and test runner. When to choose Bun vs Node, migration notes, and Vercel support.

`/data/data/com.termux/files/home/.config/opencode/skills/bun-runtime/SKILL.md`

## change-impact

Perform evidence-backed impact analysis before changing code, data, interfaces, or governance documents, then compare the planned impact with the actual diff after implementation. Covers call paths, data and schema, API contracts, tests, documentation, ADRs, deployment, migration, and rollback. Use for cross-module or high-risk changes, database migrations, authentication, public interfaces, blast-radius questions, pre-change checks, and post-implementation alignment.

`/data/data/com.termux/files/home/.config/opencode/skills/change-impact/SKILL.md`

## chief-of-staff

Delegate the work to fresh subagents and remember what it taught you in a dated wiki, so the next session picks up the thread.

`/data/data/com.termux/files/home/.config/opencode/skills/chief-of-staff/SKILL.md`

## chisle-audit

One-shot efficiency audit of a file, diff, or whole repo across BOTH axes at once: over-engineered code (reinvented stdlib, needless abstractions, speculative config) AND bloated prose (verbose comments, padded docstrings, redundant doc sections). Neither a pure code-minimizer nor a pure prose compressor does both in one pass. That's the point. Ranked report, biggest saving first; changes nothing. Use when the user says "chisle audit", "/chisle-audit", "audit this for bloat", "what can I cut", "review this PR for over-engineering and verbosity".

`/data/data/com.termux/files/home/.config/opencode/skills/chisle-audit/SKILL.md`

## chisle-help

Quick-reference card for Chisle commands. One-shot display, not a persistent mode. Use when the user says "chisle help", "how do I use chisle", "what chisle commands", or invokes /chisle-help.

`/data/data/com.termux/files/home/.config/opencode/skills/chisle-help/SKILL.md`

## chisle-review

Review a diff or file through the Chisle lens: flag over-engineering, speculative abstractions, reinvented stdlib, and verbose code that a lazier approach would shrink. One finding per line, no praise. Use when the user says "chisle review", "review this for bloat", or invokes /chisle-review.

`/data/data/com.termux/files/home/.config/opencode/skills/chisle-review/SKILL.md`

## chisle

Maximum-efficiency dev mode: terse zero-fluff prose + YAGNI/ladder-first code. Use when user says "chisle mode", "activate chisle", "chislify", "be efficient", "be minimal", "no fluff", "yagni", or invokes /chisle. Also load it when a task benefits from terse output or minimal, YAGNI-first code changes. Deactivate: "stop chisle" / "normal mode".

`/data/data/com.termux/files/home/.config/opencode/skills/chisle/SKILL.md`

## churn-prevention

When the user wants to reduce churn, or asks why customers cancel, whether to offer a discount or pause: cancellation flows, exit surveys, save offers, dunning and failed-payment recovery. For win-back emails, see emails. For in-app upgrade screens, see paywalls.

`/data/data/com.termux/files/home/.config/opencode/skills/churn-prevention/SKILL.md`

## ci-cd-and-automation

Automates CI/CD pipeline setup. Use when setting up or modifying build and deployment pipelines. Use when you need to automate quality gates, configure test runners in CI, or establish deployment strategies.

`/data/data/com.termux/files/home/.config/opencode/skills/ci-cd-and-automation/SKILL.md`

## claude-handoff

Hand the current conversation off to a fresh background agent that picks up the work immediately.

`/data/data/com.termux/files/home/.config/opencode/skills/claude-handoff/SKILL.md`

## click-path-audit

Trace every user-facing button/touchpoint through its full state change sequence to find bugs where functions individually work but cancel each other out, produce wrong final state, or leave the UI in an inconsistent state. Use when: systematic debugging found no bugs but users report broken buttons, or after any major refactor touching shared state stores.

`/data/data/com.termux/files/home/.config/opencode/skills/click-path-audit/SKILL.md`

## clickhouse-io

ClickHouse database patterns, query optimization, analytics, and data engineering best practices for high-performance analytical workloads. Use when writing ClickHouse schemas or queries, or when an analytical query is too slow.

`/data/data/com.termux/files/home/.config/opencode/skills/clickhouse-io/SKILL.md`

## cloud-armor-crs-rule-upgrader

Upgrades Google Cloud Armor security policies from OWASP CRS 3.0 and 3.3 to OWASP CRS 4.22. Preserves signature opt-in and opt-out lists, translates evaluatePreconfiguredExpr to native evaluatePreconfiguredWaf dictionary parameters, remaps signature IDs to v042200, drops retired signature IDs, and updates structured preconfiguredWafConfig fine-tuning exclusions. Evaluates operational risk (High Breaking Change, Medium Attention Required, Low Clean Upgrade) including Method Enforcement breaking changes (PUT/PATCH/DELETE blocking) and sensitivity coverage expansions. Supports both in-place rule upgrades and smooth preview mode deployments with priority spacing and a 200-rule quota guardrail. Use when a user or agent needs to audit, upgrade, or transition Cloud Armor WAF rules to CRS 4.22. Don't use for non-WAF Cloud Armor rules (IP rate-limiting, geo-blocking, reCAPTCHA) or AWS/Azure WAF migrations.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-armor-crs-rule-upgrader/SKILL.md`

## cloud-build-basics

Teaches the fundamentals of Cloud Build on Google Cloud. Covers core concepts, API enablement, console navigation to the Build History page, and the end-to-end workflow for creating and manually running a basic build trigger. Do not use for managing private pools or complex pipeline architectures.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-build-basics/SKILL.md`

## cloud-databases-onboarding

Guides users through discovering their database requirements, recommends a Google Cloud database based on a recommendation matrix, and assists in database creation. Use when a user asks 'What database service should I use?', 'Help me pick a database', or when a user wants to create a new database on Google Cloud. Don't use for general Google Cloud maintenance, managing existing databases, or database migrations.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-databases-onboarding/SKILL.md`

## cloud-iam-deep

Cloud IAM red-team attack chain across AWS, Azure, GCP — focused on EXTERNAL exploitation paths and post-credential-discovery privilege analysis. Covers IAM enumeration (aws iam, az role, gcloud iam), STS/AssumeRole chaining, Azure Managed Identity abuse (via SSRF/leak), GCP service account JSON abuse, IMDSv1/v2 attacks via SSRF, K8s ServiceAccount token privilege analysis once held (token discovery / cluster exposure is owned by hunt-k8s), role-trust-policy confused-deputy, cross-account assume-role enumeration, IAM privilege escalation patterns (24+ AWS, 8+ Azure, 6+ GCP), and AWS Cognito Identity Pool unauthenticated-role attack chain (GetId → GetCredentialsForIdentity → IAM role abuse). Built for the case where recon yields a credential (key, JSON, token) and you need to know what it grants and how to escalate. Use when an AWS key / Azure secret / GCP service account JSON / K8s SA token surfaces from a code repo, JS bundle, APK, breach corpus, or SSRF chain.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-iam-deep/SKILL.md`

## cloud-logging-configuration-basics

Configure single-project Cloud Logging on Google Cloud: regional log buckets, log sinks, log views, restricting or hiding sensitive logs in the default view (_Default) filter, IAM permissions for views (Logs View Accessor, IAM conditions), logs-based metrics, log exclusions, and sampling. Don't use for cross-project logging or multi-project setups.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-logging-configuration-basics/SKILL.md`

## cloud-logging-cross-project-configuration

Configure and troubleshoot Google Cloud cross-project centralized logging and read-time aggregation. Use when: - Setting up log routing from multiple projects/folders/organizations to a central log bucket. - Creating cross-project log sinks and configuring central log buckets. - Troubleshooting cross-project routing. Don't use for single-project basic configurations.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-logging-cross-project-configuration/SKILL.md`

## cloud-logging-finops

Audits Cloud Logging costs for a Google Cloud project: the charges for log entries written to log buckets, the services, log streams and severities that drive them, and the log sinks that route them. Reconciles Cloud Billing export costs with Cloud Monitoring volume metrics, and generates a FinOps report with charts and copy-paste exclusion filters. Use when auditing Cloud Logging spend, finding logging waste, identifying top logging contributors, generating log cost reduction reports, or creating log sink exclusion filters. Don't use for querying log entries (use cloud-logging-query-generation), configuring Cloud Monitoring alerts, or querying metrics/traces.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-logging-finops/SKILL.md`

## cloud-logging-query-generation

Generates Logging Query Language (LQL) queries for Cloud Logging on Google Cloud from natural language. Use this skill when you need to query log data or when you are debugging issues. You can filter log data by Google Cloud service. Don't use this skill to query other databases, such as SQL or Cloud Spanner.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-logging-query-generation/SKILL.md`

## cloud-monitoring-alert-configuration

Configures Cloud Monitoring alerting policies using Terraform and PromQL across Cloud Run, Google Kubernetes Engine (GKE), Compute Engine, AI Hypercomputer reservations, Vertex AI Agent Engine, and generic Google Cloud resources. Use when creating, reviewing, migrating, or deduplicating Terraform alerting policies for latency, traffic, error rates, saturation, host or reservation maintenance, GPU XID insights, or AI agent telemetry. Don't use for standalone PromQL query authoring without alerting, log querying, or billing cost audits.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-monitoring-alert-configuration/SKILL.md`

## cloud-monitoring-chart-generation

Generates Cloud Monitoring Server-Driven UI (SDUI) Widget and XyChart Protocol Buffer textprotos on Google Cloud from resolved PromQL or ListTimeSeries queries. Use when: - Generating valid google.monitoring.dashboard.v1.Widget textprotos, containing PrometheusQuery or TimeSeriesFilter datasets, for use with the Cloud Monitoring Dashboards API, gcloud CLI, or declarative dashboard definitions. - Synthesizing Server-Driven UI (SDUI) widget titles, axis labels, and plot types for Prometheus or ListTimeSeries queries. Don't use for: - Metric discovery or PromQL query generation. For those tasks, use the cloud-monitoring-metric-selection or cloud-monitoring-promql-query skills.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-monitoring-chart-generation/SKILL.md`

## cloud-monitoring-list-time-series-request

Generates valid Cloud Monitoring ListTimeSeries requests and aggregation specifications from metric descriptors and resource parameters. Use when asked to create, generate, format, or build ListTimeSeries requests, JSON payloads, filter expressions, or aligner/reducer aggregations for Cloud Monitoring metrics and charts. Don't use for metric discovery or metric selection.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-monitoring-list-time-series-request/SKILL.md`

## cloud-monitoring-metric-anomaly

Detects anomalies such as spikes, dips, level shifts, and drifts in a metric time series, fetched from Cloud Monitoring or provided by the user as a file, with the TimesFM forecasting model, and reports each anomaly's start time, end time, and deviation from the expected range. Use when asked to detect metric anomalies or to check whether a metric behaved unusually. Don't use for log anomalies, agent trajectory anomalies, metric discovery, PromQL query generation, alerting setup, or root-cause analysis.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-monitoring-metric-anomaly/SKILL.md`

## cloud-monitoring-metric-selection

Retrieve, query, and identify relevant Cloud Monitoring metric descriptors on Google Cloud for a service or resource (such as Compute Engine, Spanner, BigQuery, Cloud Run, Cloud SQL, Pub/Sub, Cloud Storage, etc.). Use when asked to find, list, search, or discover GCP metric types, names, kind/value schemas, or descriptors.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-monitoring-metric-selection/SKILL.md`

## cloud-monitoring-notification-channels-configuration

Generates Terraform HCL configurations for Cloud Monitoring notification channels (`google_monitoring_notification_channel`) and adds notification channels to alerting policies (`google_monitoring_alert_policy`) in Google Cloud projects. Use when creating or configuring email, SMS, Slack, PagerDuty, Pub/Sub, or webhook notification channels, verifying Pub/Sub topic compatibility (including cross-project topics, message storage policies, and in-transit enforcement) and publishing permissions for the Cloud Monitoring Service Agent, or adding notification channels to existing alert policies. Don't use for authoring or editing alerting policy conditions, selecting metric descriptors, or writing PromQL or Monitoring Filter queries.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-monitoring-notification-channels-configuration/SKILL.md`

## cloud-monitoring-promql-query

Generates valid PromQL queries from Cloud Monitoring metric descriptors and resource parameters. Use when asked to create, generate, write, or format PromQL queries, PromQL strings, or PromQL aggregations for Cloud Monitoring metrics and resources. Don't use for raw metric discovery or metric selection.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-monitoring-promql-query/SKILL.md`

## cloud-network-insights

Guides and automates setup, onboarding, synthetic monitoring operations, and cleanup for Cloud Network Insights in Google Cloud and Broadcom AppNeta. Use when enabling Cloud Network Insights, deploying or troubleshooting Monitoring Points across cloud and on-premises environments, configuring Network or Web monitoring policies and AppNeta alarm rules, configuring alert policies, querying path alarms and performance metrics, verifying synthetic path reachability, removing specific or all Monitoring Points, monitoring policies, and their hosts, or turning Cloud Network Insights off (only after warning the user and getting an explicit yes). Don't use for generic network observability, VPC Flow Logs, Cloud NAT, or VPC firewall debugging.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-network-insights/SKILL.md`

## cloud-operator-admin-setup

Sets up and manages the organization-wide settings of the Google Cloud operator agent ("Gemini for Google Cloud operations" in the console): turning it on or off for the organization, its settings, and user access. Use when an organization administrator wants to set it up for the whole organization or change it, or when Google Cloud operator is turned off for the organization or the user has no access there. Don't use when someone asks to set up Google Cloud operator or their operator agent for themselves, even in a named organization (use `cloud-operator-setup`).

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-operator-admin-setup/SKILL.md`

## cloud-operator-setup

Sets up the user's personal operator agent in a Google Cloud organization via the `google-cloud-operator` MCP server: finds the organization, checks or creates the agent, saves the organization (and the project, if any), and offers to share the user's existing Google Cloud operating context with the operator agent's memory. Use when the user runs this skill, asks to set up Google Cloud operator or their operator agent (also in a named organization, but not for the whole organization as its administrator), asks to create their agent, or chooses setup when the cloud-operator skill asks. Don't use for ordinary Google Cloud requests or installing gcloud.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-operator-setup/SKILL.md`

## cloud-operator-share-context

Shares Google Cloud operating context the user or their team already have — environments, projects, services and regions, product preferences, best practices, architecture guidance, runbooks — found in agent instruction files, local memory, skills and workflows, and the repository's Google Cloud docs, with the operator agent's memory after the user reviews the list. Use when the user runs this skill, accepts the cloud-operator or cloud-operator-setup skill's offer to share their existing Google Cloud context, or asks to share, import or save that context or a Google Cloud fact for the operator agent. Don't use for ordinary Google Cloud requests, which go to the cloud-operator skill.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-operator-share-context/SKILL.md`

## cloud-operator

Google Cloud assistant and operator via the `google-cloud-operator` MCP server. Use for any Google Cloud request: how-to, resources, Terraform/Kubernetes/Helm, rollouts, incidents, costs. Invoke it before answering a Google Cloud question from your own knowledge or documentation search, and before proposing an architecture or backend, even when no cloud is named. Invoke it before reading or editing local *.tf or Kubernetes YAML. Don't use for non-Google Cloud tasks or local machine setup like installing gcloud and setting up Google Cloud.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-operator/SKILL.md`

## cloud-run-alert-configuration

Configures best-practice, high-signal alerting policies for Cloud Run resources on Google Cloud (services, jobs, and worker pools) based on seasoned SRE practices. Use when analyzing, recommending, writing, or deploying Terraform PromQL alerting policies to monitor Cloud Run error rates (4xx/5xx), request latency, container instance saturation (warning/critical), container CPU/memory utilization and allocation, billable instance time, job execution status, and worker pool queue backlog. Don't use for GKE workloads (use gke-alert-configuration) or Compute Engine VMs.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-run-alert-configuration/SKILL.md`

## cloud-run-basics

Deploys and manages Cloud Run services, jobs, worker pools, and instances. Use when deploying HTTP apps or functions (services), running batch or scheduled tasks (jobs), running continuous pull-based workers (worker pools), or launching standalone containers (instances). Don't use for Cloud Run alerting policies (use cloud-run-alert-configuration), Google Kubernetes Engine (GKE) clusters (use gke-basics), or Compute Engine VMs.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-run-basics/SKILL.md`

## cloud-sql-basics

This file generates or explains Cloud SQL resources. Use this file when the user asks to create a Cloud SQL instance or database for MySQL, PostgreSQL, or SQL Server. Cloud SQL manages third-party MySQL, PostgreSQL, and SQL Server instances as resources in Cloud SQL. For example, when Cloud SQL creates an open-source MySQL instance, the resulting resource is a Cloud SQL for MySQL instance that Google Cloud manages. Cloud SQL handles backups, high availability, and secure connectivity for relational database workloads.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-sql-basics/SKILL.md`

## cloud-trace-querying

Query Cloud Trace spans, filter by latency thresholds or error status, correlate distributed traces with Cloud Logging, and diagnose latency bottlenecks across Google Cloud services. Use when investigating slow requests, analyzing trace hierarchies, or resolving latency regressions. Do NOT use for querying non-GCP telemetry or database query optimization outside Cloud Trace.

`/data/data/com.termux/files/home/.config/opencode/skills/cloud-trace-querying/SKILL.md`

## co-marketing

When the user wants co-marketing partners or joint campaigns, or asks whether a partner fits, a size mismatch matters, or how to split work and leads: integration partners, cross-promotion, co-branded content, joint webinars. For referral programs, see referrals. For launch partnerships, see launch. For running the event, see events.

`/data/data/com.termux/files/home/.config/opencode/skills/co-marketing/SKILL.md`

## code-review-and-quality

Conducts multi-axis code review. Use before merging any change. Use when reviewing code written by yourself, another agent, or a human. Use when you need to assess code quality across multiple dimensions before it enters the main branch. Use when asked to review a diff or a pull request, even when the diff is pasted inline and the review looks quick to do from reading it.

`/data/data/com.termux/files/home/.config/opencode/skills/code-review-and-quality/SKILL.md`

## code-review

Review the changes since a fixed point (commit, branch, tag, or merge-base) along two axes: Standards (does the code follow this repo's documented coding standards?) and Spec (does the code match what the originating issue/spec asked for?). Runs both reviews in parallel sub-agents and reports them side by side. Use when the user wants to review a branch, a PR, work-in-progress changes, or asks to \"review since X\".

`/data/data/com.termux/files/home/.config/opencode/skills/code-review/SKILL.md`

## code-simplification

Simplifies code for clarity. Use when refactoring code for clarity without changing behavior. Use when code works but is harder to read, maintain, or extend than it should be. Use when reviewing code that has accumulated unnecessary complexity. Use when asked to simplify, clean up, or reduce the nesting of a function or module that already works, even when the code is pasted inline and nothing else needs to change.

`/data/data/com.termux/files/home/.config/opencode/skills/code-simplification/SKILL.md`

## code-tour

Create CodeTour `.tour` files — persona-targeted, step-by-step walkthroughs with real file and line anchors. Use for onboarding tours, architecture walkthroughs, PR tours, RCA tours, and structured "explain how this works" requests. Use when the user asks for a code tour, onboarding walkthrough, PR tour, or an explanation of how a subsystem works.

`/data/data/com.termux/files/home/.config/opencode/skills/code-tour/SKILL.md`

## codebase-design

Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find deepening opportunities, decide where a seam goes, make code more testable or AI-navigable, or when another skill needs the deep-module vocabulary.

`/data/data/com.termux/files/home/.config/opencode/skills/codebase-design/SKILL.md`

## codebase-onboarding

Analyze an unfamiliar codebase and generate a structured onboarding guide with architecture map, key entry points, conventions, and a starter CLAUDE.md. Use when joining a new project or setting up Claude Code for the first time in a repo.

`/data/data/com.termux/files/home/.config/opencode/skills/codebase-onboarding/SKILL.md`

## coding-standards

Baseline cross-project coding conventions for naming, readability, immutability, and code-quality review. Use detailed frontend or backend skills for framework-specific patterns. Use when reviewing code quality or naming with no framework-specific skill that applies.

`/data/data/com.termux/files/home/.config/opencode/skills/coding-standards/SKILL.md`

## cold-email

When the user wants to write or run B2B cold outbound, or asks whether an opener, reason to reach out, or email works or why nobody replies: cold emails, follow-ups, sending domains, deliverability, LinkedIn, cadences. Send from secondary domains, verify lists first, turn off open tracking, stop every channel when a prospect replies. No AI tells like 'it's not X, it's Y'. For the list, see prospecting. For lifecycle email, see emails. For call scripts, see sales-enablement.

`/data/data/com.termux/files/home/.config/opencode/skills/cold-email/SKILL.md`

## community-marketing

When the user wants to build or grow an online community, or asks whether a community is worth it, where to host it, or why members stay quiet: Discord, Slack, forums, participation, community-led growth, advocates. For referral programs, see referrals. For creator partnerships, see influencer-marketing.

`/data/data/com.termux/files/home/.config/opencode/skills/community-marketing/SKILL.md`

## competitor-profiling

When the user wants to research competitors into dated profiles, or asks what a rival charges, claims, or is doing, or whether a conclusion about them is fair: positioning, pricing, features, reviews, SEO, observed facts kept apart from inference. For comparison pages, see competitors. For battle cards, see sales-enablement. For accounts you sell to, see prospecting. For how a competitor grew, see reverse-engineer-marketing.

`/data/data/com.termux/files/home/.config/opencode/skills/competitor-profiling/SKILL.md`

## competitors

When the user wants to create or audit comparison and alternative pages ('X vs Y', 'X alternative', 'best X alternatives'), or asks what a public page may say about a competitor: page formats, fair claims, and outdated pages. For researching competitors, see competitor-profiling. For internal battle cards, see sales-enablement.

`/data/data/com.termux/files/home/.config/opencode/skills/competitors/SKILL.md`

## compose-multiplatform-patterns

Compose Multiplatform and Jetpack Compose patterns for KMP projects — state management, navigation, theming, performance, and platform-specific UI. Use when building Compose or Jetpack Compose UI, state, navigation, or theming in a KMP project.

`/data/data/com.termux/files/home/.config/opencode/skills/compose-multiplatform-patterns/SKILL.md`

## compute-future-reservations

Evaluates future GPU and TPU reservation feasibility and calendar-mode booking options in Google Compute Engine (GCE). Use when planning future AI/ML training runs, checking reservation availability windows, verifying accelerator cluster topologies, or assessing future capacity lead times. Don't use for active on-demand reservations (use compute-on-demand-reservations), immediate Spot capacity queries (use compute-spot-capacity-advice), or Standard Future Reservations (--reservation-mode=DEFAULT).

`/data/data/com.termux/files/home/.config/opencode/skills/compute-future-reservations/SKILL.md`

## compute-host-events-troubleshooting

Investigates, diagnoses, and mitigates Google Compute Engine virtual machine (VM) host events, including planned infrastructure maintenance (migrateOnHostMaintenance, terminateOnHostMaintenance), physical host hardware errors (hostError), guest OS terminations (guestTerminate), and Spot or Preemptible VM preemptions (compute.instances.preempted) using shutdown-script metadata. Use ONLY when an existing Compute Engine VM unexpectedly reboots, stops, crashes, is preempted, or becomes unresponsive due to physical host maintenance, hardware errors, or Local SSD recovery. DO NOT read or use for creating new standalone VMs, Managed Instance Group (MIG) autoscaler scale-out or scale-in failures, Google Kubernetes Engine (GKE) clusters, application OOM debugging, or VPC firewall issues.

`/data/data/com.termux/files/home/.config/opencode/skills/compute-host-events-troubleshooting/SKILL.md`

## compute-log-troubleshooting

Diagnoses, filters, and resolves in-guest Google Compute Engine virtual machine (VM) OS, boot, agent, storage, and service authorization issues using Cloud Logging, Serial Console output, Cloud Monitoring, gcloud CLI, and MCP tools. Use only when analyzing Compute Engine VM system or application logs, investigating Out-of-Memory (OOM) process kills, full-disk (ENOSPC) or filesystem resize failures, startup-script or systemd unit errors, Ops Agent ingestion failures, or VM service account and OAuth access scope 403 errors. Don't use for creating new VMs (compute-vm-creation), physical host hardware errors (hostError), host maintenance policies or windows, Local SSD recovery timeouts, or Spot preemptions (compute-host-events-troubleshooting), MIG autoscaling (compute-mig-autoscaling-troubleshooting), GKE clusters or Pods, or multi-hop VPC packet-drop and NAT diagnostics (google-cloud-networking-observability).

`/data/data/com.termux/files/home/.config/opencode/skills/compute-log-troubleshooting/SKILL.md`

## compute-mig-autoscaling-troubleshooting

Diagnoses and resolves Google Compute Engine Managed Instance Group (MIG) autoscaling failures, scale-out blocks, and scale-in stalls. Use ONLY when a Compute Engine MIG fails to add or remove VM instances during load changes, hits quota or zonal stockout limits, reaches maxNumReplicas (CAPPED_AT_MAX_NUM_REPLICAS), conflicts with HTTP(S) load balancer maxRate settings, fails to scale in to zero instances, or fails to read Cloud Monitoring scaling metrics. DO NOT read or use for Google Kubernetes Engine (GKE) Horizontal Pod Autoscaler (HPA), GKE Cluster Autoscaler, standalone single-VM creation, or single-VM host maintenance reboots.

`/data/data/com.termux/files/home/.config/opencode/skills/compute-mig-autoscaling-troubleshooting/SKILL.md`

## compute-mig-healthcheck-troubleshooting

Diagnoses and resolves Google Compute Engine Managed Instance Group (MIG) health check failures, autohealing recreate loops, probe timeouts, slow-boot initial delay terminations, and unhealthy instance states (UNHEALTHY, TIMEOUT, UNKNOWN). Use ONLY when Compute Engine MIG VMs are repeatedly recreated by autohealing, report failing detailedHealthState values, fail HTTP/HTTPS/HTTP2/TCP/SSL/gRPC health checks shared with or separate from Load Balancer Backend Services, or drop Google health check probe CIDR ranges at VPC firewall rules. DO NOT read or use for Google Kubernetes Engine (GKE) Pod liveness/readiness/startup probes, MIG autoscaler replica, quota, or zonal capacity limits without health check failures (use compute-mig-autoscaling-troubleshooting or compute-resource-availability-troubleshooting), or standalone single-VM host maintenance reboots (use compute-host-events-troubleshooting).

`/data/data/com.termux/files/home/.config/opencode/skills/compute-mig-healthcheck-troubleshooting/SKILL.md`

## compute-on-demand-reservations

Inspects, verifies, and manages Google Compute Engine (GCE) On-Demand reservations and analyzes consumed versus available reserved capacity. Use when checking active reservation capacity, determining whether reserved VMs are available or exhausted, verifying reservation targeting (automatic versus specific reservation), or sharing reservations across projects. Don't use for Spot capacity advice (use gcloud compute advice capacity --provisioning-model=SPOT) or future calendar bookings (use compute-future-reservations).

`/data/data/com.termux/files/home/.config/opencode/skills/compute-on-demand-reservations/SKILL.md`

## compute-resource-availability-troubleshooting

Diagnoses, mitigates, and prevents Google Compute Engine resource availability and capacity stockout errors (ZONE_RESOURCE_POOL_EXHAUSTED, ZONE_RESOURCE_POOL_EXHAUSTED_WITH_DETAILS, and machine type or accelerator unavailable in zone). Use ONLY when VM creation, Managed Instance Group (MIG) scale-out, or stopped instance startup fails due to regional or zonal hardware capacity exhaustion for GPUs, TPUs, or specific CPU shapes. DO NOT read or use for IAM permission errors, project quota limit increases without stockouts, general greenfield VM creation, or unexpected host reboots on already-running VMs.

`/data/data/com.termux/files/home/.config/opencode/skills/compute-resource-availability-troubleshooting/SKILL.md`

## compute-spot-capacity-advice

Evaluates Google Compute Engine (GCE) Spot VM capacity obtainability, placement likelihood, and machine family or regional flexibility. Use when planning batch workloads, finding available Spot CPU or GPU capacity, assessing stockout risks, or optimizing instance distribution across zones. Don't use for TPU availability, on-demand reservation capacity (use compute-on-demand-reservations), or future GPU/TPU calendar bookings (use compute-future-reservations).

`/data/data/com.termux/files/home/.config/opencode/skills/compute-spot-capacity-advice/SKILL.md`

## compute-vm-creation

Guides the planning, configuration, and provisioning of standalone Google Compute Engine virtual machines (VMs) and bare metal (-metal) instances using gcloud CLI commands or direct MCP tool execution. Use ONLY when the user wants to create, configure, or provision a new standalone Compute Engine VM or bare metal instance from conversational intents (hardware sizing, region selection, OS image, networking, security defaults). DO NOT read or use for Google Kubernetes Engine (GKE) Autopilot or Standard clusters, Kubernetes node pools or Pods, container orchestration, managing existing VMs, Managed Instance Groups (MIGs), or Instance Templates.

`/data/data/com.termux/files/home/.config/opencode/skills/compute-vm-creation/SKILL.md`

## constraint-driven-development

Establishes a project's quality bar as a written contract and stops agents quietly lowering it. Interviews the user on which dimensions matter, supplies sane default thresholds when they have no number in mind, records everything in CONSTRAINTS.md, and watches the diff for a weakened bar — new @ts-ignore or eslint-disable suppressions, skipped or deleted tests, assertions stripped out, unimplemented stubs, thresholds edited down. Use when no quality bar is written down, when the user says "set up constraints" or "define our standards", when the user wants dimensions they care about — accessibility, web performance, coverage — set up as enforced constraints, when an agent keeps silencing checks or skipping tests to get to green, when you need a coverage or performance threshold and don't know what number to pick, or when an agent writes more code than anyone will read.

`/data/data/com.termux/files/home/.config/opencode/skills/constraint-driven-development/SKILL.md`

## content-engine

Create platform-native content systems for X, LinkedIn, TikTok, YouTube, newsletters, and repurposed multi-platform campaigns. Use when the user wants social posts, threads, scripts, content calendars, or one source asset adapted cleanly across platforms.

`/data/data/com.termux/files/home/.config/opencode/skills/content-engine/SKILL.md`

## content-hash-cache-pattern

Cache expensive file processing results using SHA-256 content hashes — path-independent, auto-invalidating, with service layer separation. Use when repeated file processing is slow and results should be cached and invalidated by content rather than path.

`/data/data/com.termux/files/home/.config/opencode/skills/content-hash-cache-pattern/SKILL.md`

## content-strategy

When the user wants to plan content, or asks which topic or piece to prioritize, what to write about, or why posts bring no customers: topic clusters, editorial calendars, roadmaps tied to customers and search. For writing pieces, see copywriting. For SEO audits, see seo-audit. For social content, see social.

`/data/data/com.termux/files/home/.config/opencode/skills/content-strategy/SKILL.md`

## context-and-decisions

Govern stable domain context with a narrowly scoped CONTEXT.md when needed, and route hard-to-reverse decisions to ECC's existing architecture-decision-records skill. Use when domain terms require repeated explanation, one term has multiple meanings, unclear language causes module-boundary mistakes, or domain semantics must remain separate from architecture decisions.

`/data/data/com.termux/files/home/.config/opencode/skills/context-and-decisions/SKILL.md`

## context-engineering

Optimizes agent context setup. Use when starting a new session, when agent output quality degrades, when switching between tasks, or when you need to configure rules files and context for a project.

`/data/data/com.termux/files/home/.config/opencode/skills/context-engineering/SKILL.md`

## contract-first

Coordinate frontend/backend or service-to-service work through one authoritative machine-checkable contract (OpenAPI, AsyncAPI, Protocol Buffers, or JSON Schema), with generated consumer types and contract-verified integration. Use when parallel consumer and provider work must evolve an API or event schema without field drift, mock/production shape mismatch, or one side silently redefining the interface.

`/data/data/com.termux/files/home/.config/opencode/skills/contract-first/SKILL.md`

## conventional-commit-review

Reviews staged changes and drafts a Conventional Commits-compliant commit message with the right type, scope, and length. Use before committing, or when the user asks to write, fix, or review a commit message.

`/data/data/com.termux/files/home/.config/opencode/skills/conventional-commit-review/SKILL.md`

## conversion-tracking

When the user wants to set up, audit, or fix conversion tracking to Google Ads, Meta, GA4, LinkedIn, and TikTok, or asks why conversions are missing or doubled: GTM, pixels, CAPI, Enhanced Conversions, offline imports. Fire on confirmed success, not the submit click; verify a test conversion arrives; diagnose before changing; offer free paths and disclose partner tools. For tracking plans, see analytics. For attribution, see attribution. For bidding, see ads.

`/data/data/com.termux/files/home/.config/opencode/skills/conversion-tracking/SKILL.md`

## copy-editing

When the user wants to edit, tighten, proofread, or refresh existing copy, or asks whether to keep, cut, or change a line in it, without rewriting from scratch. Every edit removes AI tells: 'it's not X, it's Y' reveals, 'no X, no Y, no Z' lists, and sentences that trail into extra comma clauses. A request to fix one line gets a point edit to that line only. For new copy, see copywriting.

`/data/data/com.termux/files/home/.config/opencode/skills/copy-editing/SKILL.md`

## copywriting

When the user wants to write or rewrite page copy (homepage, landing, pricing, feature), or asks which headline, promise, or message to lead with. Diagnoses the input first (blank brief, real voice, or point edit) and changes only what it calls for. Claims must be supportable; a declined claim names the evidence that would unlock it. No AI tells like 'it's not X, it's Y' or 'no X, no Y, no Z'. For editing, see copy-editing. For emails, see emails. For the offer, see offers.

`/data/data/com.termux/files/home/.config/opencode/skills/copywriting/SKILL.md`

## cost-aware-llm-pipeline

Cost optimization patterns for LLM API usage — model routing by task complexity, budget tracking, retry logic, and prompt caching. Use when LLM spend needs to come down, or when routing tasks across model tiers and budgets.

`/data/data/com.termux/files/home/.config/opencode/skills/cost-aware-llm-pipeline/SKILL.md`

## cpp-coding-standards

C++ coding standards based on the C++ Core Guidelines (isocpp.github.io). Use when writing, reviewing, or refactoring C++ code to enforce modern, safe, and idiomatic practices.

`/data/data/com.termux/files/home/.config/opencode/skills/cpp-coding-standards/SKILL.md`

## cpp-testing

Use only when writing/updating/fixing C++ tests, configuring GoogleTest/CTest, diagnosing failing or flaky tests, or adding coverage/sanitizers.

`/data/data/com.termux/files/home/.config/opencode/skills/cpp-testing/SKILL.md`

## cro

When the user wants more conversions from a page or form, or asks why a page isn't converting, what to change first, or whether to add or remove a field or element: landing and pricing pages, lead forms, or a URL shared for feedback. For signup flows, see signup. For activation, see onboarding. For popups, see popups. For running the test, see ab-testing.

`/data/data/com.termux/files/home/.config/opencode/skills/cro/SKILL.md`

## csharp-testing

C# and .NET testing patterns with xUnit, FluentAssertions, mocking, integration tests, and test organization best practices. Use when writing or reviewing xUnit tests, mocks, or integration tests in a C# / .NET project.

`/data/data/com.termux/files/home/.config/opencode/skills/csharp-testing/SKILL.md`

## customer-research

When the user wants to run or synthesize customer research, or asks what customer quotes, reviews, or feedback really mean, what is safe to conclude, and what to ask next: interviews, surveys, voice of customer, personas, JTBD, mining Reddit and reviews. For copy from research, see copywriting. For acting on it in pages, see cro.

`/data/data/com.termux/files/home/.config/opencode/skills/customer-research/SKILL.md`

## dart-flutter-patterns

Production-ready Dart and Flutter patterns covering null safety, immutable state with Freezed, async composition, widget architecture, state management (BLoC, Riverpod, Provider), GoRouter navigation with auth guards, Dio networking, error handling, and testing. Use when writing or reviewing Dart and Flutter code — state, widgets, navigation, networking, or architecture.

`/data/data/com.termux/files/home/.config/opencode/skills/dart-flutter-patterns/SKILL.md`

## dashboard-builder

Build monitoring dashboards that answer real operator questions for Grafana, SigNoz, and similar platforms. Use when turning metrics into a working dashboard instead of a vanity board.

`/data/data/com.termux/files/home/.config/opencode/skills/dashboard-builder/SKILL.md`

## data-manager-api-audience-ingestion

Guides developers through managing (adding, removing, and clearing) audience members for Google products using the Data Manager API and its associated client libraries. Use this skill when the user wants to upload audience members, remove specific users, or clear/replace an entire audience for Customer Match, mobile device ID audiences, or any other audience use case supported by the Data Manager API. Don't use for uploading events or conversions (use the data-manager-api-event-ingestion skill), or for debugging errors, checking request status, or investigating low match rates (use the data-manager-api-troubleshooting skill).

`/data/data/com.termux/files/home/.config/opencode/skills/data-manager-api-audience-ingestion/SKILL.md`

## data-manager-api-event-ingestion

Guides developers through implementing event and conversion ingestion to Google products using the Data Manager API /v1/events:ingest endpoint and its associated client libraries. Use this skill when the user wants to upload offline conversions, enhanced conversions for leads, click conversions, call conversions, Google Analytics web or app events, or any other event ingestion use case supported by the Data Manager API. Don't use for uploading audience members (use the data-manager-api-audience-ingestion skill), or for debugging errors, checking request status, or investigating missing conversions (use the data-manager-api-troubleshooting skill).

`/data/data/com.termux/files/home/.config/opencode/skills/data-manager-api-event-ingestion/SKILL.md`

## data-manager-api-setup

Guides developers through client library installation and authentication setup steps for the Data Manager API. Use this skill when a user is getting started with the Data Manager API and needs to setup their local environment, install the client library, or setup access to the API. Don't use for implementing audience or event ingestion logic (use the data-manager-api-audience-ingestion or data-manager-api-event-ingestion skills instead), or for debugging UNAUTHENTICATED, PERMISSION_DENIED, or other errors from requests after setup (use the data-manager-api-troubleshooting skill).

`/data/data/com.termux/files/home/.config/opencode/skills/data-manager-api-setup/SKILL.md`

## data-manager-api-troubleshooting

Diagnoses and fixes errors, warnings, and missing data for Data Manager API event and audience ingestion requests. Use when an IngestEvents, IngestAudienceMembers, RemoveAudienceMembers, RemoveAllAudienceMembers, or RetrieveRequestStatus call fails (INVALID_ARGUMENT, REQUIRED_FIELD_MISSING, INVALID_HEX_ENCODING, PERMISSION_DENIED, UNAUTHENTICATED, RESOURCE_EXHAUSTED, INVALID_REQUEST_ID), when a response has fieldWarnings, when checking request status or diagnostics, when request status shows FAILED or PARTIAL_SUCCESS or processing errors, when finding which records failed, or when a request returned 200 but conversions or audience members are missing. Don't use for writing new ingestion code (use the data-manager-api-event-ingestion or data-manager-api-audience-ingestion skills) or first-time credential setup (use the data-manager-api-setup skill).

`/data/data/com.termux/files/home/.config/opencode/skills/data-manager-api-troubleshooting/SKILL.md`

## data-throughput-accelerator

Diagnose and accelerate large data movement — ingestion, backfill, export, ETL, warehouse loading, manifest catch-up, and table synchronization — by isolating the true bottleneck, benchmarking variants, and codifying the fastest path with a hard accounting block proving rows and timestamps cohere. Use when a pipeline or backfill is too slow and must get faster without losing data correctness.

`/data/data/com.termux/files/home/.config/opencode/skills/data-throughput-accelerator/SKILL.md`

## database-migrations

Safe, reversible database migration patterns: forward-only production changes, expand-contract zero-downtime renames, concurrent indexes, batched backfills, and per-tool workflows for PostgreSQL, Prisma, Drizzle, Kysely, Django, and golang-migrate. Use when writing a schema or data migration, adding a column or index to a large table, planning a rollback, or preparing a zero-downtime deploy.

`/data/data/com.termux/files/home/.config/opencode/skills/database-migrations/SKILL.md`

## datalineage-bigquery-asset-impact-analysis

Analyzes the downstream impact (blast radius) using data lineage on Google Cloud when a BigQuery table or view is broken, stale, or modified. Identifies all downstream tables, dashboards, and processes that will be affected. Use when: - Performing a blast radius or impact analysis for a BigQuery table or view. - Assessing the consequences of modifying, deleting, or pausing updates to a BigQuery asset. - Identifying downstream dependencies (tables, dashboards, processes) of a BigQuery asset. Don't use for: - General BigQuery querying or data analysis (use BigQuery-related tools instead). - Non-BigQuery assets (e.g., Cloud Storage files) unless they are part of the BigQuery lineage. - Creating or modifying lineage links directly.

`/data/data/com.termux/files/home/.config/opencode/skills/datalineage-bigquery-asset-impact-analysis/SKILL.md`

## datalineage-summary

Summarizes data lineage graphs on Google Cloud to help users debug data quality issues and understand data provenance for BigQuery and Cloud Storage. Use when summarizing upstream and downstream data flows, and presenting complex lineage data as an intuitive Markdown report. Don't use for generic BigQuery queries, editing lineage relationships, or downstream deprecation. Don't use for downstream blast-radius impact analysis (use datalineage-bigquery-asset-impact-analysis skill instead).

`/data/data/com.termux/files/home/.config/opencode/skills/datalineage-summary/SKILL.md`

## dbt-sf-to-bq-translator

Translates Snowflake dbt SQL models to Standardized BigQuery SQL. Handles SQL compilation, Jinja macro placeholder masking, BigQuery Translation Service migration workflows, AST-based config transformations, explicit type casting, JSON extraction standardization, and deduplication. Use when migrating Snowflake dbt pipelines or models to BigQuery on Google Cloud. Don't use for generic BigQuery queries or non-Snowflake SQL migrations.

`/data/data/com.termux/files/home/.config/opencode/skills/dbt-sf-to-bq-translator/SKILL.md`

## debugging-and-error-recovery

Guides systematic root-cause debugging. Use when tests fail, builds break, something that worked yesterday broke, behavior doesn't match expectations, or you encounter any unexpected error. Use when you need to figure out what broke and why — a systematic approach to finding and fixing the root cause rather than guessing. Use when asked what broke, why a test started failing, or why code throws, even when the diff, the function, or the stack trace is pasted inline and the cause looks obvious from reading it, so that the cause is named, the fix is minimal, and the reply says how to confirm it.

`/data/data/com.termux/files/home/.config/opencode/skills/debugging-and-error-recovery/SKILL.md`

## deep-research

Multi-source deep research using firecrawl and exa MCPs. Searches the web, synthesizes findings, and delivers cited reports with source attribution. Use when the user wants thorough research on any topic with evidence and citations.

`/data/data/com.termux/files/home/.config/opencode/skills/deep-research/SKILL.md`

## deployment-patterns

Deployment workflows, CI/CD pipeline patterns, Docker containerization, health checks, rollback strategies, and production readiness checklists for web applications. Use when setting up CI/CD, containerizing an app, or checking production readiness before a release.

`/data/data/com.termux/files/home/.config/opencode/skills/deployment-patterns/SKILL.md`

## deprecation-and-migration

Manages deprecation and migration. Use when removing old systems, APIs, or features. Use when migrating users from one implementation to another. Use when migrating a database schema in production, such as renaming or dropping a column without downtime (expand/contract). Use when deciding whether to maintain or sunset existing code.

`/data/data/com.termux/files/home/.config/opencode/skills/deprecation-and-migration/SKILL.md`

## design-system

Generate a design system from an existing codebase or audit one for visual consistency: extract tokens (colors, typography, spacing, shadows) into design-tokens.json and CSS custom properties with DESIGN.md rationale and an interactive HTML preview, score the UI across 10 dimensions, and flag AI-slop patterns. Use when starting a design system, auditing visual consistency before a redesign, or reviewing a PR that touches styling.

`/data/data/com.termux/files/home/.config/opencode/skills/design-system/SKILL.md`

## design-taste-frontend

tasteskill 2.5.1, the anti-slop frontend skill. Builds professional company websites at the level of figma.com and x.ai: plain copy in a voice of its own, one system, one section per screen, equal edges, real photographs and real product UI (licensed stand-in photographs when the client has none; a product render only when the brief asks for 3D), a hero entrance and one or two dealt moments on every page, shader effects and scenes only on tech, gaming and software pages, quiet micro-interactions, and a checker and finish gate that enforce it in a real browser. Use this whenever you build, design, redesign, restyle, polish or review a landing page, company, product, shop, cafe, hotel, studio, SaaS, AI, developer-tool or game site, as static HTML/CSS or inside an existing React, Next.js, Vue, Svelte, Astro or Tailwind project, or when the user says a page looks generic, templated or "AI-made".

`/data/data/com.termux/files/home/.config/opencode/skills/design-taste-frontend/SKILL.md`

## detection-engineering-coverage-evaluation

Automates the end-to-end detection engineering workflow in Google SecOps using MCP tools. Use when fetching threat intelligence from blogs, generating Threat Detection Opportunities (TDOs), simulating attacker behavior with synthetic UDM events, evaluating rule coverage, and deploying gap-closing rules. Don't use for standalone YARA-L 2.0 rule authoring/tuning (use secops-detection-engineering), threat hunting, or SOC investigation.

`/data/data/com.termux/files/home/.config/opencode/skills/detection-engineering-coverage-evaluation/SKILL.md`

## dev-team

Simulate a collaborative dev team session where multiple role-based personas (PM, Architect, Developer, QA) respond to the same problem together in one session. Use when designing a feature, reviewing a proposal, or onboarding a new initiative and you want multi-role perspective without switching agents manually.

`/data/data/com.termux/files/home/.config/opencode/skills/dev-team/SKILL.md`

## developer-device-platform-basics

DEPRECATED. Use the developer-device-platform-device-streaming skill instead.

`/data/data/com.termux/files/home/.config/opencode/skills/developer-device-platform-basics/SKILL.md`

## developer-device-platform-device-run

Runs automated, non-interactive jobs on remote Android devices with Developer Device Platform (DDP) Device Run using `gcloud beta device-run sessions`: native Android executables or shell scripts (for example CLI tools, custom runners, test harnesses or benchmarks) and Android instrumentation tests, on one or many devices, then waits for completion and collects per-device outputs and logs. Use when running a binary or test suite on remote devices without an interactive connection. Don't use it for interactive device reservations, adb tunnels or screen streaming (use developer-device-platform-device-streaming), or for local devices.

`/data/data/com.termux/files/home/.config/opencode/skills/developer-device-platform-device-run/SKILL.md`

## developer-device-platform-device-streaming

Provides guidance and instructions on managing remote devices on Developer Device Platform (DDP). Use when reserving remote Android devices, establishing connection tunnels, checking session status, or extending/cancelling leases. Don't use for running executables or instrumentation tests on devices (use developer-device-platform-device-run), or for iOS or local device/hardware inquiries.

`/data/data/com.termux/files/home/.config/opencode/skills/developer-device-platform-device-streaming/SKILL.md`

## developing-genkit-dart

Provides guidance on developing AI-powered applications using the Genkit Dart SDK. Use when the user asks to build AI agents in Dart, use Genkit flows, or integrate LLMs into Dart/Flutter applications. Don't use for Genkit in JavaScript/TypeScript, Go, or Python.

`/data/data/com.termux/files/home/.config/opencode/skills/developing-genkit-dart/SKILL.md`

## developing-genkit-go

Provides guidance on developing AI-powered applications using Genkit in Go. Use when the user asks to build AI features, agents, flows, or tools in Go using Genkit, or when working with Genkit Go code involving generation, prompts, streaming, tool calling, or model providers. Don't use for Genkit in JavaScript/TypeScript, Python, or Dart.

`/data/data/com.termux/files/home/.config/opencode/skills/developing-genkit-go/SKILL.md`

## developing-genkit-js

Provides guidance on developing AI-powered applications using Genkit in Node.js/TypeScript. Use when the user asks about Genkit, AI agents, flows, or tools in JavaScript/TypeScript, or when encountering Genkit errors, validation issues, type errors, or API problems. Don't use for Genkit in Python, Go, or Dart.

`/data/data/com.termux/files/home/.config/opencode/skills/developing-genkit-js/SKILL.md`

## developing-genkit-python

Provides guidance on developing AI-powered applications using Genkit Python (0.13) and migrating Genkit Python 0.12 projects to 0.13. Use when building AI agents, flows, tools, structured outputs, or FastAPI routes in Python, upgrading from Genkit 0.12, or debugging Genkit imports, config errors, or traces. Don't use for Genkit in JavaScript/TypeScript, Go, or Dart.

`/data/data/com.termux/files/home/.config/opencode/skills/developing-genkit-python/SKILL.md`

## diagnosing-bugs

Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports something broken/throwing/failing/slow.

`/data/data/com.termux/files/home/.config/opencode/skills/diagnosing-bugs/SKILL.md`

## diagram-design

Create branded architecture, architecture delta, IT current-state, flowchart, sequence, state machine, ER/data model, steps, timeline, git graph, swimlane, quadrant, radar/spider, polar chart (radial lollipop), loop/flywheel, nested, tree, org chart, layer stack, exploded axonometric, axonometric plan, Venn, pyramid/funnel, treemap and marimekko, unit grid, heatmap, bar and dumbbell, waterfall, line (slopegraph, ridgeline, streamgraph, bump), Gantt and scatter charts (bubble, beeswarm, box plot), high-level, process, medallion, data flow, DP integration, DP security matrix, Sankey, fishbone, Wardley map, kanban, user journey, service blueprint, deployment, dependency graph (arc diagram), UML class, story map, database schema, SBGN, requirement traceability, event modeling, schedule network, packet structure, or procedure chart diagrams as HTML/SVG/PNG, with interactive maps, .drawio/Mermaid/.excalidraw/PlantUML import, plus lifecycle phase maps, block decomposition trees, and onboarding.

`/data/data/com.termux/files/home/.config/opencode/skills/diagram-design/SKILL.md`

## directory-submissions

When the user wants to list a product in startup, SaaS, AI, MCP, and review directories, or asks which directories are worth it or whether listings are working: Product Hunt, G2, Capterra, AlternativeTo, MCP registries, awesome lists, and a submission tracker. For the broader launch, see launch. For other link building, see link-building.

`/data/data/com.termux/files/home/.config/opencode/skills/directory-submissions/SKILL.md`

## django-celery

Django + Celery async task patterns — configuration, task design, beat scheduling, retries, canvas workflows, monitoring, and testing. Use when adding background jobs, scheduled tasks, or async processing to a Django app.

`/data/data/com.termux/files/home/.config/opencode/skills/django-celery/SKILL.md`

## django-patterns

Django architecture patterns, REST API design with DRF, ORM best practices, caching, signals, middleware, and production-grade Django apps. Use when building or reviewing Django apps, DRF APIs, ORM queries, or caching.

`/data/data/com.termux/files/home/.config/opencode/skills/django-patterns/SKILL.md`

## django-security

Django security best practices, authentication, authorization, CSRF protection, SQL injection prevention, XSS prevention, and secure deployment configurations. Use when reviewing Django authentication, authorization, input handling, or deployment settings.

`/data/data/com.termux/files/home/.config/opencode/skills/django-security/SKILL.md`

## django-tdd

Django testing strategies with pytest-django, TDD methodology, factory_boy, mocking, coverage, and testing Django REST Framework APIs. Use when writing Django or DRF tests with pytest-django, or driving a Django feature test-first.

`/data/data/com.termux/files/home/.config/opencode/skills/django-tdd/SKILL.md`

## django-verification

Run the full Django verification loop — environment check, mypy/ruff/black linting, migration safety, pytest with coverage targets, pip-audit and bandit security scans, settings and logging review, and diff review — producing a phased pass/fail report before release or PR. Use when preparing a Django pull request, validating migrations or coverage, or running pre-deploy readiness checks.

`/data/data/com.termux/files/home/.config/opencode/skills/django-verification/SKILL.md`

## docker-patterns

Docker and Docker Compose patterns for local development, hardened CLI installer harnesses, container security, networking, volumes, and multi-service orchestration. Use when creating or reviewing Dockerfiles and Compose services, testing installers across Linux distributions, or planning accurate native macOS and Windows validation.

`/data/data/com.termux/files/home/.config/opencode/skills/docker-patterns/SKILL.md`

## docs-governance

Route broad documentation-governance requests to existing ECC skills and run an opt-in, read-only audit of mapped documentation roles, links, ADR indexes, and evidence references. Use when a user asks for documentation governance, project-knowledge organization, documentation integrity, or a deterministic docs audit without naming a narrower skill.

`/data/data/com.termux/files/home/.config/opencode/skills/docs-governance/SKILL.md`

## documentation-and-adrs

Records decisions and documentation, and detects when documentation has drifted from the code it describes. Use when you need to document an architecture decision (ADR) or the reasoning behind a design choice, when changing public APIs, shipping features, when docs may be stale or out of sync with the code they describe, when working out which module docs are still accurate, or when setting up a check so docs cannot silently go out of date again.

`/data/data/com.termux/files/home/.config/opencode/skills/documentation-and-adrs/SKILL.md`

## documentation-lookup

Use up-to-date library and framework docs via Context7 MCP instead of training data. Activates for setup questions, API references, code examples, or when the user names a framework (e.g. React, Next.js, Prisma).

`/data/data/com.termux/files/home/.config/opencode/skills/documentation-lookup/SKILL.md`

## domain-modeling

Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR.

`/data/data/com.termux/files/home/.config/opencode/skills/domain-modeling/SKILL.md`

## dotnet-patterns

Idiomatic C# and .NET patterns, conventions, dependency injection, async/await, and best practices for building robust, maintainable .NET applications. Use when writing or reviewing C# / .NET code — DI, async, or general conventions.

`/data/data/com.termux/files/home/.config/opencode/skills/dotnet-patterns/SKILL.md`

## doubt-driven-development

Subjects every non-trivial decision to a fresh-context adversarial review before it stands. Use when you want every assumption cross-examined before proceeding, when stress-testing a plan for hidden failure modes, when correctness matters more than speed, when working in unfamiliar code, when stakes are high (production auth, security-sensitive logic, a high-stakes migration, irreversible operations), or any time a confident output would be cheaper to verify now than to debug later.

`/data/data/com.termux/files/home/.config/opencode/skills/doubt-driven-development/SKILL.md`

## dpop-adoption

Implement and debug OAuth 2.0 DPoP (RFC 9449) refresh token sender-constraining for WebCrypto, Node.js ES6, and browser runtimes integrating with Google's OAuth platform. Use when configuring non-extractable asymmetric key pairs (P-256), generating DPoP Proof JWTs for authorization code exchange and token refresh, or handling 400 use_dpop_nonce challenge retry loops at oauth2.googleapis.com/token. Don't use for unconstrained OAuth 2.0 flows (where refresh tokens are not bound to a client key pair), or for Google Cloud IAM / service account authentication.

`/data/data/com.termux/files/home/.config/opencode/skills/dpop-adoption/SKILL.md`

## e2e-testing

Playwright E2E testing patterns, Page Object Model, configuration, CI/CD integration, artifact management, and flaky test strategies. Use when writing Playwright tests, structuring page objects, or fixing flaky E2E runs in CI.

`/data/data/com.termux/files/home/.config/opencode/skills/e2e-testing/SKILL.md`

## earth-engine-basics

Sets up the Google Earth Engine Python client: installation, authentication, and Cloud project registration. Use when initializing Earth Engine or when ee.Initialize() fails with credential, quota project, disabled API, IAM, or registration errors. Don't use for help authoring Earth Engine analysis scripts or for the Earth Engine Code Editor (JavaScript).

`/data/data/com.termux/files/home/.config/opencode/skills/earth-engine-basics/SKILL.md`

## ecc-contribution-review

Prepare an ECC skill contribution for review by organizing repository, install-surface, cross-harness, validation, security, and commit observations into a local proposal. Use when preparing a skill contribution for review.

`/data/data/com.termux/files/home/.config/opencode/skills/ecc-contribution-review/SKILL.md`

## ecc-council

Convene a four-voice council for ambiguous decisions, tradeoffs, and go/no-go calls. Use when multiple valid paths exist and you need structured disagreement before choosing.

`/data/data/com.termux/files/home/.config/opencode/skills/ecc-council/SKILL.md`

## emails

When the user wants to create or improve automated email sequences, or asks what to send, when, or whether an email or flow is working: welcome, onboarding, nurture, and win-back flows. No AI tells like 'it's not X, it's Y', 'no X, no Y, no Z' lists, or fake 'Re:' subject lines. For cold outreach, see cold-email. For in-app onboarding, see onboarding. For texts, see sms.

`/data/data/com.termux/files/home/.config/opencode/skills/emails/SKILL.md`

## enterprise-vpn-attack

External SSL VPN / remote-access appliance attack matrix — Cisco ASA/AnyConnect, Fortinet FortiGate/FortiOS, Citrix NetScaler/ADC, Palo Alto GlobalProtect, Pulse Secure / Ivanti Connect Secure, SonicWall, F5 Big-IP. Covers version fingerprinting, CVE matrix (2018-2026), AAA backend identification, default credentials, configuration-disclosure paths, pre-auth RCE/SSRF/path-traversal exploits where applicable. Built from authorized-engagement Cisco ASA testing plus 2024-2026 enterprise VPN CVE landscape. Use whenever the target's perimeter exposes any SSL VPN appliance or remote-access gateway — these are the most common initial-access points in 2024-2026 actor TTPs.

`/data/data/com.termux/files/home/.config/opencode/skills/enterprise-vpn-attack/SKILL.md`

## error-handling

Patterns for robust error handling across TypeScript, Python, and Go. Covers typed errors, error boundaries, retries, circuit breakers, and user-facing error messages. Use when designing error types, retries, circuit breakers, or user-facing failure messages in TypeScript, Python, or Go.

`/data/data/com.termux/files/home/.config/opencode/skills/error-handling/SKILL.md`

## events

When the user wants to plan, run, sponsor, or speak at events, or asks whether an event or booth is worth the money: webinars, conferences, booths, meetups, show-up rates, and follow-up into pipeline. For launches, see launch. For joint webinars, see co-marketing. For community programs, see community-marketing. For podcasts, see public-relations. For event emails, see emails.

`/data/data/com.termux/files/home/.config/opencode/skills/events/SKILL.md`

## evidence-hygiene

Evidence-capture and PoC-redaction discipline for bug-bounty submissions: cookie redaction protocol (which fields to mask, Preview annotation / Burp panel hiding / DevTools workflow), PII black-bar discipline (what to mask in other-user data — names, emails, phones, faces — vs what is safe to leave — usernames, trace IDs, request bodies), HAR file sanitization (jq filters for Cookie/Set-Cookie/Authorization headers), Burp Repeater/Intruder screenshot hygiene (hide request body, show only Results table for rate-limit attacks), Chrome DevTools Console PoC patterns (credentials include so cookies are not echoed, labeled console.log), screenshot capture order, filename conventions, post-submission rotation hygiene. Use BEFORE any PoC screenshot, BEFORE attaching a HAR, or whenever preparing evidence with session cookies or other-user PII. Pairs with bugcrowd-reporting and report-writing.

`/data/data/com.termux/files/home/.config/opencode/skills/evidence-hygiene/SKILL.md`

## exploit-completion

Drive a single exploit attempt all the way to proof instead of giving up one step early — for the failure where you found the bug and wrote the right payload but never confirmed it landed. Three mechanics: (1) inspect and FOLLOW every redirect (a 3xx is a step in the flow, not the end — the reflection or state change often fires only after the Location hop); (2) diff each response against an explicit expected outcome (a named marker, a status, a body delta) — never assume a 2xx or a delivered POST means success; (3) stop and CHANGE APPROACH after N identical failures instead of re-sending the same request. Use when a payload won't land, when the exploit seems delivered but is unconfirmed, when you are following (or skipping) redirects, or when you catch yourself looping the same request. This is per-attempt proof mechanics; for 'is this signal a finding' see triage-validation, for 'don't abandon surface coverage' see redteam-mindset.

`/data/data/com.termux/files/home/.config/opencode/skills/exploit-completion/SKILL.md`

## exploit-research

Turn vulnerability-scanner and CVE output into a scoped, working proof — the bridge between 'the scanner reports CVE-XXXX' and 'the exploit actually landed.' Use when you have Nessus or OpenVAS results, a service-banner-to-CVE match, an Exploit-DB/searchsploit hit, a Metasploit module, or a public PoC that needs assessing, compiling, or porting. Covers scan normalization and false-positive gates (backported patches, version-range mismatch, auth prerequisites), public-exploit sourcing and provenance checks, reading a PoC before running it, the adaptation checklist (target and callback, payload and encoder, architecture, dependencies, Python2-to-3, hardcoded paths, offsets and bad chars), and minimal-impact execution with a named success marker before handoff to exploit-completion and triage-validation. External services and internet-facing appliances only — no internal AD, privilege escalation, or post-exploit tradecraft.

`/data/data/com.termux/files/home/.config/opencode/skills/exploit-research/SKILL.md`

## fastapi-patterns

FastAPI best practices covering project structure, Pydantic v2 schemas, dependency injection, async handlers, authentication, authorization, transactional service layers, and testing with httpx and pytest. Use when building or reviewing FastAPI apps — Pydantic schemas, dependencies, async handlers, auth, or tests.

`/data/data/com.termux/files/home/.config/opencode/skills/fastapi-patterns/SKILL.md`

## ffmpeg-skill

Edit video and audio with local FFmpeg: cut, join, reframe, speed, captions, overlays, silence removal, sync, loudness, HDR to SDR, platform exports and checks. Use whenever the user mentions a video or audio file (mp4, mov, wav, m4a), footage, captions, a reel or short, YouTube/TikTok delivery, LUFS or ffmpeg, even without saying "edit". Needs FFmpeg 6.1+ and Python 3.10+; stdlib only, no cloud.

`/data/data/com.termux/files/home/.config/opencode/skills/ffmpeg-skill/SKILL.md`

## ffmpeg-skill

Edit video and audio with local FFmpeg: cut, join, reframe, speed, captions, overlays, silence removal, sync, loudness, HDR to SDR, platform exports and checks. Use whenever the user mentions a video or audio file (mp4, mov, wav, m4a), footage, captions, a reel or short, YouTube/TikTok delivery, LUFS or ffmpeg, even without saying "edit". Needs FFmpeg 6.1+ and Python 3.10+; stdlib only, no cloud.

`/data/data/com.termux/files/home/.config/opencode/skills/ffmpeg-skill/skills/ffmpeg-skill/SKILL.md`

## figma

Bring Figma into a HyperFrames video - rendered assets, brand tokens, components, storyboard frames as reconstructed motion (frames read as states, not slides), shaders and connector-assisted motion. Use when the person asks to use a Figma design, frame, logo or brand in a video; a bare figma.com link is not that ask.

`/data/data/com.termux/files/home/.config/opencode/skills/figma/SKILL.md`

## find-skills

Helps users discover and install agent skills when they ask questions like "how do I do X", "find a skill for X", "is there a skill that can...", or express interest in extending capabilities. This skill should be used when the user is looking for functionality that might exist as an installable skill.

`/data/data/com.termux/files/home/.config/opencode/skills/find-skills/SKILL.md`

## finding-google-skills

Google platform decision and setup guidance, loaded on demand from Google's skill catalog. Use when a developer is choosing or setting up part of their stack, such as where to run a service, a database, storage, messaging, authentication, analytics, ads, or AI model serving, and a Google product is a reasonable candidate - whether or not a vendor is named - or when a request names a Google product or API. Brings in the matching Google skill so the answer can weigh Google options, their trade-offs, and when they are not the right fit. Skip when the stack is already settled on another provider and no Google product is named, or the task involves no platform choice.

`/data/data/com.termux/files/home/.config/opencode/skills/finding-google-skills/SKILL.md`

## firebase-basics

Provides foundational Firebase CLI setup, CLI installation, version checks (`firebase-tools@latest --version`), CLI login (including --no-localhost), project creation, project selection (`firebase use`), and app config file downloads (`google-services.json`, `GoogleService-Info.plist`). Use ONLY for CLI login, project creation/switching, or downloading app config files. Don't use for Firebase Hosting deploy, Firestore, Auth, App Hosting, Data Connect, Crashlytics, or Remote Config.

`/data/data/com.termux/files/home/.config/opencode/skills/firebase-basics/SKILL.md`

## flutter-dart-code-review

Library-agnostic Flutter/Dart code review checklist covering widget best practices, state management patterns (BLoC, Riverpod, Provider, GetX, MobX, Signals), Dart idioms, performance, accessibility, security, and clean architecture. Use when reviewing Flutter or Dart code, whatever state management library the project uses.

`/data/data/com.termux/files/home/.config/opencode/skills/flutter-dart-code-review/SKILL.md`

## foundation-models-on-device

Apple FoundationModels framework for on-device LLM — text generation, guided generation with @Generable, tool calling, and snapshot streaming in iOS 26+. Use when adding on-device LLM features with Apple FoundationModels on iOS 26+.

`/data/data/com.termux/files/home/.config/opencode/skills/foundation-models-on-device/SKILL.md`

## free-tools

When the user wants to plan or build a free tool as marketing, or asks whether a tool idea is worth building or which one to pick: calculators, graders, generators, and other interactive tools for leads, SEO, and links. For downloadable lead magnets, see lead-magnets.

`/data/data/com.termux/files/home/.config/opencode/skills/free-tools/SKILL.md`

## frontend-a11y

Accessibility patterns for React and Next.js — semantic HTML, ARIA attributes, form labeling, keyboard navigation, focus management, and screen reader support. Use when building or reviewing forms, modals, dropdowns, tooltips, or tabs, fixing a11y lint or code-review findings, or wiring up keyboard navigation and focus management.

`/data/data/com.termux/files/home/.config/opencode/skills/frontend-a11y/SKILL.md`

## frontend-patterns

Frontend development patterns for React, Next.js, state management, performance optimization, and UI best practices. Use when building or reviewing React or Next.js components, state, or render performance.

`/data/data/com.termux/files/home/.config/opencode/skills/frontend-patterns/SKILL.md`

## frontend-slides

Create stunning, animation-rich HTML presentations from scratch or by converting PowerPoint files. Use when the user wants to build a presentation, convert a PPT/PPTX to web, or create slides for a talk/pitch. Helps non-designers discover their aesthetic through visual exploration rather than abstract choices.

`/data/data/com.termux/files/home/.config/opencode/skills/frontend-slides/SKILL.md`

## frontend-ui-engineering

Builds production-quality, accessible, responsive user-facing UIs. Use when building or modifying interfaces and pages, creating components, implementing layouts, meeting WCAG accessibility requirements, managing state, or when the output needs to look and feel production-quality rather than AI-generated.

`/data/data/com.termux/files/home/.config/opencode/skills/frontend-ui-engineering/SKILL.md`

## fsharp-testing

F# testing patterns with xUnit, FsUnit, Unquote, FsCheck property-based testing, integration tests, and test organization best practices. Use when writing F# tests with xUnit, FsUnit, Unquote, or FsCheck.

`/data/data/com.termux/files/home/.config/opencode/skills/fsharp-testing/SKILL.md`

## gcloud

Provides safety-critical validation, guardrails, and data reduction for gcloud CLI operations across Google Cloud Platform (GCP) services and infrastructure. Use when planning, generating, constructing, proposing, describing, or executing any gcloud CLI commands - including when answering questions about gcloud syntax, or formatting flags. Don't use when writing Google Cloud client library code or raw REST/gRPC API requests.

`/data/data/com.termux/files/home/.config/opencode/skills/gcloud/SKILL.md`

## gemini-agents-api

Manages custom Agent resources on Gemini Enterprise Agent Platform. Use when the user wants to programmatically create, configure, list, update, or delete stateful, server-managed Agent resources (including mounting files, skills, and tools) before executing conversations.

`/data/data/com.termux/files/home/.config/opencode/skills/gemini-agents-api/SKILL.md`

## gemini-api

Integrates Gemini models on Gemini platform (formerly Gemini Enterprise Agent Platform and Vertex AI) using the unified Google Gen AI SDK across Python, TypeScript/JavaScript, Go, Java, and C#. Use for Google Cloud AI workloads: text/multimodal generation, structured JSON, function calling, Search grounding, code execution, URL context, Nano Banana images, Gemini Omni and Veo video, TTS, Lyria music, embeddings, caching, batch, thinking, safety, Live API, or model tuning. Don't use for server-managed stateful agent sessions (gemini-interactions-api), Managed Agent CRUD (gemini-agents-api), raw BidiGenerateContent WebSocket scaffolding/audio debugging (gemini-live-api), open-model SFT or tuning job management (agent-platform-tuning, agent-platform-tuning-management), or OpenMaaS, OpenAI SDK, numeric endpoints, and 429 DSQ debugging (agent-platform-inference).

`/data/data/com.termux/files/home/.config/opencode/skills/gemini-api/SKILL.md`

## gemini-interactions-api

Guides usage of the stateful, server-managed Gemini Interactions API on Gemini platform. Use for multi-turn conversations (`previous_interaction_id`), multi-model Planner + Executor orchestration, background execution, Long Decode continuation, streaming, structured output, function calling, and Managed Agents (`antigravity-preview-09-2026`, `deep-research-preview-04-2026`). Don't use for stateless `generate_content`, embeddings, Veo/Nano Banana/TTS, batch, or model tuning (gemini-api), Managed Agent CRUD (gemini-agents-api), or raw BidiGenerateContent WebSockets (gemini-live-api).

`/data/data/com.termux/files/home/.config/opencode/skills/gemini-interactions-api/SKILL.md`

## gemini-live-api

Builds, integrates, and troubleshoots Gemini Enterprise Agent Platform Live API (BidiGenerateContent) WebSocket clients and sessions. Use when scaffolding a LiveAPI client or demo UI/backend (GA v1 WebSockets, isolated Python venv, ADC bearer token refresh, transparent session resumption, ClientMessage and ServerMessage JSON protos, tool responses, context_update, interrupt and transcription handling) or debugging Live API issues such as silent or empty turns, audio amplitude collapse, tonal humming, voice gender or accent drift, premature turn completion, barge-in failures, output_transcription leaks, malformed or looping tool calls, WebSocket 1008/1011/goAway drops, or latency spikes. Don't use for non-live, non-bidirectional Gemini API calls such as unary generateContent, embeddings, image/video generation, or fine-tuning — use the gemini-api skill for those.

`/data/data/com.termux/files/home/.config/opencode/skills/gemini-live-api/SKILL.md`

## gerrit-code-review

Reads and manages Gerrit code reviews over the HTTPS REST API: change metadata and diffs, inline comments and drafts, reviewers and CCs, labels and votes, checks, topics, hashtags, commit messages, cherry-picks, abandon, and submit. Use when working with Android (AOSP), Chromium, Fuchsia, or self-hosted Gerrit, when given a Gerrit change URL (https://*-review.googlesource.com/*, https://r.android.com/*, https://crrev.com/c/*, https://fxrev.dev/*, or https://*/c/*/+/*), or when git commands target a Gerrit host (refs/for/ pushes or branch cherry-picks). Don't use for local-only git operations or GitHub and GitLab pull requests.

`/data/data/com.termux/files/home/.config/opencode/skills/gerrit-code-review/SKILL.md`

## git-guardrails-claude-code

Set up Claude Code hooks to block dangerous git commands (push, reset --hard, clean, branch -D, etc.) before they execute. Use when user wants to prevent destructive git operations, add git safety hooks, or block git push/reset in Claude Code.

`/data/data/com.termux/files/home/.config/opencode/skills/git-guardrails-claude-code/SKILL.md`

## git-workflow-and-versioning

Structures git workflow practices. Use when making any code change. Use when committing, branching, resolving conflicts, splitting uncommitted work in a messy working tree into clean atomic commits, opening or reviewing a pull request (PR), pushing to a remote, or when you need to organize work across multiple parallel streams. Use when cutting a release, choosing a semantic version bump, tagging, or writing a changelog. Use when asked to write a commit message or a changelog entry for a change, or to split a change into commits, even when the diff is pasted inline and the message seems easy to write from it.

`/data/data/com.termux/files/home/.config/opencode/skills/git-workflow-and-versioning/SKILL.md`

## git-workflow

Git workflow patterns including branching strategies, commit conventions, keeping history clean and readable, tidying local commits before merging, merge vs rebase, conflict resolution, and collaborative development best practices for teams of all sizes. Use when choosing a branching strategy, writing commit conventions, cleaning up history before a pull request, deciding merge versus rebase, or resolving conflicts.

`/data/data/com.termux/files/home/.config/opencode/skills/git-workflow/SKILL.md`

## gke-ai-troubleshooting-handle-disruption-gpu-tpu

Diagnoses, predicts, and mitigates node disruptions during Compute Engine host maintenance and hardware or software maintenance events for GPU and TPU workloads on GKE. Use when diagnosing node disruptions, predicting host maintenance events on GPU/TPU nodepools, inspecting node interruption PromQL metrics, auditing node taints, or configuring workload protection strategies (graceful termination, opportunistic maintenance, PodDisruptionBudgets). Don't use for general GKE cluster creation, network policy configuration, or non-disruption workload deployment.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-ai-troubleshooting-handle-disruption-gpu-tpu/SKILL.md`

## gke-ai-troubleshooting-jobset-interruption

Diagnoses GKE JobSet interruptions, restarts, and preemptions for AI/ML training workloads autonomously. Use when troubleshooting JobSet restart loops, spot VM preemptions, node readiness failures, host VM issues, or coordinator worker crashes. Don't use for general GKE cluster creation, basic workload deployment, or non-JobSet application issues.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-ai-troubleshooting-jobset-interruption/SKILL.md`

## gke-ai-troubleshooting-node-unresponsive-timeout

Diagnose and mitigate GKE TPU or GPU nodes stuck in NotReady / NodeStatusUnknown ("Kubelet stopped posting node status") due to host kernel panics, hardware lockups, or disabled node auto-repair. Use when nodes stop heartbeating beyond the node auto-repair threshold and pods remain stuck in Terminating. Don't use for healthy nodes, pod-only application crashes, or routine GKE upgrades.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-ai-troubleshooting-node-unresponsive-timeout/SKILL.md`

## gke-ai-troubleshooting-tpu-dynamic-slices-monitoring

Monitors, troubleshoots, and manages GKE TPU Dynamic Slices custom resources. Use when checking TPU slice lifecycle states, troubleshooting slice provisioning failures, validating single-slice or multi-slice (JobSet) workload manifests, or safely patching stuck finalizers and disabling the slice controller. Don't use for generic GKE cluster node pool creation or standard non-TPU workload management (use gke-basics or gke-cluster-creation instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-ai-troubleshooting-tpu-dynamic-slices-monitoring/SKILL.md`

## gke-ai-troubleshooting-tpu-metrics-monitoring

Monitors and troubleshoots GKE TPU workloads, nodes, and node pools using GKE system metrics and PromQL. Use when monitoring TensorCore duty cycle, TPU memory, node readiness, multi-host TPU node pool availability, host maintenance or preemption interruptions, and calculating MTTR or MTBI metrics for GKE TPUs. Don't use for general non-TPU GKE workload monitoring or non-metric TPU debugging.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-ai-troubleshooting-tpu-metrics-monitoring/SKILL.md`

## gke-ai-troubleshooting-tpu-mxla-hang

Diagnose GKE Cloud TPU multi-slice training hangs (Megascale `HANG_DETECTED` logs and hang monitored events) using the ML Diagnostics `Megascale XLA (MXLA) Hang Analyzer` (`gcloud alpha mldiagnostics monitored-events`) and 1-minute Cloud Monitoring multi-slice latency metrics (`kubernetes.io/container/multislice/*`). Distinguishes XLA compiler/HLO launch divergence and host data-input stalls from TPU chip, SparseCore, ICI, or network fabric faults. Use when multi-slice TPU training jobs freeze without progressing steps, emit `HANG_DETECTED`, or stall in collective operations. Don't use for gradual step-time throughput drops without hangs (use gke-ai-troubleshooting-tpu-performance-degradation) or pod preemption/eviction restarts (use gke-ai-troubleshooting-jobset-interruption).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-ai-troubleshooting-tpu-mxla-hang/SKILL.md`

## gke-ai-troubleshooting-tpu-partition-overlap

Diagnose and resolve GKE TPU slice creation failures (SliceCreationFailed) caused by partition overlap conflicts where requested TPU partitions or their nodes are already used by another slice or JobSet. Use when diagnosing GKE TPU slice creation failures with SliceCreationFailed partition or node conflicts. Don't use for general slice lifecycle states or slice provisioning failures without node overlap (use gke-ai-troubleshooting-tpu-dynamic-slices-monitoring), quota exhaustion, or unresponsive TPU nodes.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-ai-troubleshooting-tpu-partition-overlap/SKILL.md`

## gke-ai-troubleshooting-tpu-performance-degradation

Diagnose GKE Cloud TPU training throughput drops and step-time regressions (15%+ TPU duty-cycle drop) using ML Diagnostics Workload Monitoring (`gcloud alpha mldiagnostics monitored-events` / `hypercomputecluster.googleapis.com/v1alpha`), 1-minute Cloud Monitoring system metrics (`kubernetes.io/node/accelerator/*`), and Compute Engine TPU power and core throttling metrics (`compute.googleapis.com/instance/tpu/accelerator/*`). Distinguishes hardware and network fabric throttling from workload resource bottlenecks (HBM capacity, host memory, or host CPU saturation). Use when TPU training throughput or duty cycle drops without crashing pods, when `PERFORMANCE_DEGRADATION` monitored events fire, or when triaging slow multi-slice training steps. Don't use for complete multi-slice XLA execution stalls with `HANG_DETECTED` logs (use gke-ai-troubleshooting-tpu-mxla-hang) or pod eviction/interruption restarts (use gke-ai-troubleshooting-jobset-interruption).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-ai-troubleshooting-tpu-performance-degradation/SKILL.md`

## gke-ai-troubleshooting-tpu-reservation-stockout

Diagnose and resolve cluster-wide GKE TPU node pool creation or scale-up failures caused by Compute Engine reservation stockouts (GCE_STOCKOUT, ZONE_RESOURCE_POOL_EXHAUSTED) when existing unhealthy or NotReady TPU node pools in the cluster have node auto-repair disabled and hold reserved TPU capacity. Use when TPU node pool creation or scale-up fails with GCE_STOCKOUT, ZONE_RESOURCE_POOL_EXHAUSTED, or ZONE_RESOURCE_POOL_EXHAUSTED_WITH_DETAILS despite having a specific Compute Engine TPU reservation. Don't use for general pod scheduling without a TPU reservation or workload-level container crashes.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-ai-troubleshooting-tpu-reservation-stockout/SKILL.md`

## gke-ai-troubleshooting-tpu-slice-mig-stuck-updating

Diagnose and resolve GKE TPU Dynamic Slice creation and JobSet scheduling failures blocked by underlying Compute Engine managed instance groups (MIGs) stuck in an updating or unstable state (isStable=False). Use when TPU slice creation fails with a SliceCreationFailed status reason, when JobSets remain stuck in pending, or when MIG status reflects isStable=False or versionTarget.isReached=False during TPU slice formation. Don't use for SliceCreationFailed causes unrelated to MIG stability (use gke-ai-troubleshooting-tpu-dynamic-slices-monitoring) or general pod scheduling failures unrelated to TPU slices.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-ai-troubleshooting-tpu-slice-mig-stuck-updating/SKILL.md`

## gke-ai-troubleshooting-tpu-vbar-oom

Diagnoses and prevents vbar_control_agent segfaults, out-of-memory (OOM) errors, and TPU device initialization failures on TPU v6e nodes in GKE caused by race conditions during TPU device resets or high-frequency metrics polling. Use when troubleshooting vbar_control_agent crashes, memory cgroup OOMs in serial console logs, tpu-device-plugin metrics checksum corruption errors, or custom TPU metrics collection conflicts on GKE TPU v6e nodes. Don't use for general non-TPU container OOM troubleshooting or standard GKE node lifecycle operations.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-ai-troubleshooting-tpu-vbar-oom/SKILL.md`

## gke-ai-troubleshooting-tpu-vm-repair-stuck

Diagnose GKE TPU VM instances stuck in Compute Engine repair (REPAIRING state) after host errors, maintenance events, or faulty host reports in single-host, multi-host, dynamic slicing, and TPU All Capacity mode node pools. Use when TPU instances in a slice node pool remain in REPAIRING, host error events appear in audit logs, or TPU slices are unschedulable due to a VM in repair. Don't use for nodes reporting Ready: Unknown when no VM is in REPAIRING (use gke-ai-troubleshooting-node-unresponsive-timeout), other NotReady nodes when no VM is in REPAIRING (use gke-node-notready), Pending Pods when all nodes are Ready (use gke-workload-troubleshooting), JobSet preemption events (use gke-ai-troubleshooting-jobset-interruption), or Slice custom resource lifecycle failures (use gke-ai-troubleshooting-tpu-dynamic-slices-monitoring).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-ai-troubleshooting-tpu-vm-repair-stuck/SKILL.md`

## gke-alert-configuration

Configures alerting policies in Terraform for Google Kubernetes Engine (GKE) clusters, workloads, and services using PromQL and Google Cloud Managed Service for Prometheus. Use when writing, analyzing, validating, or deploying Terraform alerting policies to monitor GKE service latency, traffic, error rates using Multi-Window Multi-Burn-Rate SLO alerts, memory saturation, and cluster health such as CrashLoopBackOff and Node NotReady conditions. Don't use for non-GKE compute runtimes such as standalone Compute Engine VMs or standalone Cloud Run services without GKE.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-alert-configuration/SKILL.md`

## gke-app-onboarding

Manages GKE application onboarding, covering containerization, deployment manifests, and migration. Use when onboarding or deploying an application to GKE for the first time, or containerizing an app for GKE. Don't use for general GKE cluster administration or upgrades (use gke-basics or gke-upgrades instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-app-onboarding/SKILL.md`

## gke-backup-dr

Configures Backup for GKE: the BackupRestore cluster addon, BackupPlan and RestorePlan resources, restore workflows, and CMEK-encrypted backups. Use for backup policies, disaster recovery, or GKE cluster restores. Don't use for database backups.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-backup-dr/SKILL.md`

## gke-basics

Manages core GKE cluster provisioning, credentials, Autopilot vs Standard selection, and workload deployment. Use when creating GKE clusters, fetching kubectl credentials, or deciding between Autopilot and Standard modes. Don't use for Workload Identity (use gke-workload-identity), GKE networking (use gke-networking), security hardening (use gke-platform-security or gke-workload-security), or cluster upgrades (use gke-upgrades).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-basics/SKILL.md`

## gke-batch-hpc

Runs batch and HPC workloads on GKE, utilizing job queues and parallel processing. Use when running GKE batch jobs, configuring GKE HPC, or setting up GKE job queues. Don't use for standard web application deployments (use gke-app-onboarding instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-batch-hpc/SKILL.md`

## gke-capacity-triage

Triage a GKE workload stuck Pending because node provisioning fails with a Compute Engine capacity error (ZONE_RESOURCE_POOL_EXHAUSTED, "GCE out of resources", scale.up.error.out.of.resources) or a quota error (QUOTA_EXCEEDED). Separates resource unavailability from quota limits and configuration causes, explains why the ComputeClass fallback didn't help, and gives the documented ComputeClass, Pod-level, or cluster-level fix to apply. Use when a user pastes a scale-up failure alert or asks why Pods are stuck Pending, lack nodes, or hit a stockout. Don't use for Standard-cluster TPU slices whose specific reservation lacks consumable instances, such as one held by unhealthy node pools with auto-repair disabled (gke-ai-troubleshooting-tpu-reservation-stockout), autoscaler enablement, profiles, or scale-down (gke-cluster-autoscaler), ComputeClass authoring without an incident (gke-compute-classes), Pods already on a node (gke-workload-troubleshooting, gke-storage-troubleshooting), or non-GKE clusters.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-capacity-triage/SKILL.md`

## gke-cluster-autoscaler

Trigger on mention of GKE Cluster Autoscaler, node autoscaling, node pool auto-creation / node auto-provisioning, Cluster Autoscaler visibility logs (`cluster-autoscaler-visibility`, `noScaleUp`, `no.scale.up.in.backoff`, `noScaleDown`), Cloud Monitoring autoscaler metrics (`kubernetes.io/autoscaler/*`, `*_per_ccc`, `k8s_entity`, `metric.labels.reason`), scale-up backoff cooldown timers, `CapacityQuota`, or `CapacityBuffer`. Provides guidance on enabling and optimizing Cluster Autoscaler, best practices, and troubleshooting nodes not scaling up or down, zonal stockouts, backoff durations, and capacity buffers. Do not use for ComputeClass YAML generation or priority ladder authoring (defer to gke-compute-classes skill).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-cluster-autoscaler/SKILL.md`

## gke-cluster-creation

Plans and executes GKE cluster creation, provisioning, and production readiness audits using pre-defined templates (Autopilot, Standard Regional, GPU/AI Inference, AI Hypercompute). Use when creating GKE clusters, provisioning GKE environments, selecting cluster modes, or auditing GKE clusters. Don't use for application onboarding or deployment configuration (use gke-app-onboarding instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-cluster-creation/SKILL.md`

## gke-compute-classes

Configures, optimizes, and troubleshoots GKE ComputeClasses. Use when configuring Spot VMs with on-demand fallback, targeting specific accelerators (GPUs/TPUs) or machine families, configuring sandboxed AI agents (gVisor, microVMs, nested virtualization), restricting ComputeClass access, or debugging pending pods related to node pool auto-creation. Do not use for cluster-level Node Auto Provisioning configuration or general GKE cluster creation.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-compute-classes/SKILL.md`

## gke-cost-analysis

Answer natural language questions and perform analysis on GKE cluster and workload costs using BigQuery billing exports, cost allocation data, and live cluster monitoring metrics. Use when querying GKE costs across projects, namespaces, or workloads, analyzing billing reports in BigQuery (`bq`), checking cluster cost budgets (`gcloud billing`), or diagnosing cost drivers like pod requests vs. actual utilization (`kubectl top`). Don't use for applying cost optimization changes, creating rightsizing manifests (VPA/MPA), or selecting ComputeClasses (use gke-cost-optimization instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-cost-analysis/SKILL.md`

## gke-cost-optimization

Optimizes GKE costs, rightsizes workloads, and configures Spot VMs, CUDs, cost allocation, and resource quotas. Use when optimizing GKE cluster or workload costs, configuring GKE cost allocation or quotas, rightsizing CPU/memory requests, or selecting Spot VMs and machine types. Don't use for general compute class provisioning or GPU Selection (use gke-compute-classes instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-cost-optimization/SKILL.md`

## gke-custom-golden-image-discovery

Discovers golden base images for creating GKE custom node images based on technical specifications or context clues. Use when finding the golden base image for custom GKE node creation, mapping cluster configuration parameters (GKE version, OS, architecture, accelerators, gVisor, cgroups) to image names, or querying GKE base image maps. Don't use for general GKE cluster creation (use gke-cluster-creation) or standard node pool management (use gke-basics).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-custom-golden-image-discovery/SKILL.md`

## gke-golden-path

Provides GKE golden path configuration defaults, production readiness checklists, and cluster default patterns. Use when designing GKE clusters, verifying GKE production readiness, or checking configurations against GKE defaults. Don't use for setting up workload autoscaling specifically (use gke-workload-scaling instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-golden-path/SKILL.md`

## gke-inference

Deploys and optimizes AI/ML inference workloads on GKE, using GPUs, TPUs, and model servers. Use when deploying GKE inference servers, configuring GKE GPU resources for inference, or deploying LLMs on GKE. Don't use for migrating existing AI workloads to GKE (use google-cloud-solution-guided-gke-ai-migration), GKE RAG with Cloud SQL/AlloyDB (use google-cloud-solution-rag-enterprise-search-gke-sqldb), or batch/HPC (use gke-batch-hpc).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-inference/SKILL.md`

## gke-kueue-troubleshooting

Diagnose a GKE batch or AI workload (Job, JobSet, LeaderWorkerSet, RayJob, Kubeflow training jobs, or plain Pods) that is pending, suspended, stuck, evicted or misconfigured when Kueue manages it - from a live GKE cluster, a support bundle or exported controller/audit logs. Load it as soon as the investigation shows a Kueue footprint, even if the user never said "Kueue" - anything under kueue.x-k8s.io (labels, Pod scheduling gates, Workload/LocalQueue/ClusterQueue objects and their conditions), kueue-controller-manager events or logs, or a Job with spec.suspend=true together with a Workload object in its namespace. Scripts compact cluster state and logs into verifiable facts and validate the report, while the agent classifies the cause as Kueue configuration, Kueue defect, or outside Kueue. Don't use for workloads with no Kueue footprint (use gke-node-notready, gke-workload-scaling-troubleshooting, gke-ai-troubleshooting-tpu-reservation-stockout, or gke-ai-troubleshooting-jobset-interruption).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-kueue-troubleshooting/SKILL.md`

## gke-manifest-generation

Generates and updates secure, production-ready Kubernetes YAML manifests optimized for GKE Autopilot and GKE Standard clusters. Use when creating or modifying GKE deployment manifests, configuring container security contexts, setting CPU/memory resource limits, defining readiness/liveness/startup probes, mounting secrets and volumes, configuring GKE Gateway API routes, targeting Spot VMs, or deploying AI model inference workloads (vLLM, TGI, Gemma). Don't use for live cluster operations, pod troubleshooting (use gke-workload-troubleshooting), or cluster infrastructure provisioning (use gke-cluster-creation).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-manifest-generation/SKILL.md`

## gke-multitenancy

Plans and configures multi-tenancy on GKE. Covers namespace isolation, RBAC planning for teams, resource quotas, LimitRanges, network isolation, and cost allocation. Use when designing GKE multi-tenancy, configuring GKE namespaces, setting up resource quotas, or isolating GKE teams. Don't use for single-tenant cluster configuration or general deployment instructions (use gke-basics or gke-app-onboarding instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-multitenancy/SKILL.md`

## gke-networking

Plans, configures, and manages core GKE cluster networking. Covers private clusters, VPC-native configurations, DNS, node egress, Dataplane V2, and IP planning. Use when designing GKE networking layouts, configuring private clusters, setting up Dataplane V2, planning GKE IP ranges, or managing VPC- native cluster modes. Don't use for application ingress, load balancing, or service networking (use gke-service-networking instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-networking/SKILL.md`

## gke-node-notready

Diagnoses GKE nodes reporting NotReady or Unknown status by inspecting node conditions, events, kubelet/containerd logs, and node metrics, then proposing safe remediations. Use when nodes show NotReady, when the kubelet stops posting node status, or when workloads are evicted or stuck Pending due to node health. Don't use for pod-level application failures (use gke-workload-troubleshooting), autoscaler scale-up/scale-down decisions (use gke-cluster-autoscaler), or non-GKE compute.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-node-notready/SKILL.md`

## gke-observability

Configures GKE observability, including Cloud Logging, Cloud Monitoring, and managed Prometheus. Use when configuring GKE monitoring, setting up GKE logging, or configuring Prometheus metrics collection, to diagnose GKE control plane, API server, admission webhook, etcd storage, node registration or label, and pod eviction, preemption, or scheduling issues using GKE metrics, Kubernetes events, and Cloud Logging, and to troubleshoot Managed Service for Prometheus (GMP) issues such as missing metrics, unhealthy scrape targets, PodMonitoring misconfiguration, rule/alert evaluation failures, and monitoring permission errors. Don't use to configure local application logging frameworks or external APMs outside GKE.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-observability/SKILL.md`

## gke-platform-security

Plans, configures, and hardens platform-level Google Kubernetes Engine (GKE) cluster security. Covers cluster add-ons (Secret Manager enablement), RBAC hardening (disabling insecure bindings, audit tools), Binary Authorization, Secrets Encryption (--database-encryption-key), Security Posture (--security-posture), enabling Shielded Nodes, GKE Sandbox cluster enablement, GKE IAM roles, and cross-service authentication IAM patterns. Use when securing cluster control planes, hardening GKE RBAC, enabling Shielded Nodes, enabling GKE Sandbox runtime, enabling cluster-wide security add-ons, or managing GKE IAM roles. Don't use for Workload Identity (use gke-workload-identity) or workload-level security (SecretProviderClass, PSS, NetPol, gVisor pod runtimeClassName; use gke-workload-security).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-platform-security/SKILL.md`

## gke-productionize

Orchestrates comprehensive production readiness reviews and assessments for GKE clusters and workloads across scalability, security, reliability, observability, backup/DR, and cost optimization. Use when asked to productionize, prepare, assess, audit, or review a GKE cluster or workload before going live to production. Don't use for deep-dive single-domain implementation (use specific domain skills like gke-workload-scaling, gke-platform-security, gke-workload-security, gke-service-networking, gke-reliability instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-productionize/SKILL.md`

## gke-reliability

Improves GKE workload reliability, using PDBs, health probes, and topology spread constraints. Use when configuring GKE workload reliability, setting up PDBs, or configuring GKE health probes (liveness, readiness, startup). Don't use for generating K8s YAML manifests (use gke-manifest-generation) or disaster recovery and cluster backups (use gke-backup-dr).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-reliability/SKILL.md`

## gke-service-networking

Configures GKE edge networking, traffic routing, load balancing, and private service endpoints. Use when configuring Gateway API manifests, standard Ingress, Cloud Armor WAF security policies, Container-Native Load Balancing (NEGs), Private Service Connect (PSC), or Google-managed SSL certificates on GKE, and to troubleshoot Ingress and load-balancer 502/5xx errors, backend health-check failures, connection draining, and TLS/SSL policy enforcement. Don't use for core cluster IP planning, Dataplane V2 network policies, or node NAT egress (use gke-networking instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-service-networking/SKILL.md`

## gke-statefulset-without-probes

Audits, detects, and proposes fixes for GKE StatefulSets that are protected by a PodDisruptionBudget (PDB) but lack container readiness probes (GKE insight subtype PDB_STATEFULSET_WITHOUT_PROBES), causing replacement Pods to be counted as healthy before they are ready during voluntary disruptions. Use when asked to check, audit, or propose fixes for the PDB_STATEFULSET_WITHOUT_PROBES condition, missing readinessProbe configurations on PDB-protected GKE StatefulSets, or premature eviction of StatefulSet replicas during node pool upgrades or drains despite having a PDB. Don't use for StatefulSets missing a PDB (PDB_UNPROTECTED_STATEFULSET), PDBs that allow zero disruptions (PDB_UNPERMISSIVE), general probe and PDB setup unrelated to this condition (use gke-reliability), Pods stuck in Pending (use gke-workload-troubleshooting), ComputeClass configuration (use gke-compute-classes), manifest generation (use gke-manifest-generation), or cluster upgrade planning (use gke-upgrades).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-statefulset-without-probes/SKILL.md`

## gke-storage-troubleshooting

Diagnoses GKE persistent-storage failures — volume attach/mount errors (Regional PD on optimized VMs, fsGroup mount timeouts), disk-performance and node storage-pressure issues, slow-disk Pod-creation failures, volume-expansion problems, Local SSD / Hyperdisk Storage Pool creation errors, and Cloud Storage FUSE OOM. Use when Pods are stuck in ContainerCreating, volumes fail to attach or mount, or nodes report storage pressure. Don't use for routine storage provisioning or StorageClass/PVC authoring (see the gke-storage skill).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-storage-troubleshooting/SKILL.md`

## gke-storage

Manages GKE storage, including PVCs, PersistentVolumes, and Filestore. Use when configuring GKE storage or creating PVCs. For GCS FUSE mounts, use google-cloud-storage-fuse. For diagnosing storage failures (volume attach/mount errors, disk performance/node storage pressure, or Cloud Storage FUSE OOM), use gke-storage-troubleshooting. Don't use for database administration or replication strategies outside volume provisioning context.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-storage/SKILL.md`

## gke-unprotected-statefulset

Audits, detects, and proposes fixes for GKE StatefulSets that lack a matching PodDisruptionBudget (PDB) to prevent simultaneous Pod evictions during voluntary node drains (GKE insight subtype PDB_UNPROTECTED_STATEFULSET). Use when investigating the PDB_UNPROTECTED_STATEFULSET insight, checking whether GKE StatefulSets have a matching PDB, or proposing fixes for selector mismatches where an existing PDB does not match the StatefulSet's .spec.selector. Don't use for existing PDBs that allow zero disruptions or block node drains (PDB_UNPERMISSIVE), general probe and PDB setup unrelated to this insight (use gke-reliability), upgrade planning (use gke-upgrades), Pods stuck in Pending (use gke-workload-troubleshooting), node autoscaling or capacity stockouts (use gke-cluster-autoscaler), ComputeClass configuration (use gke-compute-classes), or general Kubernetes manifest generation (use gke-manifest-generation).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-unprotected-statefulset/SKILL.md`

## gke-upgrades

Plans, executes, and validates Google Kubernetes Engine (GKE) cluster upgrades and maintenance operations for both Standard and Autopilot clusters. Produces upgrade plans, pre/post-upgrade checklists, maintenance runbooks with gcloud commands, release channel strategy, and troubleshooting guides. Handles node pool upgrade strategies (surge, blue-green), version compatibility, PDB management, and workload-specific concerns (stateful, GPU, operators). Use this skill whenever the user mentions GKE upgrades, Kubernetes version bumps, node pool maintenance, GKE patching, cluster version management, release channel selection, maintenance windows, surge upgrades, stuck upgrades, or any GKE lifecycle management task — even casual mentions like "we need to upgrade our clusters" or "plan our next GKE maintenance" or "our upgrade is stuck." Don't use for GKE cluster creation, application onboarding, general networking/routing setup, or security policy configurations (use gke-basics or relevant GKE skills instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-upgrades/SKILL.md`

## gke-workload-identity

Configures and diagnoses Workload Identity Federation for GKE authentication failures for Pods (403 "iam.serviceAccounts.getAccessToken" / permission denied, "could not find default credentials", or GKE metadata server unreachable) by verifying cluster and node-pool Workload Identity configuration, the Kubernetes ServiceAccount (KSA) to IAM binding (direct principal binding and legacy Google ServiceAccount impersonation), target-resource IAM roles, and gke-metadata-server health. Use when setting up KSA/GSA bindings (`roles/iam.workloadIdentityUser`, `iam.gke.io/gcp-service-account`) or when a Pod cannot authenticate to Google Cloud APIs. Don't use for in-cluster Kubernetes RBAC errors (API-server authorization), general workload crashes (use gke-workload-troubleshooting), or Pod Security Standards and NetworkPolicies (use gke-workload-security).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-workload-identity/SKILL.md`

## gke-workload-scaling-troubleshooting

Diagnoses GKE HorizontalPodAutoscaler (HPA) failures — metrics showing as <unknown>, FailedGetResourceMetric / FailedGetScale / FailedComputeMetricsReplicas events, missing Pod resource requests, custom/external metrics-pipeline breakage (FailedGetExternalMetric / FailedGetCustomMetric, unavailable metrics adapter, control-plane firewall blocking the adapter), HPA that won't scale up or down (tolerance / stabilization window / unavailable rate metrics), scale-to/from-zero problems, and slow HPA reaction on large clusters. Use when an HPA isn't scaling a workload as expected or reports metric errors. Don't use for configuring or authoring new HPA/VPA objects or scaling best practices (see the gke-workload-scaling skill), or for Cluster Autoscaler / node-pool sizing.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-workload-scaling-troubleshooting/SKILL.md`

## gke-workload-scaling

Manages scaling for GKE workloads using HPA and VPA. Use when configuring Horizontal Pod Autoscaler (HPA), configuring Vertical Pod Autoscaler (VPA), or applying best practices for GKE workload autoscaling. Do not use for cluster-level autoscaling (Cluster Autoscaler), static cluster sizing, or configuring node-level machine styles directly.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-workload-scaling/SKILL.md`

## gke-workload-security

Audits, configures, and hardens workload-level security controls for Google Kubernetes Engine (GKE) applications and namespaces. Covers running security audits (`audit_cluster.sh`), enforcing Network Policies (default-deny and Dataplane V2 logging), isolating high-risk pods inside GKE Sandbox (`gVisor`), enforcing Pod Security Standards (`restricted` labeling) and pod securityContext, and mounting Secret Manager secrets via CSI (`SecretProviderClass`). Use when auditing workload security posture, isolating namespaces, applying pod security standards, or configuring network policies and secret volume mounts. Don't use for Workload Identity (use gke-workload-identity), cluster-wide control plane security, RBAC hardening, Binary Authorization, Shielded Nodes, or enabling platform-level GKE add-ons (use gke-platform-security instead).

`/data/data/com.termux/files/home/.config/opencode/skills/gke-workload-security/SKILL.md`

## gke-workload-troubleshooting

Diagnoses GKE workload failures (CrashLoopBackOff, OOMKilled, ImagePullBackOff, Pending, etc.) via logs and events. Use when pods fail to start or crash repeatedly. Don't use for GKE cluster infrastructure provisioning, node pool creation, or non-Kubernetes Google Cloud services.

`/data/data/com.termux/files/home/.config/opencode/skills/gke-workload-troubleshooting/SKILL.md`

## godot-patterns

Idiomatic Godot 4 GDScript patterns - static typing, scene and node design, signals, resources, autoloads, input, and lifecycle safety. Use when writing or reviewing GDScript, designing scenes, or deciding where game state should live.

`/data/data/com.termux/files/home/.config/opencode/skills/godot-patterns/SKILL.md`

## godot-testing

Testing Godot 4 GDScript projects - a zero-dependency headless check scene, gdUnit4 and GUT suites, scene-runner tests, signal assertions, and CI commands. Use when adding tests to a Godot project, setting up CI, or proving a change did not break the game.

`/data/data/com.termux/files/home/.config/opencode/skills/godot-testing/SKILL.md`

## golang-patterns

Idiomatic Go patterns, best practices, and conventions for building robust, efficient, and maintainable Go applications. Use when writing or reviewing Go code and idiomatic structure or conventions are in question.

`/data/data/com.termux/files/home/.config/opencode/skills/golang-patterns/SKILL.md`

## golang-testing

Go testing patterns including table-driven tests, subtests, benchmarks, fuzzing, and test coverage. Follows TDD methodology with idiomatic Go practices. Use when writing Go tests — table-driven cases, subtests, benchmarks, fuzzing, or coverage.

`/data/data/com.termux/files/home/.config/opencode/skills/golang-testing/SKILL.md`

## google-ads-api-account-diagnostics

Diagnoses Google Ads account performance issues via the public Google Ads API (GAQL) and the Google Ads MCP Server, including conversion loss (value or volume), low lead flow/volume, and lost impression share (opportunities) due to ad rank, bids, or budgets. Use when troubleshooting sudden performance drops, analyzing campaign impression share metrics, investigating low lead flow, or searching for bidding and budget constraints through the Google Ads MCP Server. Don't use for setting up new campaigns, uploading conversion events directly, general Google Mobile Ads SDK integration issues (use google-mobile-ads-get-started instead), or workflows that do not target the public Google Ads API.

`/data/data/com.termux/files/home/.config/opencode/skills/google-ads-api-account-diagnostics/SKILL.md`

## google-ads-api-mcp-setup

Guides developers through installing and configuring the official open-source Google Ads MCP Server (local stdio or Cloud Run HTTP). Use when a user wants to connect an AI assistant (such as Antigravity, Gemini CLI, Claude, or Cursor) to Google Ads for reporting, metadata discovery, and guarded asset, video upload, and label mutations. Don't use for writing Google Ads API client-library or raw REST code (use google-ads-api-quickstart instead) or for diagnosing account performance issues once MCP is configured (use google-ads-api-account-diagnostics instead).

`/data/data/com.termux/files/home/.config/opencode/skills/google-ads-api-mcp-setup/SKILL.md`

## google-ads-api-quickstart

Guides developers through Google Ads API quickstart: credential setup, choosing from 6 client libraries/REST, configuring environments, and running a "retrieve campaigns" script. Troubleshoots common setup errors: USER_PERMISSION_DENIED, login_customer_id issues, and CLOUD_PROJECT_NOT_APPROVED_FOR_PRODUCTION (a Google Cloud project with Test access calling a production account). Use this skill when: - The user asks how to get started with the Google Ads API. - The user needs to set up Google Ads API access in a Google Cloud project or OAuth credentials. - The user wants to write a quickstart/example script for Google Ads. - The user encounters errors like USER_PERMISSION_DENIED, CLOUD_PROJECT_NOT_APPROVED_FOR_PRODUCTION, or the legacy DEVELOPER_TOKEN_NOT_APPROVED.

`/data/data/com.termux/files/home/.config/opencode/skills/google-ads-api-quickstart/SKILL.md`

## google-ads-ios-app-promotion-developer

Routes and executes native iOS deep linking, URL routing, and Google Analytics for Firebase (GA4F) conversion tracking tasks in Swift and Objective-C. Use when implementing iOS Universal Links or custom URL schemes, validating or generating Apple App Site Association (AASA) files, configuring Associated Domains, matching URLs against routing patterns, verifying deep links on the iOS Simulator, or setting up, updating, and instrumenting the native iOS Firebase Analytics SDK in Swift or Objective-C (screen views, online sales, ecommerce, or conversion events). Strictly native iOS only — don't use or load for Android, web frontend routing, Flutter, Dart, React Native, Unity, Cordova, Capacitor, or Xamarin/.NET MAUI.

`/data/data/com.termux/files/home/.config/opencode/skills/google-ads-ios-app-promotion-developer/SKILL.md`

## google-agents-cli-onboarding

Onboarding entrypoint for agents-cli on Google Cloud (Gemini Enterprise Agent Platform). It should be used when the user wants to "create a new agent", "develop an agent", "build an agent using ADK", "build an agent using LangChain, LangGraph, or the Claude Agent SDK", "run the agent locally", "debug agent code", "test an agent", "evaluate an agent", "deploy an agent", "publish an agent", "monitor an agent", or needs the end-to-end production agent development lifecycle.

`/data/data/com.termux/files/home/.config/opencode/skills/google-agents-cli-onboarding/SKILL.md`

## google-analytics-admin-api-basics

Manages Google Analytics account and property settings, enables the Analytics Admin API via the Cloud CLI, lists accounts and properties, and manages data streams, custom dimensions, conversion events, and integrations. Use when you need to programmatically configure Google Analytics accounts, provision properties, manage data retention, configure Measurement Protocol secrets, or manage Firebase and Google Ads links.

`/data/data/com.termux/files/home/.config/opencode/skills/google-analytics-admin-api-basics/SKILL.md`

## google-analytics-data-api-basics

Manages Google Analytics reporting data, enables the Analytics Data API via the Cloud CLI, and creates reports using the Google Analytics Data API (v1beta). Use when you need to interact with Google Analytics properties, run customized analytics reports, query metrics (like activeUsers, screenPageViews) and dimensions (like city, date), check metrics and dimensions compatibility, or verify API enablement. Don't use for Google Analytics Admin API operations (e.g., creating properties, managing users) or for front-end tracking installation.

`/data/data/com.termux/files/home/.config/opencode/skills/google-analytics-data-api-basics/SKILL.md`

## google-cicd-deploy

Use this skill when requested to deploy an application to Google Cloud (GCS, Cloud Run, GKE) or when analyzing an application to determine the best deployment target. **Why**: This skill enforces mandatory security protocols, specifically secret scanning, and guides the selection of the optimal deployment workflow, preventing security risks and inefficient resource use. Activation ensures compliance with these standards and best practices. DO NOT use when designing multi-stage CI/CD pipeline architectures (use `google-cicd-pipeline-design`), managing Cloud Deploy multi-environment release progressions or canary rollouts (use `google-cicd-release-orchestration`), or provisioning infrastructure with Terraform HCL (use `google-cicd-terraform`).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cicd-deploy/SKILL.md`

## google-cicd-pipeline-design

Use this skill to design and implement a Google Cloud based CI/CD pipeline. This skill encodes best practices for pipeline design, ensuring proper pattern selection and implementation. You MUST activate this skill when tasked with building a pipeline, designing architecture on GCP, or migrating pipelines. DO NOT use for one-off direct application deployments without a CI/CD pipeline (use `google-cicd-deploy`), standalone Cloud Deploy release promotions or rollbacks on an existing pipeline (use `google-cicd-release-orchestration`), or standalone Terraform HCL authoring and state troubleshooting (use `google-cicd-terraform`).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cicd-pipeline-design/SKILL.md`

## google-cicd-release-orchestration

Use this skill when you need to design Cloud Deploy delivery pipelines or manage releases for applications deploying to Cloud Run or Google Kubernetes Engine (GKE). This skill encodes best practices for multi-environment deployment, deployment strategies (like canary), and release management (including rollbacks and automations). Always activate this skill for these tasks to ensure robust and consistent configuration. DO NOT use for single-step direct deployments to Cloud Storage, Cloud Run, or GKE without Cloud Deploy (use `google-cicd-deploy`), end-to-end CI/CD source-to-build trigger architecture design (use `google-cicd-pipeline-design`), or Terraform HCL infrastructure provisioning (use `google-cicd-terraform`).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cicd-release-orchestration/SKILL.md`

## google-cicd-terraform

Architect, provision, and troubleshoot infrastructure on Google Cloud using Terraform. This skill ensures best practices like GCS backend usage and least-privilege IAM are followed. Enforces Google's Cloud Foundation Fabric patterns and rigorous validation protocols to ensure secure, idempotent, and scalable deployments across environments. Activate when the user requests infrastructure changes, pipeline design involving Terraform, or debugging Terraform issues. DO NOT use when deploying application code or container images directly via `gcloud` or `kubectl` without Terraform (use `google-cicd-deploy`), designing high-level CI/CD architecture before choosing an IaC tool (use `google-cicd-pipeline-design`), or managing Cloud Deploy releases and rollouts via `clouddeploy.yaml` (use `google-cicd-release-orchestration`).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cicd-terraform/SKILL.md`

## google-cloud-filestore-auditing

Audits Filestore instances on Google Cloud across projects for disaster recovery readiness (missing or stale backups), security access governance (overly permissive NFS export rules, 0.0.0.0/0 exposure, missing ROOT_SQUASH), and reliability compliance (Physical Zone Isolation PZI and Physical Zone Separation PZS). Use when assessing storage health posture, auditing NFS export permissions, identifying unprotected file shares, or validating zone failure domains. Don't use for Cloud Storage buckets, Persistent Disk, or NetApp Volumes.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-filestore-auditing/SKILL.md`

## google-cloud-filestore-autoscale

Inspects Filestore capacity and utilization on Google Cloud, evaluates storage scaling rules, and performs capacity autoscaling (scale UP for low free space or scale DOWN for cost optimization). Use when monitoring Filestore instance headroom, resizing instance shares, configuring automated growth/shrink thresholds (custom thresholds apply globally across projects in session memory), or preventing out-of-space outages. Don't use for Cloud Storage (GCS) buckets, Persistent Disk block storage, or NetApp Volumes.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-filestore-autoscale/SKILL.md`

## google-cloud-filestore-log-troubleshooting

Diagnoses and resolves Filestore client mount failures on Google Cloud, permission errors (EACCES), and network timeouts (ETIMEDOUT). Use when an NFS mount hangs or fails from a Compute Engine VM, GKE pod, Cloud Run service, or Vertex AI workload, when `mount.nfs` reports "Connection timed out" or "access denied by server", when checking whether VPC ingress firewall rules or `nfsExportOptions` allow a client IP, or when a previously working Filestore share suddenly stops mounting after an administrative change. Don't use for Cloud Storage (GCS) buckets, Persistent Disk, or Cloud NetApp Volumes, and don't use for Filestore capacity scaling or backup and export-policy auditing.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-filestore-log-troubleshooting/SKILL.md`

## google-cloud-filestore-nfs-browser

Inspects, searches, and reads files and POSIX metadata on Filestore (NFS) instances on Google Cloud without local NFS client packages or root privileges. Use when browsing Filestore shares, searching files, reading remote logs, or inspecting file attributes; don't use for Cloud Storage buckets, Cloud NetApp Volumes, Persistent Disks, or modifying/deleting files.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-filestore-nfs-browser/SKILL.md`

## google-cloud-global-frontend-configuration

Guides agents through a 6-step discovery process to design and deploy Google Cloud global external Application Load Balancers with Cloud CDN, Cloud Armor, and Service Extensions, mapping workload requirements to best-practice configurations. Use when: - Designing, configuring, or deploying a Google Cloud global external Application Load Balancer, Cloud CDN, Cloud Armor WAF, or Service Extensions. - Discovering existing Google Cloud resources (Cloud Storage, MIGs, GKE, Cloud Run) to use as backends. - Generating production-grade Terraform HCL or gcloud CLI scripts for global external Application Load Balancers. - Actuating deployments via Infrastructure Manager or bash scripts, including IAM pre-checks. - Detecting, analyzing, or reconciling configuration drift on deployed global external Application Load Balancers. Don't use for: - Non-Google Cloud load balancing or security configurations. - Purely regional or internal load balancing setups (unless part of a hybrid/failover global design).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-global-frontend-configuration/SKILL.md`

## google-cloud-networking-observability

Investigates Google Cloud networking issues using Google Cloud logs, metrics, and control-plane diagnostics. Use when troubleshooting Cloud Load Balancing, Cloud CDN (caching, Signed URLs, backend buckets), Certificate Manager and SSL certificates, Cloud DNS (zones, policies, routing, DNSSEC, query logs), Google Cloud Armor, Cloud NGFW policies, Secure Web Proxy and TLS inspection, VPC Flow Logs, Private Service Connect (PSC endpoints, service attachments, NAT subnets, global access), VPC routing, Policy-Based Routes, Private Google Access, VPC Network Peering, Shared VPC, Cloud NAT, Network Connectivity Center (NCC), VPC firewall rules and logging, Cloud IDS and threat logs, Cloud VPN, Cloud Router BGP, Path MTU blackholes, guest OS connectivity bisection, latency/RTT, or Connectivity Tests. Don't use for standalone VM or guest OS administration unrelated to Google Cloud connectivity, or non-networking tasks.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-networking-observability/SKILL.md`

## google-cloud-recipe-auth

Provides expert guidance on Identity and Access Management (IAM) and authenticating and authorizing to Google Cloud services and APIs, covering human users, service identities, Application Default Credentials (ADC), and best practices for secure access.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-recipe-auth/SKILL.md`

## google-cloud-recipe-foundation-builder

Deploys a baseline landing zone foundation for a Google Cloud Organization, establishing security guardrails using Organization Policies, resource hierarchy folders and projects, billing association, and centralized logging and monitoring. Deploys Google Cloud's recommended security controls and architecture. Use when setting up a new Google Cloud Organization or establishing a secure, enterprise-grade landing zone foundation. Don't use for individual project onboarding (use google-cloud-recipe-onboarding or product-specific skills instead).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-recipe-foundation-builder/SKILL.md`

## google-cloud-recipe-onboarding

Guides a developer's first steps on Google Cloud, covering account creation, billing setup, project management, and deploying a first resource. Use when a new developer wants to initialize their first Google Cloud project, configure billing, and verify deployment. Don't use for enterprise organization setup (use Google Cloud Setup guided flow for that instead). Don't use for complex multi-project architectures.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-recipe-onboarding/SKILL.md`

## google-cloud-release-radar

Tracks, queries, and summarizes official Google Cloud release notes across 360+ products and curated product bundles using a customizable watchlist. Use when the user asks what shipped recently in Google Cloud, wants to check release notes, deprecations, security bulletins, or breaking changes for specific services or curated bundles, or wants to set up, add, remove, or view products on their release watchlist. Don't use when deploying infrastructure, troubleshooting runtime errors, or writing product release notes for internal codebases.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-release-radar/SKILL.md`

## google-cloud-scc-query

Queries and retrieves active security findings, external exposures, toxic combinations, vulnerabilities, threats, and sensitive data risks from Security Command Center on Google Cloud. Use when retrieving details for a security finding by its name, validating finding scope (e.g., verifying findingClass is TOXIC_COMBINATION, VULNERABILITY, EXTERNAL_EXPOSURE, or THREAT), or fetching finding details for triage. Don't use to draft remediations, apply patches, or execute configurations.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-scc-query/SKILL.md`

## google-cloud-scc-remediation

Remediates Google Cloud Security Command Center findings, including IAM permission fixes, cloud resource misconfigurations, vulnerabilities, and Toxic Combinations. Use when asked to fix, remediate, or mitigate a Security Command Center finding or address attack paths. Don't use for general IAM policy querying without a Security Command Center finding. For runtime threat detections, this skill provides containment and investigation guidance rather than automated configuration fixes.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-scc-remediation/SKILL.md`

## google-cloud-slo-alert-configuration

Configures Cloud Monitoring PromQL-based Service Level Objective (SLO) alerting policies on Google Cloud for resources registered in App Hub or individually specified. Generates Terraform output. Use when the user asks to configure an SLO or Service Level Objective. Don't use for standard alerting policies.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-slo-alert-configuration/SKILL.md`

## google-cloud-solution-agentic-ai-bidirectional-streaming

Guides agents to interactively discover customer requirements for live, bidirectional multi-agent AI systems that process continuous streams of multimodal data for real-time technical guidance and safety monitoring. Generates a custom Google Cloud solution that uses opinionated best practices and architecture guidance. Use when users need agentic assistance to design and create a multi-product solution in the cloud for live bidirectional multimodal streaming workloads. Don't use for simple text-based chat applications or workloads without real-time streaming requirements.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-agentic-ai-bidirectional-streaming/SKILL.md`

## google-cloud-solution-agentic-ai-borderless-data-lakehouse

Discovers requirements and designs a borderless open data lakehouse using Lakehouse for Apache Iceberg and BigQuery data agents. Use when architecting multi-cloud storage infrastructure (Cloud Storage, AWS S3, Azure Blob), establishing ingestion and AI serving subsystems, configuring Cross-Cloud Interconnect, or deploying Gemini Enterprise Agent Platform and BigQuery data agents. Don't use for single-cloud data warehouses, or when the focus is on Knowledge Catalog metadata governance and Spark-driven IDE analytics workflows (use google-cloud-solution-agentic-analytics-spark-knowledge-catalog instead).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-agentic-ai-borderless-data-lakehouse/SKILL.md`

## google-cloud-solution-agentic-ai-data-science-workflow

DEPRECATED. Use the google-cloud-solution-agentic-analytics-spark-knowledge-catalog skill instead.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-agentic-ai-data-science-workflow/SKILL.md`

## google-cloud-solution-agentic-analytics-spark-knowledge-catalog

Discovers requirements and designs an end-to-end governed agentic analytics solution using Knowledge Catalog and Managed Service for Apache Spark (Lightning Engine). Use when designing data science and analytics workflows across structured and unstructured distributed data (including in S3, Azure Blob, AlloyDB, and Iceberg), establishing metadata governance with Knowledge Catalog aspect types, or grounding agentic IDEs (VS Code, Antigravity) by using the Google Cloud Data Agent Kit. Don't use for provisioning borderless data lakehouse infrastructure (use google-cloud-solution-agentic-ai-borderless-data-lakehouse instead).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-agentic-analytics-spark-knowledge-catalog/SKILL.md`

## google-cloud-solution-architecture

Interactively discovers requirements and designs holistic, multi-product system architectures, solution blueprints, and deployment recommendations for complex workloads on Google Cloud. Use when designing end-to-end cloud solutions, selecting and integrating Google Cloud services, generating architecture diagrams, or conducting requirements discovery for new cloud workloads or migrations. Don't use for single-product tasks (use product-specific skills), initial onboarding or authentication (use google-cloud-recipe-*), Well-Architected Framework reviews or audits (use google-cloud-waf-*), or workloads covered by specialized solution skills.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-architecture/SKILL.md`

## google-cloud-solution-build-deploy-agents

Designs, builds, and deploys AI agents or multi-agent systems on Google Cloud. Provides an interactive workflow to gather requirements, recommend a tailored architecture, and generate deployment instructions. Use when designing or implementing agentic systems on Google Cloud. Don't use for general Google Cloud solution architecture (use google-cloud-solution-architecture instead) or for narrow tasks targeting a single product without agent context.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-build-deploy-agents/SKILL.md`

## google-cloud-solution-event-driven-decoupling

Decouples tightly coupled services or monoliths with Google Cloud Pub/Sub so services scale and fail independently, using Go reference implementations adaptable to Java, Python, Node.js, and other stacks. Use when breaking apart synchronous chains, defining transaction boundaries, bulkheads, and Transactional Outbox or post-commit publishing; sizing Pub/Sub topics, subscription filters, dead-letter policies, backoff, 10 MB Cloud Storage claim-check, or database-bounded flow control; building idempotent consumers with ack/nack/quarantine handling, SIGTERM draining, GKE HPA, Cloud Run push, Eventarc, or Cloud Run functions (--retry); or instrumenting OpenTelemetry W3C Trace Context across HTTP, gRPC, and Pub/Sub with Cloud Trace OTLP export and Cloud Logging correlation. Don't use for querying existing traces (use cloud-trace-querying), Kafka or non-Google brokers, or orchestration engines such as Workflows or Managed Service for Apache Airflow.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-event-driven-decoupling/SKILL.md`

## google-cloud-solution-graph-ml

Orchestrates end-to-end Graph Machine Learning (GNN) solutions on Google Cloud, integrating Knowledge Catalog discovery (Dataplex, Collibra), BigQuery and Spanner Property Graph staging and readiness auditing, Distributed Graph Flow (dgf) pipeline synthesis, and Colab Enterprise training. Use when evaluating graph vs. tabular ML, staging enterprise sources (Drive, SharePoint, Salesforce, CSVs) into graphs, mapping ontologies and auditing foreign-key joins, super-hubs, or feature leakage, designing temporal splits and DGF GNN models, running multi-hop sampling on Dataflow or high-memory VMs, generating Colab Enterprise notebooks, or diagnosing GNN lift and Vizier tuning. Don't use for standalone Spanner Graph schema design, relational-to-graph migration, or GQL query tuning without ML (use spanner-graph-schema-best-practices, spanner-relational-to-graph, or spanner-graph-query-tuning), or non-graph tabular BigQuery ML (use bigquery-ai-ml).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-graph-ml/SKILL.md`

## google-cloud-solution-guided-gke-ai-migration

Guides the migration of existing AI workloads (Cloud Run, Gemini API, Gemini Enterprise Agent Platform) to self-hosted GKE inference using gcloud and kubectl. Use when the user has an existing AI inference workload (on Cloud Run, the Gemini API, Gemini Enterprise Agent Platform, or a custom VM) and wants to move it to self-hosted inference on GKE, or asks follow-up questions during such a migration (hardware sizing, model staging, manifest generation, validation, traffic cutover). DO NOT use for brand new GKE inference deployments with no existing workload to migrate (use gke-inference instead). DO NOT use if the user intends to automate the migration via the Gemini Cloud Assist MCP server.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-guided-gke-ai-migration/SKILL.md`

## google-cloud-solution-hybrid-search-alloydb

Discovers requirements and generates architectural, design, and deployment guidance for dynamic hybrid search systems by combining semantic search and keyword search. Optimized for AlloyDB hybrid search use cases in Google Cloud. Use when users need vector search combined with structured SQL filtering, faceted attributes, semantic reranking, in-database AI validation, or serverless hosting across transactional relational databases, analytical data warehouses, or managed database engines. DON'T use this skill for simple keyword-only search, or when a standalone non-relational vector database is required.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-hybrid-search-alloydb/SKILL.md`

## google-cloud-solution-multi-agent-security

Designs, deploys, and secures Google Cloud Agent Gateway solutions. Use when the user needs to configure multi-agent security, ingress (CLIENT_TO_AGENT), or egress (AGENT_TO_ANYWHERE) patterns involving Model Armor, IAP, and Agent Registry. Don't use for general Cloud Load Balancing or basic VPC setup not related to Agent Gateways.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-multi-agent-security/SKILL.md`

## google-cloud-solution-n-tier-serverless-web-app

Assists in designing and implementing secure n-tier serverless web applications and microservices on Google Cloud. Use when users need architecture designs, security checklists, Terraform code, or deployment guidance for multi-tier serverless apps, regional data residency / European sovereignty compliance, zero-trust private VPC networking, or Private Service Connect. Don't use for VM, GKE, or non-Google Cloud architectures.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-n-tier-serverless-web-app/SKILL.md`

## google-cloud-solution-rag-enterprise-search-gke-sqldb

Discovers requirements, and generates architectural, design, and deployment guidance for a retrieval-augmented generation (RAG)-capable enterprise search system in Google Cloud. Use when users need a vector-enabled SQL database as the store and index for the embedding vectors, an open model and open-source inferencing framework, and Kubernetes containers to host all the application components. DON'T use this skill for fully-managed RAG, or SaaS search services, or when a non-SQL vector database is required.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-rag-enterprise-search-gke-sqldb/SKILL.md`

## google-cloud-solution-telco-dtwin-readiness

Conducts Initial Discovery, SDO Domain Alignment (ITU-T Y.3090, TM Forum IG1488 / IG1218 / IG1280, 3GPP TS 28.541 / 28.658 / 28.552, O-RAN, IETF RFC 8345 / 9552, OpenConfig, ITU-T G.8275.1), and 7-Pillar Upstream Data Readiness Assessments across Greenfield, Brownfield Raw, and Brownfield Curated Google Cloud telco estates. Use when exploring digital twin capabilities, classifying a CSP Network Digital Twin scope, mapping multi-vendor RAN/Transport/Optical/5GC/OSS systems, prescribing upstream data acquisition Bills of Materials, auditing BigQuery/GCS schemas for cross-domain stitchability (Bridges 1-4), writing in-situ SQL remedies, or enforcing FCC CPNI / GDPR privacy gates. Don't use for generating premature Spanner Graph or BigQuery Graph CREATE PROPERTY GRAPH DDL, authoring Dataflow streaming pipelines, or building GraphFlow (dgf) GNN models.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-solution-telco-dtwin-readiness/SKILL.md`

## google-cloud-storage-basics

Stores, retrieves, and manages data as objects in Cloud Storage on Google Cloud (also known colloquially as GCS) buckets. Use when you need to interact with Cloud Storage — set up a Storage MCP server (remote or local Toolbox), create or configure buckets, upload, download, stream, or transfer data, organize objects with folders, generate signed URLs, control access (IAM, ACLs, public access prevention), set storage classes (Standard, Nearline, Coldline, Archive), manage lifecycle and cost, protect data (versioning, CMEK, retention, Bucket Lock, holds, soft delete), host static websites, trigger Pub/Sub notifications, mount buckets (gcsfuse), or optimize performance. Covers gcloud storage / gsutil, JSON/XML APIs, client libraries, Terraform, and Cloud Storage MCP servers. Don't use for generic MCP setup that doesn't mention Cloud Storage, other MCP servers, block storage (Persistent Disk), BigQuery, or databases (Cloud SQL, Spanner, Bigtable, Firestore).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-storage-basics/SKILL.md`

## google-cloud-storage-bucket-architect

Creates Cloud Storage on Google Cloud (also known colloquially as GCS) buckets. Analyzes the workload (sensitive data, media hosting, ingestion, web hosting, archiving, backup, logging, analytics, AI/ML, or general-purpose), validates project-level security settings, and designs a secure-by-default, cost-effective configuration (location, storage class, uniform bucket-level access, public access prevention, soft delete, lifecycle) before creating it. Use whenever a user wants to create, make, set up, provision, or spin up a bucket, or needs object storage for an app, service, pipeline, or dataset — even a "simple" or "default" bucket, or when bucket creation is one step in a larger workflow. Outputs or executes the creation via gcloud, the JSON/REST API, Terraform, or SDK client libraries (C++, Java, Python, Go). Don't use for anything other than creating new buckets — for uploads, downloads, access changes, or reconfiguring existing buckets, use google-cloud-storage-basics.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-storage-bucket-architect/SKILL.md`

## google-cloud-storage-diagnostic

Troubleshoots and diagnoses Cloud Storage on Google Cloud (also known colloquially as GCS) access and permission denials (403 Permission Denied or Insufficient Permission) and access control conflicts. Use whenever a user encounters or asks to analyze a 403 error on a bucket or object - including analysis-only questions where no commands are run - or needs help with IAM bindings, fine-grained ACLs, Uniform Bucket-Level Access (UBLA), getIamPolicy inspection denials and least-privilege inspection roles, browser storage.cloud.google.com Cookieauth and Data Access Audit Logging conflicts, Signed URL SignatureDoesNotMatch errors, VPC Service Controls (VPC-SC) perimeters, explicit IAM Deny policies, Bucket IP Filtering, Requester Pays, Retention Policy locks, Compute Engine VM access scopes, Application Default Credentials (ADC) mismatches, recursive delete permissions, or recreated service accounts. Don't use for creating buckets, routine uploads/downloads, proactive security audits, or Cloud Storage FUSE mounts.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-storage-diagnostic/SKILL.md`

## google-cloud-storage-fuse

Mounts Cloud Storage buckets on Google Cloud as a POSIX file system with Cloud Storage FUSE (gcsfuse). Use when interacting with gcsfuse or Cloud Storage FUSE mounts: decide whether FUSE, native gs:// reads, or Filestore/Managed Lustre fits a workload, deploy tuned mounts on GKE, Compute Engine, or Cloud Run, enable and size file, stat, and list caches, tune mount flags (--implicit-dirs) or config files, apply workload profiles, keep ML checkpointing safe (rename atomicity, hierarchical namespace/HNS, close-time finalization, concurrent writers), or diagnose slow training, low throughput, or bill spikes with gcsfuse metrics. Covers mount semantics, gcsfuse CLI and configs, GKE gcsfuse CSI driver (Workload Identity principal:// bindings, profile StorageClasses, sidecar sizing), and Cloud Run volume mounts. Don't use for bucket administration without a mount (google-cloud-storage-basics) or POSIX shared file systems (Filestore, Managed Lustre; use gke-storage).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-storage-fuse/SKILL.md`

## google-cloud-waf-cost-optimization

Evaluates Google Cloud workloads for cost efficiency and FinOps alignment using the Google Cloud Well-Architected Framework Cost Optimization pillar. Use when the user asks to analyze Google Cloud spend, reduce cloud bills, rightsize resources (for example, Compute, GKE, Storage, Databases), evaluate discount options (for example, CUDs, SUDs, Spot VMs), or eliminate idle capacity. Do not use for standalone product pricing lookups or non-cost architecture design.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-waf-cost-optimization/SKILL.md`

## google-cloud-waf-operational-excellence

Generates operational guidance for CI/CD deployment pipelines, observability, monitoring, logging, and incident management on Google Cloud based on the design principles and recommendations in the Operational Excellence pillar of the Google Cloud Well-Architected Framework (WAF). Use when the user asks about operations-related topics like capacity management, change management, incident and problem management, configuration management, deployment automation using infrastructure as code (IaC), or operational health checks for Google Cloud workloads.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-waf-operational-excellence/SKILL.md`

## google-cloud-waf-performance-optimization

Generates performance-focused guidance for Google Cloud workloads based on the design principles and recommendations in the Performance Optimization pillar of the Google Cloud Well-Architected Framework (WAF). Use this skill to evaluate a workload, identify performance requirements, and provide actionable recommendations for resource allocation, modular design, and elasticity.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-waf-performance-optimization/SKILL.md`

## google-cloud-waf-reliability

Evaluates, designs, and improves the reliability, resilience, availability, fault tolerance, and disaster recovery (DR) of Google Cloud workloads based on the design principles and recommendations in the Reliability pillar of the Google Cloud Well-Architected Framework. Use when the user asks about reliability-related topics like workload uptime, designing for high availability (HA) or DR, setting and meeting RTO/RPO targets, SRE best practices, backup strategies, multi-region failover, or fault-tolerant architecture on Google Cloud. Don't use for other Well-Architected Framework pillars such as Cost Optimization, Operational Excellence, or Security, or for hands-on resource deployment and live incident troubleshooting.

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-waf-reliability/SKILL.md`

## google-cloud-waf-security

Evaluates Google Cloud workloads and provides actionable recommendations for identity management, access control, permissions and roles, network and perimeter security, data security and encryption, security logging and threat detection, software supply chain hardening, AI security, data privacy, regulatory compliance, and cloud sovereignty. The recommendations are aligned with the Security, Privacy, and Compliance pillar of the Google Cloud Well-Architected Framework (WAF). Use when the user asks about firewall rules, zero trust, shared responsibility and shared fate, audit logging, security monitoring, threat mitigation, shift-left CI/CD security, Secure AI Framework (SAIF), data residency, or hardening Google Cloud resources. Don't use for other Well-Architected Framework pillars (Cost Optimization, Operational Excellence, Reliability, Performance Optimization, or Sustainability).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-waf-security/SKILL.md`

## google-cloud-waf-sustainability

Provides recommendations for environmental sustainability, carbon footprint reduction, and energy efficiency based on the Sustainability pillar of the Google Cloud Well-Architected Framework (WAF). Use when the user asks to assess, design, or optimize Google Cloud workloads for sustainability—including the shared responsibility model, selecting low-carbon regions (CFE%), reducing resource and AI/ML energy waste, designing efficient software and storage lifecycles, or measuring and tracking emissions using Google Cloud Carbon Footprint. Don't use for financial cost reduction (use google-cloud-waf-cost-optimization), latency and throughput tuning (use google-cloud-waf-performance-optimization), or high availability and disaster recovery (use google-cloud-waf-reliability).

`/data/data/com.termux/files/home/.config/opencode/skills/google-cloud-waf-sustainability/SKILL.md`

## google-mobile-ads-android-migrate-to-next-gen

Migrates Android applications from the old, legacy Google Mobile Ads (GMA) SDK (com.google.android.gms:play-services-ads) to the new GMA Next-Gen SDK (com.google.android.libraries.ads.mobile.sdk:ads-mobile-sdk). Provides comprehensive mapping tables for imports, classes, and method signatures to help determine migration steps. Use when migrating an existing Android codebase from the old, legacy GMA SDK to GMA Next-Gen SDK.

`/data/data/com.termux/files/home/.config/opencode/skills/google-mobile-ads-android-migrate-to-next-gen/SKILL.md`

## google-mobile-ads-banner

Provides instructions to implement, integrate, or configure Google Mobile Ads (GMA) banner ads in Android, iOS, or Unity mobile applications. Use when the task involves setting up banner ads in a mobile application. Don't use for other ad formats like interstitial or rewarded ads.

`/data/data/com.termux/files/home/.config/opencode/skills/google-mobile-ads-banner/SKILL.md`

## google-mobile-ads-get-started

Provides instructions for integrating the Google Mobile Ads (GMA) SDK. Use this skill when the user wants to get started with, install, integrate, set up, or configure the SDK for AdMob or Ad Manager, GMA Next-Gen SDK or mobile ads framework in an Android, iOS, or Unity application.

`/data/data/com.termux/files/home/.config/opencode/skills/google-mobile-ads-get-started/SKILL.md`

## google-mobile-ads-interstitial

Provides instructions for implementing, integrating, or configuring Google Mobile Ads (GMA) SDK interstitial ads in Android, iOS, or Unity mobile applications. Use when the task involves setting up interstitial ads. Don't use for "rewarded interstitial" ads.

`/data/data/com.termux/files/home/.config/opencode/skills/google-mobile-ads-interstitial/SKILL.md`

## google-mobile-ads-rewarded

Provides instructions for implementing, integrating, or configuring Google Mobile Ads (GMA) SDK rewarded ads in Android, iOS, or Unity mobile applications. Use when the task involves setting up rewarded ads. Don't use for "rewarded interstitial" ads.

`/data/data/com.termux/files/home/.config/opencode/skills/google-mobile-ads-rewarded/SKILL.md`

## google-mobile-ads-validate

Validates a project's Google Mobile Ads (GMA) SDK integration for iOS, Android, or Unity projects. Use when conducting a full pre-launch audit of an app that integrates GMA SDK or when validating any individual GMA SDK integration checks, such as when validating ad unit IDs and ad formats, SKAdNetwork IDs, mediation adapter SDK version compatibility, or ad preloading.

`/data/data/com.termux/files/home/.config/opencode/skills/google-mobile-ads-validate/SKILL.md`

## google-publisher-tag-migrate-to-setconfig

Migrates web publisher JavaScript and TypeScript code from deprecated Google Publisher Tag (GPT) setter and getter methods on googletag.pubads() and googletag.Slot to setConfig() and getConfig(). Use when auditing, updating, or refactoring GPT or googletag code in web scripts, ad wrappers, or frontend components to replace deprecated configuration APIs (such as setTargeting, clearTargeting, updateTargetingFromMap, collapseEmptyDivs, setCollapseEmptyDiv, enableSingleRequest, disableInitialLoad, enableLazyLoad, setSafeFrameConfig, setForceSafeFrame, setCategoryExclusion, clearCategoryExclusions, setVideoContent, setLocation, setCookieOptions, setRequestNonPersonalizedAds, or getTargeting). Don't use for non-GPT ad server integrations.

`/data/data/com.termux/files/home/.config/opencode/skills/google-publisher-tag-migrate-to-setconfig/SKILL.md`

## graph-flow-gnn

Builds, trains, evaluates, and saves Graph Neural Networks (GNNs) with Graph Flow (Distributed Graph Flow, the open-source dgf Python library), the JAX successor of TensorFlow GNN. Use when writing dgf code for node prediction (node classification or regression) or link prediction (recommendation, two-tower retrieval), loading a BigQuery or Spanner property graph into dgf, building or validating a dgf graph and schema from tables or CSV files, fixing feature semantics, train/validation splits, or label leakage, modeling temporal or dynamic graphs (snapshots, event logs, timeseries), analyzing feature importance, or assembling custom GNNs from dgf JAX/Flax layers. Don't use for Graph ML solution design on Google Cloud such as use-case fit, data discovery, ontology mapping, or readiness audits (use google-cloud-solution-graph-ml), graph queries or graph DDL without ML (SQL/GQL), or non-graph tabular ML.

`/data/data/com.termux/files/home/.config/opencode/skills/graph-flow-gnn/SKILL.md`

## grill-me

Engagement-intake interrogation — grill the operator one question at a time until the work is fully specified BEFORE any probe fires. Closes the gap where a vague scope or goal burns the engagement on out-of-scope assets and produces N/A submissions. Two intents: engagement-intake (bug-bounty or red-team — drives scope rules, accepted-impact list, crown-jewel/goal, auth material held, time budget, stop-conditions, and known out-of-scope traps into a complete scope.md + engagement brief, refusing to exit while a required field is blank) and skill-spec (interrogate a proposed new skill's trigger, in/out boundaries, provenance, and acceptance criteria before any SKILL.md is written). Pre-engagement only: it sets up the hunt, it does not stall the DO-NOT-STOP loop. Use at the very start of an engagement, before scaffolding or recon, or when an engagement or a skill idea feels underspecified. Hands off to recon/hunt or to skill authoring.

`/data/data/com.termux/files/home/.config/opencode/skills/grill-me/SKILL.md`

## grill-with-docs

A relentless interview to sharpen a plan or design, which also creates docs (ADR's and glossary) as we go.

`/data/data/com.termux/files/home/.config/opencode/skills/grill-with-docs/SKILL.md`

## grilling

Grill the user relentlessly about a plan, decision, or idea. Use when the user wants to stress-test their thinking, or uses any 'grill' trigger phrases.

`/data/data/com.termux/files/home/.config/opencode/skills/grilling/SKILL.md`

## handoff

Compact the current conversation into a handoff document for another agent to pick up.

`/data/data/com.termux/files/home/.config/opencode/skills/handoff/SKILL.md`

## hexagonal-architecture

Design, implement, and refactor Ports & Adapters systems with clear domain boundaries, dependency inversion, and testable use-case orchestration across TypeScript, Java, Kotlin, and Go services. Use when introducing or refactoring toward Ports and Adapters, or when domain logic has become entangled with I/O.

`/data/data/com.termux/files/home/.config/opencode/skills/hexagonal-architecture/SKILL.md`

## humanizer

Rewrite AI-sounding text so it reads like the writer without changing what it says. Use when editing or reviewing prose for AI tells: not-X-but-Y contrasts, one-line closers, staged openers, forced triads, dashes everywhere, inflated claims, sales language, stock AI words, bold labels, or filler.

`/data/data/com.termux/files/home/.config/opencode/skills/humanizer/SKILL.md`

## hunt-api-misconfig

Hunt API security misconfiguration — mass assignment, prototype pollution, HTTP verb tampering. Mass assignment: send {is_admin:true, role:admin, verified:true} on profile/account/reset endpoints — server blindly applies. JWT signature/crypto forging (alg:none, key confusion, kid/jku) is owned by hunt-jwt-crypto; this skill covers only non-crypto JWT handling. Prototype pollution: __proto__ injection in JSON merge / Object.assign / lodash _.merge → polluted prototype reaches sink (RCE in Node, XSS in browser). HTTP verb: GET-bypass-CSRF, X-HTTP-Method-Override, TRACE enabled. Detection: API responses with extra fields, JWTs in headers (decode at jwt.io). CORS misconfiguration (reflect-any-origin, null origin, subdomain-regex bypass, postMessage) is owned by hunt-cors. Use when hunting API misconfigs, mass-assignment, prototype pollution (JWT crypto → hunt-jwt-crypto).

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-api-misconfig/SKILL.md`

## hunt-aspnet

Hunt ASP.NET-specific surface — ViewState deserialization (signed-only vs encrypted), machineKey recovery, dual-parser MAC-bypass anti-pattern, request-validator bypass, trace.axd/elmah.axd disclosure, load-balanced ViewState cross-node failures, SafeControl enumeration via reflection, customErrors mode=Off stack-trace leaks, classic Webforms .aspx/.asmx/.svc surface. Built for ASP.NET Webforms + WCF + SharePoint farms.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-aspnet/SKILL.md`

## hunt-ato

Hunt account takeover taxonomy — 9 distinct paths to ATO, plus chains. Paths: (1) password reset flaws (host-header injection redirects token, predictable/numeric token, Referer leak, no-expiry/reuse), (2) email change without re-auth, (3) OAuth account-link CSRF, (4) MFA bypass (per hunt-mfa-bypass), (5) session fixation, (6) JWT manipulation (forge token to another identity; crypto details → hunt-jwt-crypto), (7) password change without step-up (chain with login timing/length oracle), (8) social-recovery / security-question brute-force, (9) SSO subdomain takeover at OAuth redirect_uri. Chains: cookie theft + password oracle + no step-up = persistent ATO; lax redirect_uri = auth-code theft; dangling-CNAME takeover at redirect_uri = ATO. Validate: demonstrate real takeover of test account B from attacker A's session; OOB/Collaborator confirm blind token-leak steps. Use when hunting ATO chains, testing password reset / email change / MFA / OAuth / session / JWT, or chaining primitives toward Critical.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-ato/SKILL.md`

## hunt-auth-bypass

Hunting skill for auth bypass vulnerabilities. Built from 12 public disclosures (5 cited report URLs) across SAML XSW / parser-differential (GitHub Enterprise CVE-2025-25291/25292), SAML signature stripping (Uber, Rocket.Chat, samlify CVE-2025-47949), SAML domain enforcement bypass via control characters (HackerOne 2024), partner-portal cross-IdP assertion reuse (Slack), WordPress XMLRPC bypassing SSO (Uber), JWT alg-confusion HS256/RS256 (Jitsi), JWT signature-validation skip (Linktree, Newspack), and token-audience confusion (Argo CD CVE-2023-22482). For standalone JWT signature/crypto forging (alg:none, key confusion, kid/jku) see hunt-jwt-crypto; this skill covers JWT only inside SSO/SAML/token-trust bypass chains. SAML assertion-layer attacks (XSW, comment injection, signature stripping, XXE-in-assertion) are owned by hunt-saml; this skill owns the broader cross-protocol auth-bypass taxonomy. Use when hunting auth bypass — see the Legacy-Protocol Matrix for branded-UI vs legacy-endpoint patterns.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-auth-bypass/SKILL.md`

## hunt-brute-force

Hunt Missing/Weak Rate Limiting — login brute force, OTP/2FA brute force (10^6 keyspace), password-reset-token brute, credential stuffing, username/email enumeration via error-string / status-code / timing differences, weak password policy, missing CAPTCHA (CAPTCHA token replay / single-use / concurrency-window bypass specifics → hunt-captcha-bypass), IP-based rate-limit bypass via X-Forwarded-For and friends, ReDoS. Distinguishes hard lockout vs soft IP-throttle vs CAPTCHA-injection vs silent shadow-throttling (avoids false-negative 'no rate limit' conclusions). Medium to Critical depending on what the brute reaches (OTP→ATO = Critical).

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-brute-force/SKILL.md`

## hunt-business-logic

Hunting skill for business logic vulnerabilities. Built from 25 cited public bug bounty reports. Covers coupon-race-stacking (Instacart, Stripe, Reverb), negative-quantity-in-cart price tampering (Upserve, Eternal/Zomato), decimal/fraction price-field overflow (Shipt), client-side checkout amount trust on PayPal redirect (WordPress.org), price-per-unit mass-assignment (Krisp), and archived-price swap / cart-TOCTOU (Stripe). Use when hunting business logic — heavy emphasis on financial-impact-demonstrated cases.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-business-logic/SKILL.md`

## hunt-cache-poison

Hunting skill for cache poison vulnerabilities. Built from 8 cited public bug bounty reports including X-Forwarded-Host poisoning, X-HTTP-Method-Override / GCS cache, reflected→stored XSS via cache, classic Omer-Gil Web Cache Deception, Cloudflare Cache Deception Armor bypass, session-token cache deception, Akamai hop-by-hop smuggling → server-side edge poisoning, and Kettle's 2024 path-normalization WCD against Cloudflare/Fastly/GCP. Host/X-Forwarded-Host injection that reaches app logic (reset-link poisoning, routing SSRF, OAuth issuer) is owned by hunt-host-header; this skill owns the case where the poisoned response is CACHED and served to other users. Use when hunting cache poisoning, Web Cache Deception, CDN-fronted apps.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-cache-poison/SKILL.md`

## hunt-captcha-bypass

Hunt CAPTCHA Bypass — 6 distinct patterns: (1) CAPTCHA field simply omitted from the request (server-side validation absent), (2) CAPTCHA token replayed from a solved challenge (no single-use enforcement), (3) CAPTCHA response accepted on a different endpoint than it was solved on (no binding to action/session), (4) static or predictable CAPTCHA values accepted (e.g. '0', 'null', empty string), (5) audio/accessibility CAPTCHA trivially solvable programmatically, (6) CAPTCHA only enforced after N failures (first N requests bypass it). Detection: intercept a successful form submission, remove the CAPTCHA field entirely, replay — if it still succeeds, server-side validation is absent. Medium severity standalone; High when it removes the only rate-limit gate protecting a login, registration, or payment endpoint.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-captcha-bypass/SKILL.md`

## hunt-cicd

Hunt CI/CD pipeline vulnerabilities — GitHub Actions workflow injection (pull_request_target Pwnrequest + ${{ }}-into-shell), self-hosted runner poisoning, OIDC trust-policy abuse, Jenkins script-console RCE and CVE-2024-23897 file read, GitLab CI runner-token registration, Terraform state file leakage, artifact/log secret leakage, pipeline env-var disclosure. Use when target has a public GitHub/GitLab org, exposed CI dashboards (Jenkins/TeamCity/Drone/Argo), or build artifacts/images are reachable.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-cicd/SKILL.md`

## hunt-clickjacking

Hunt Clickjacking — missing X-Frame-Options / CSP frame-ancestors lets an attacker embed the target page in an invisible iframe and trick victims into clicking buttons they cannot see (UI redressing). Targets: login flows, money transfers, account settings, OAuth confirmation pages. Confirm by fetching the page, then PROVE it frames in a real browser and a sensitive state-changing action survives the cross-site context (SameSite cookies / framebusting JS can defeat it) — header-absence alone is not a finding.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-clickjacking/SKILL.md`

## hunt-cloud-misconfig

Hunt cloud / infrastructure misconfigurations. AWS: public S3 buckets (s3:GetObject anonymous), permissive bucket policies (PutObjectAcl public-write), exposed CloudFront origin, public Lambda function URL, public RDS snapshot, IAM credentials in JS bundles, AWS metadata accessible via SSRF. GCP: public GCS buckets, exposed Cloud Run services, leaked service account JSON. Azure: public blob containers, exposed Function App. (Kubernetes/Docker exposure is owned by hunt-k8s; CI/CD pipeline attacks by hunt-cicd; post-credential IAM escalation by cloud-iam-deep.) Detection: targeted dorking, certificate transparency, JS bundle secret extraction, port scan for known service ports. Validate: actual data read / write / RCE. Use when hunting cloud-native storage and compute misconfig (S3/GCS/Blob, IMDS-via-SSRF, serverless, public managed services).

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-cloud-misconfig/SKILL.md`

## hunt-cors

Hunt CORS Misconfiguration — origin-reflection with credentials, null-origin trust, subdomain-regex bypass (unanchored vs unescaped-dot vs prefix-only), pre-flight (OPTIONS) gating bypass, postMessage origin checks. High only when an attacker-controlled origin can perform a CREDENTIALED cross-origin read of sensitive data and you have proven it in a browser. Use when testing API endpoints, SPAs, or any app emitting Access-Control-* headers.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-cors/SKILL.md`

## hunt-csrf

Hunting skill for csrf vulnerabilities. Built from 18 cited public bug bounty reports including modern variants — SameSite=Lax sibling-subdomain bypass (Argo CD CVE-2024-22424), GraphQL mutations-via-GET (GitLab $3,370), framework-wide CSRF middleware disabled (Stripe Dashboard $5,000), path-traversal CSRF-token bypass (GitHub Enterprise CVE-2022-23732 $10k), Origin-omission bypass (TikTok $2,500), OAuth-state null-byte (Streamlabs), WebSocket CSRF / CSWSH (Coda), default-SameSite email-change → ATO (YoYo Games $400), social-account-link CSRF (HackerOne), JSON-CSRF via text/plain on email-change (TikTok $500). Use when hunting modern CSRF — heavy emphasis on chain-to-ATO patterns.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-csrf/SKILL.md`

## hunt-deserialization

Hunt Insecure Deserialization — Java gadget chains (ysoserial), PHP object injection (phpggc), Python pickle RCE, .NET BinaryFormatter, Ruby Marshal.load, JNDI/Log4Shell. RCE via deserialization is almost always Critical. Use when target runs Java, PHP serialization, Python pickle, .NET, or Ruby on Rails.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-deserialization/SKILL.md`

## hunt-dispatch

Skill-set loader for /hunt orchestrator. Fingerprints the target, picks the right platform attack skills, and loads the Red Team or WAPT skill set. Use when /hunt has just received a mode answer (redteam or wapt + blackbox|greybox) and needs to load the appropriate skills and print the taxonomy. Not for direct user invocation.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-dispatch/SKILL.md`

## hunt-dom

Hunt client-side DOM vulnerabilities — DOM Clobbering (overwrite JS globals via HTML injection), PostMessage hijacking (missing origin check), Service Worker abuse (intercept requests from same-origin script), CSS Injection/Exfiltration (attribute selectors → token char-by-char via OOB), client-side template injection, dangerouslySetInnerHTML. Grounded in named public research: Gareth Heyes / PortSwigger DOM-clobbering + DOM-Invader, Michał Bentkowski DOMPurify clobbering bypasses, jQuery htmlPrefilter XSS (CVE-2020-11022 / CVE-2020-11023), d0nut CSS-exfil research. Use when hunting DOM-XSS, client-side auth bypass, or token exfiltration without server-side interaction.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-dom/SKILL.md`

## hunt-exceptional-conditions

Hunt mishandling of exceptional conditions — feed an endpoint malformed/unexpected input (wrong type, broken JSON, oversized field, null byte) and make it fail OPEN or leak internals: a verbose stack-trace / framework error page that discloses ORM internals, server file paths, library versions, or a language traceback. Use on any input-accepting endpoint (JSON APIs, forms, query params). Medium-High when the leak exposes internal structure that arms a deeper attack.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-exceptional-conditions/SKILL.md`

## hunt-file-upload

Hunt file upload bugs — RCE via webshell, XSS via SVG/HTML, SSRF via XXE in DOCX, path traversal via filename. Bypass tables (10 techniques): double extension (shell.php.jpg if server checks last ext only), magic bytes spoofing (PNG header on PHP), null byte (shell.php\0.jpg), case (PHP, .Php, .pHP), .htaccess upload to enable execution, SVG with <script>, HTML/SVG XSS, DOCX with embedded XXE, ZIP slip (../../../etc/passwd in archive), polyglot files. Detection: any /upload, /avatar, /profile-picture, /attachment, /import endpoint. Test: upload PHP/JSP/ASPX shells, request via direct URL, check response. Validate: actual code execution (whoami output) for RCE; reflected XSS in profile-photo URL. Use when testing file upload features, avatar/attachment endpoints, import/export functions, XML/DOCX/ZIP processors. Real paid examples.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-file-upload/SKILL.md`

## hunt-fintech-graphql

Hunt fintech-specific GraphQL vulnerabilities: money-movement mutations (transfers, redemptions, withdrawals, card top-ups), ledger/balance/portfolio query IDOR, decimal-precision and rounding abuse, idempotency-key bypass enabling double-spend, KYC/PII field-level authorization gaps, and admin-override mutations reachable via mass assignment. Distinct from hunt-graphql, which owns generic GraphQL discovery and IDOR/mutation methodology — this skill owns the delta introduced when a GraphQL layer sits in front of a ledger, wallet, payments, banking, brokerage, or lending backend, where a resolver bug moves real money instead of just leaking data. Use when hunting a fintech, banking, payments, wallet, neobank, brokerage, or lending target that exposes a GraphQL API, or when a schema/response includes balance, transfer, ledger, redeem, quote, KYC, or account-linking fields.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-fintech-graphql/SKILL.md`

## hunt-forgot-password

Hunt Forgot Password / Account Recovery Authentication Flaws — 5 distinct patterns: (1) username enumeration via different responses for valid vs invalid email, (2) reset token exposed directly in the API response body, (3) reset token not invalidated after use (replay), (4) password reset link works from a different IP/browser (no binding), (5) no rate limit on the reset request endpoint. These are the standalone recovery-flow broken-auth primitives — distinct from reset-email host-header poisoning (hunt-host-header) and the full ATO chain (hunt-ato owns password-reset as an ATO path; prove the primitive here, chain it there). Detection: trace the full forgot-password flow from request to token to use; check response diffs between valid/invalid emails; test token replay after consumption. Medium to High (enumeration=Medium, token-reuse=High, account-takeover=Critical when chained to known-email).

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-forgot-password/SKILL.md`

## hunt-graphql

Hunting skill for graphql vulnerabilities. Built from 26 cited public bug bounty reports across IDOR via node() / GID, mutation IDOR including AI/LLM features, cross-tenant IDOR, SSRF via argument, batching-DoS, query-cost-bypass, SQLi via argument, broken-object-level-authz, auth-bypass via unscoped mutations, and PII exposure from missing field-level authz. Use when hunting graphql on any target.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-graphql/SKILL.md`

## hunt-grpc

Hunt gRPC vulnerabilities — server reflection enabled (enumerate all services/methods), missing authentication / metadata-stripping on internal endpoints, plaintext gRPC over HTTP/2, internal endpoint disclosure, proto file leakage, gRPC-Web/grpc-gateway transcoding injection, and HTTP/2 Rapid Reset DoS (CVE-2023-44487). Use when target exposes port 50051 / 443 / 8443 / 9090 with HTTP/2, when grpcurl/grpcui detects reflection, when an Envoy or grpc-gateway proxy is fronting a microservice, or when recon reveals a microservice architecture.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-grpc/SKILL.md`

## hunt-host-header

Hunt Host Header Injection — password reset poisoning → ATO, web cache poisoning via unkeyed Host/X-Forwarded-Host, routing-based SSRF (Host picks upstream → cloud metadata/internal services), path-override SSRF/ACL-bypass (X-Original-URL/X-Rewrite-URL), OAuth redirect_uri/issuer poisoning, and absolute-URL link poisoning in emails. High to Critical when it reaches ATO or mass cache poisoning. Built on public Host-header research (PortSwigger 'Practical web cache poisoning' + James Kettle, and the classic password-reset-poisoning class). Use on any forgot-password flow, CDN/reverse-proxy-fronted app, OAuth/OIDC endpoint, or absolute-URL-in-email feature.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-host-header/SKILL.md`

## hunt-html-injection

Hunt HTML Injection — user-supplied input is rendered as raw HTML in the response without sanitisation, allowing an attacker to inject arbitrary HTML tags (but not necessarily JavaScript). Lower severity than XSS but enables phishing, UI manipulation, and credential harvesting via injected forms. Use when testing text-display surfaces (search results, profile fields, comments, error messages, feedback forms). For markup that executes JavaScript, escalate to hunt-xss.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-html-injection/SKILL.md`

## hunt-http-smuggling

Hunt HTTP request smuggling (CL.TE, TE.CL, H2.CL, H2.TE). Cause: front-end proxy and back-end server disagree on where one request ends and the next begins (Content-Length vs Transfer-Encoding header parsing inconsistency). CL.TE: front-end uses CL, back uses TE → smuggle by sending TE: chunked but with body that fits CL count. TE.CL: opposite. H2.CL: HTTP/2 downgrade, smuggle CL into HTTP/1.1 back-end. Detection tools: Burp HTTP Request Smuggler extension, smuggler.py, h2csmuggler. Confirm: time-delay technique (smuggled GET with 30s timeout) — if front-end returns slow on next victim request, smuggling works. Validate: cache poisoning chain (smuggle request that gets cached for victim), credential theft (smuggle X-Forwarded-For override that captures next user's cookies), bypass auth (smuggled internal-path request). Real paid examples from major CDN deployments. Use when hunting H1 paid programs running CDN+origin stacks, when targeting load balancer / WAF bypass.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-http-smuggling/SKILL.md`

## hunt-idor

Hunting skill for idor vulnerabilities. Built from 39 cited public bug bounty reports. Use when hunting idor on any target.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-idor/SKILL.md`

## hunt-jwt-crypto

Hunt JWT cryptographic failures — alg:none signature-stripping and RS256→HS256 key-confusion that let an attacker forge a token for any identity (e.g. an admin) without knowing a secret. Use when the app authenticates with a JSON Web Token (an `eyJ...` Bearer token in the Authorization header, a cookie, or a login response). This skill OWNS JWT signature/crypto forgery (alg:none, key confusion, kid/jku header injection); hunt-ato covers JWT as one ATO path, hunt-auth-bypass covers SSO/SAML token trust, hunt-api-misconfig covers non-crypto JWT handling. Critical when a forged token grants access to another user's data or an admin-only endpoint.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-jwt-crypto/SKILL.md`

## hunt-k8s

Hunt Kubernetes & Docker — API anonymous access, kubelet 10250 exec (SPDY/WebSocket, NOT plain POST) and the simpler /run primitive, etcd 2379 unauth, dashboard skip-login, RBAC misconfig, secret/SA-token abuse, docker.sock host escape, runc/container-escape (Leaky Vessels CVE-2024-21626), API-server-mediated nodes/proxy RCE, EphemeralContainers node-shell, bound/projected SA-token audience+expiry abuse, admission-controller bypass, Helm/Tiller remnants. Use when target runs containerized infra, exposes K8s ports (6443/10250/10255/2379/8443), or cloud metadata reveals K8s service accounts.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-k8s/SKILL.md`

## hunt-laravel

Hunt Laravel specific vulnerabilities — Debug mode leakage (APP_DEBUG=true exposes full stack trace + env vars), Laravel Telescope/Horizon dashboard unauthorized access, Ignition RCE (CVE-2021-3129), Signed URL manipulation, Queue Worker abuse, mass assignment via Eloquent, deserialization via cookies, .env file exposure. Use when target runs Laravel (PHP) — detected via X-Powered-By, Laravel session cookies, or /storage/ paths.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-laravel/SKILL.md`

## hunt-ldap

Hunt LDAP Injection and XPath Injection — authentication bypass, blind char-by-char attribute exfiltration, AD user/group enumeration, XML-store XPath bypass. Covers the LDAP special-character set (* ( ) \\ NUL /), search-filter-context vs DN-injection, parenthesis-balancing, AND/OR filter logic, and {SSHA}/{CRYPT} userPassword exfil on non-AD directories. Use when target uses LDAP/AD authentication, corporate SSO with a directory backend, an address-book/people-search API, or XML-based data stores queried with XPath.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-ldap/SKILL.md`

## hunt-lfi

Hunt Local File Inclusion (LFI), Remote File Inclusion (RFI), and Path Traversal — /etc/passwd read, log poisoning → RCE, PHP filter-chain RCE (no upload needed), php:// / data:// / zip:// / phar:// wrappers, RFI via allow_url_include, directory traversal read/write/delete. Covers OOB/blind LFI confirmation and false-positive discipline. Use when hunting file-include or path-traversal bugs on any target.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-lfi/SKILL.md`

## hunt-llm-ai

Hunt LLM/AI feature bugs — prompt injection, indirect injection, exfiltration via tool-use/markdown, ASCII smuggling, agentic AI security (OWASP Agentic Apps 2026, ASI01-ASI10). Patterns: direct injection ('ignore previous instructions'), indirect injection via documents/web pages/email the model reads, ASCII smuggling (Unicode Tags block U+E0000-U+E007F, invisible to humans, decoded by the model), tool-use exfiltration (model has fetch/browse tool, attacker injects OOB URL, model exfils chat history/secrets), markdown-image zero-click exfil, system-prompt extraction, IDOR-via-AI (cross-tenant data). Targets: chatbots, RAG, summarizers, agentic copilots, MCP tools. Detection: any LLM-backed endpoint, doc upload triggering AI processing, autonomous agent with tools. Validate: OOB/Collaborator callback for exfil, verbatim-reproducible system-prompt leak (run twice), verifiable cross-tenant leak or RCE. Confabulation is NOT a finding. Use when hunting AI features, chatbots, RAG, agentic systems, MCP.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-llm-ai/SKILL.md`

## hunt-mfa-bypass

Hunt MFA / 2FA bypass — 7 distinct patterns. (1) MFA not enforced on sensitive endpoints (password change, email change accept without MFA challenge), (2) MFA-step skip via direct navigation to post-login URL, (3) MFA-token replay (same code accepted twice), (4) brute-force the 6-digit OTP without rate limit (10^6 attempts at server speed), (5) race condition on OTP validation, (6) recovery-code dump via /api/me, (7) backup factor downgrade (SMS factor with no rate limit). Plus the chain: cookie theft + password oracle + no step-up = ATO without MFA challenge. Detection: trace auth flow in Burp, find every state transition, check if MFA is middleware-gated vs per-endpoint, check OTP entropy and rate limit on OTP-validate. Validate: attacker session reaching post-MFA state. Use when hunting auth bypass, MFA flows, chaining primitives toward ATO.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-mfa-bypass/SKILL.md`

## hunt-misc

Hunting skill for misc vulnerabilities. Built from public bug bounty reports. Use when hunting misc on any target.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-misc/SKILL.md`

## hunt-nextjs

Hunt Next.js specific vulnerabilities — Server Actions arbitrary function execution, Middleware auth bypass via static asset paths, ISR cache poisoning, Image Optimization SSRF (/_next/image), RSC payload leakage, getServerSideProps injection, source map exposure, debug endpoint leakage. Use when target runs Next.js 13/14/15 or any React SSR framework.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-nextjs/SKILL.md`

## hunt-nodejs

Hunt Node.js specific vulnerabilities — Prototype Pollution → RCE chains (lodash/merge/assign), Express trust proxy misconfiguration, child_process/eval injection, template engine SSTI (EJS/Pug/Handlebars), path traversal in file servers, require() injection, environment variable exfil via /proc/self/environ. Use when target runs Node.js/Express/Fastify/NestJS/Koa.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-nodejs/SKILL.md`

## hunt-nosqli

Hunt NoSQL Injection — MongoDB operator injection ($where, $regex, $gt, $ne), CouchDB, Redis command injection, auth bypass via NoSQLi, data dump. Use when target uses MongoDB/Mongoose, CouchDB, Redis, or shows NoSQL error messages.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-nosqli/SKILL.md`

## hunt-ntlm-info

Hunt NTLM/Negotiate information disclosure on internet-reachable IIS/SharePoint/Exchange. Anonymous NTLM Type-2 challenge capture leaks NetBIOS domain, internal DNS forest, computer name, AD timestamp via AV_PAIRS structure. Default Windows-installer hostnames (WIN-XXXXXXXXXXX pattern) signal lazy provisioning. Use when target advertises `WWW-Authenticate: NTLM` or `Negotiate` headers anonymously.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-ntlm-info/SKILL.md`

## hunt-oauth

Hunting skill for oauth vulnerabilities. Built from 22 cited public bug bounty reports. Use when hunting oauth on any target.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-oauth/SKILL.md`

## hunt-open-redirect

Hunt Open Redirect — all types including low-impact, chained to OAuth token theft → ATO, phishing chains. URL parameter manipulation, JavaScript redirect, meta refresh, header injection. Use when hunting redirect bugs or building ATO chains.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-open-redirect/SKILL.md`

## hunt-race-condition

Hunting skill for race condition vulnerabilities. Built from 10 cited public bug bounty reports including modern HTTP/2 single-packet attack cases (James Kettle DEF CON 2023 "Smashing the State Machine"; RyotaK / Flatt Security 10,000-request first-sequence-sync expansion 2024). Covers coupon double-redemption, gift-card double-spend, MFA-OTP-validate race, account-create race, faucet/crypto token double-mint, email-activation race, vote/upvote inflation, password-reset token race, rate-limit bypass via concurrent requests. Use when hunting race conditions, TOCTOU bugs, MFA-bypass-via-timing.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-race-condition/SKILL.md`

## hunt-rag-vector

Hunt vector-store / embedding-layer weaknesses in RAG pipelines (OWASP LLM08 Vector and Embedding Weaknesses) — persistent corpus poisoning that survives across sessions and users (distinct from one-shot indirect prompt injection, which is owned by hunt-llm-ai), cross-tenant vector-database IDOR (unauthenticated or unscoped queries against Pinecone/Weaviate/Chroma/Milvus/Qdrant/pgvector), source-text/metadata leakage in similarity-search results, and retrieval-hijack via adversarial embedding proximity ('SEO poisoning' for RAG). Targets: any app with a shared knowledge base, document upload feeding a chatbot, or a directly reachable vector-DB port. Validate: a second, clean session/account must inherit a poisoned result, or a cross-tenant artifact must be independently verifiable — confabulation is not a finding, same bar as hunt-llm-ai. Use when target is RAG-backed, exposes a vector-DB port, or lets users upload documents that other users' queries later retrieve.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-rag-vector/SKILL.md`

## hunt-rce

Hunting skill for rce vulnerabilities. Built from 87 cited public bug bounty reports. Use when hunting rce on any target.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-rce/SKILL.md`

## hunt-saml

Hunt SAML / SSO attacks. Patterns: XML Signature Wrapping (XSW) — modify Assertion while keeping Signature valid by relocating signed element, comment injection in NameID (admin@target.com<!--evil-->@attacker.com → some parsers see admin@target.com), signature stripping (remove Signature element entirely, server should reject but doesn't), key confusion (signed by attacker's IdP, accepted by SP), audience-restriction not validated, replay attack (same Assertion accepted twice within validity window). Tools: SAML Raider Burp extension, samlmagic, manual XML manipulation. Detection: any /saml endpoint, /Shibboleth.sso, /sso/saml/, Microsoft ADFS endpoints. Validate: account takeover via altered NameID, admin role injection via altered AttributeStatement. Use when hunting SSO flows, when SAML AssertionConsumerService is reachable, when chaining IdP-trust to SP-impersonation.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-saml/SKILL.md`

## hunt-session

Hunt Session Management vulnerabilities — session fixation (no regeneration on login), insufficient invalidation on logout / password-change / email-change, predictable or low-entropy session IDs, JWT-as-session with no exp/revocation, refresh-token rotation/reuse-detection gaps, OAuth/SSO session linkage, device-bound-session (DBSC) downgrade, and cookie attribute issues (Secure/HttpOnly/SameSite/__Host-). Validate with TWO real sessions (attacker A + victim B), body-diff every 200, and OOB confirmation for theft chains. Medium to Critical (fixation→admin hijack, no-invalidation→persistent ATO).

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-session/SKILL.md`

## hunt-shadow-api

Hunt shadow / zombie / undocumented API surface (OWASP API9 Improper Inventory Management) — enumerate the full API version history (v1/v2/beta/legacy paths, header- and subdomain-based versioning), pull and diff every reachable OpenAPI/Swagger spec (including ones only findable via the Wayback Machine), and behaviorally diff old vs. current versions for auth/rate-limit/validation regressions rather than just response-shape differences. Distinct from hunt-api-misconfig, which owns exploitation once you have a spec or endpoint (mass assignment, JWT, OData, Swagger-chain attacks); distinct from hunt-subdomain, which owns host-level discovery. This skill owns the version-inventory and behavioral-diff workflow itself. Use when the target has versioned API paths, multiple specs, a changelog referencing deprecated endpoints, or a mobile app whose hardcoded backend calls look older than the current web app's.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-shadow-api/SKILL.md`

## hunt-sharepoint

Hunt Microsoft SharePoint Server (2013/2016/2019/Subscription Edition) on-prem farms — anonymous endpoint enumeration, version disclosure, legacy SOAP login bypass (Authentication.asmx), ToolShell precondition chain (CVE-2025-53770), SafeControl reflection enumeration via Picker.aspx, NTLM Type-2 AD topology disclosure, custom-branding module discovery, EoL farm permanent-CVE-window exploitation, FormDigest anonymous issuance, file-extension blocklist NOT-an-oracle pattern, custom-zone Forms auth bridging on-prem AD. Use when target has SharePoint headers (SPRequestGuid, X-MS-InvokeApp, X-SharePointHealthScore, MicrosoftSharePointTeamServices) or paths (/_layouts/15/, /_vti_bin/, /_api/, /_catalogs/).

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-sharepoint/SKILL.md`

## hunt-source-leak

Hunt source code and build artifact leakage — JavaScript source maps (.js.map) reconstructing TypeScript/ES6 source, Swagger/OpenAPI JSON endpoint discovery, .env/.git exposure, webpack chunks with hardcoded secrets, robots.txt/security.txt recon, build-info files, asset-manifest.json API route discovery, .DS_Store file listing. Use at the START of every recon session — these findings often unlock the entire attack surface.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-source-leak/SKILL.md`

## hunt-spa-api

Discover a single-page-app's hidden backend API from its public JS bundle, then test that API for broken access control / missing authentication. One of the highest-yield web plays in modern recon — SPAs ship their entire backend route map to the browser, and the API behind them is frequently missing the auth middleware the login page implies. Built from an authorized engagement where this play found an unauthenticated financial API that an ASM scan reporting hundreds of "Criticals" completely missed. Use whenever a target serves a JS-heavy SPA (React/Vue/Angular/Next), an "app"/"console"/"dashboard"/"portal" subdomain, or any `*api*` host shows up in recon. Leaked build artifacts (source maps / .env / .git / asset-manifest) are owned by hunt-source-leak; API version-inventory and behavioral diffing by hunt-shadow-api; this skill owns mapping a live SPA's backend routes from its JS bundle and testing them for broken access control / missing auth.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-spa-api/SKILL.md`

## hunt-springboot

Hunt Spring Boot specific vulnerabilities — Actuator endpoints (heapdump, env, loggers, mappings, shutdown), Spring Expression Language (SpEL) injection → RCE, H2 console RCE, Jolokia JMX exposure, Spring4Shell (CVE-2022-22965), Spring Cloud Function SPEL (CVE-2022-22963), heap dump credential extraction. Use when target runs Spring Boot — detected via X-Application-Context header, /actuator, Whitelabel Error Page, or Java stack traces.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-springboot/SKILL.md`

## hunt-sqli

Hunting skill for sqli vulnerabilities. Built from 29 cited public bug bounty reports including modern NoSQL injection (Rocket.Chat CVE-2021-22911 MongoDB $regex, Mongoose ORM CVE-2024-53900 $where bypass), modern ORM raw-fragment SQLi (Django CVE-2024-42005, Sequelize GHSA-wrh9-cjv3-2hpw), second-order SOQL injection (HackerOne Salesforce), time-based blind SQLi in GraphQL resolvers, and SQLi on OIDC-proxy backends. Use when hunting SQLi on any target. Dedicated NoSQL operator injection (MongoDB/CouchDB $where/$regex/$ne) is owned by hunt-nosqli — NoSQL appears here only as adjacent ORM/WAF context.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-sqli/SKILL.md`

## hunt-ssrf

Hunting skill for ssrf vulnerabilities. Built from 34 cited public bug bounty reports including AWS metadata SSRF (HackerOne $25k Analytics PDF, Shopify Exchange $25k, Capital One 106M-record breach, Dropbox/HelloSign $4,913), GCP metadata SSRF (Snapchat $4k), Azure IMDS SSRF (Azure DevOps $15k chain, ChatGPT Custom Actions MSRC), DNS rebinding SSRF (Concrete CMS, GitLab UrlBlocker), gopher-protocol-to-Redis-RCE (Yahoo Mail $15k), link-preview SSRF (Reddit Matrix $6k), and headless-browser PDF-generator SSRF chains. Use when hunting SSRF on any target — OOB Collaborator confirmation mandatory for blind cases.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-ssrf/SKILL.md`

## hunt-ssti

Hunt server-side template injection (SSTI) across Jinja2 (Flask/Django), Twig (Symfony), Freemarker (Java), ERB (Rails), Spring, Velocity, Mako, Thymeleaf, Smarty. Detection probes use double-curly and dollar-curly math expressions evaluated server-side. Once an engine is fingerprinted, escalate to RCE via the engine-specific class-walker, callback-registrar, or Execute-utility patterns documented in disclosed reports. Detection patterns: error messages reveal engine, blank or numeric eval reveals expression mode. Targets: email templates, PDF/report generators, CMS preview features, error pages with user input. Use when hunting RCE via template rendering, when content shows engine fingerprints, when finding endpoints that compose strings with user input before render.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-ssti/SKILL.md`

## hunt-subdomain

Hunting skill for subdomain takeover vulnerabilities. Includes modern provider fingerprints — Microsoft Azure DevOps `cloudapp.azure.com` regional-pool re-issue (1-click OAuth ATO via wildcard `reply_to`, Binary Security), Zendesk help-desk takeover → email interception → password reset chain (0xprial writeup), Vercel `cname.vercel-dns.com` deleted-project takeover, plus general Fastly CDN service re-attach and S3 dangling-bucket cookie-scope techniques. Use when hunting subdomain takeover — emphasis on ATO-chain primitives (OAuth `redirect_uri`, cookie-domain, email DNS).

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-subdomain/SKILL.md`

## hunt-tls-network

Hunt TLS/SSL and DNS misconfigurations — missing HSTS (downgrade attack), weak cipher suites, expired/invalid certificates, mTLS bypass, missing SPF/DKIM/DMARC (email spoofing), DNS Zone Transfer (AXFR), dangling CNAME subdomain takeover, CAA records. Most of these are Info/Low on their own — this skill is opinionated about which findings actually pay (spoofable DMARC with delivered-to-inbox proof, AXFR returning internal hosts, dangling-CNAME takeover) versus which get rejected as best-practice noise (missing CAA, missing HSTS with no MitM position). Use during recon to find infrastructure weaknesses, and to TRIAGE them honestly before reporting.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-tls-network/SKILL.md`

## hunt-websocket

Hunt WebSocket vulnerabilities — Cross-Site WebSocket Hijacking (CSWSH), missing/weak Origin validation on the WS handshake, no per-message authentication, message tampering, socket.io namespace/room authorization bypass, and handshake-layer Upgrade smuggling. Use when target has WebSocket endpoints (ws:// or wss://), socket.io / SignalR / Phoenix Channels, real-time features, chat, live dashboards, notifications, or trading platforms.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-websocket/SKILL.md`

## hunt-xss

Hunting skill for xss vulnerabilities. Built from 29 cited public bug bounty reports. Use when hunting xss on any target. For markup injection that reflects raw HTML but does NOT execute JavaScript (no `<script>`/event-handler execution), see hunt-html-injection — escalate here once script execution is possible.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-xss/SKILL.md`

## hunt-xxe

Hunting skill for xxe vulnerabilities. Built from 21 cited public bug bounty reports including SVG-upload XXE, Office-doc (PPTX/DOCX) XXE, SOAP XXE, SAML AssertionConsumer XXE, blind OOB XXE via DTD callback, parameter-entity XXE, XXE-to-LFI, XXE-to-SSRF, and XXE-to-RCE chains (Adobe Commerce CosmicSting CVE-2024-34102). Use when hunting XXE on any target — emphasis on OOB-Or-It-Didn't-Happen Gate for blind cases.

`/data/data/com.termux/files/home/.config/opencode/skills/hunt-xxe/SKILL.md`

## hyperframes-cli

HyperFrames CLI - scaffold, check frames, edit timelines, preview, render, share and project history; read JSON and recover from failures.

`/data/data/com.termux/files/home/.config/opencode/skills/hyperframes-cli/SKILL.md`

## hyperframes-registry

About 450 ready-made HyperFrames blocks and components installed as editable source - transitions, overlays, titles, kinetic type, captions, charts, map overlays, 3D, camera moves. Use it before hand-building any named visual (CRT scanlines, glitch, film grain, a chart); also for hyperframes add and catalog.

`/data/data/com.termux/files/home/.config/opencode/skills/hyperframes-registry/SKILL.md`

## hyperframes

Read first to make, edit, animate or render any video with HyperFrames (HTML rendered to video), including launch films, explainers, music videos, charts, maps, vertical clips, title cards, captions and overlays. Holds the render contract, the work loop and what each kind of video needs.

`/data/data/com.termux/files/home/.config/opencode/skills/hyperframes/SKILL.md`

## iam-helper-for-code-aware-access

Scans a user's Python code, including ADK agents, for the Google Cloud API calls it makes and derives the IAM permissions needed to run it. Can return a list of permissions, a list of roles, a partial allow policy, or Terraform IAM bindings. Use when the user asks what permissions, roles, or allow policy their specific app, repo, file, commit, or service account needs, or whether existing grants match what the code uses. Don't use for general IAM questions that don't point at the user's own code. Don't use for code scanning unrelated to IAM roles, permissions, or allow policies.

`/data/data/com.termux/files/home/.config/opencode/skills/iam-helper-for-code-aware-access/SKILL.md`

## iam-helper-for-policy-management

Streamlines the creation, modification, and management of IAM allow policies (v1) and deny policies (v2). Manages access control across Resource Manager resources (Organization, Folder, Project) and individual resources. Use when creating, updating, listing, or deleting IAM allow policies or deny policies. Don't use for access denial troubleshooting (use iam-helper-for-troubleshooting), temporary privileged access (use iam-helper-for-privileged-access-management), configuring VPC Service Controls, or managing network firewall rules.

`/data/data/com.termux/files/home/.config/opencode/skills/iam-helper-for-policy-management/SKILL.md`

## iam-helper-for-policy-simulator

Safely simulates and applies Identity and Access Management (IAM) v1 (Allow) policy changes on Google Cloud. Uses the Policy Simulator to replay historical access logs against proposed policies to prevent breaking active workloads before applying the changes. Use when simulating or applying IAM v1 allow policies across Projects, Folders, or Organizations. Don't use for analyzing IAM v2 deny policies, VPC Service Controls, or performing general policy troubleshooting.

`/data/data/com.termux/files/home/.config/opencode/skills/iam-helper-for-policy-simulator/SKILL.md`

## iam-helper-for-privileged-access-management

Manages the end-to-end lifecycle of on-demand, temporary access using Privileged Access Manager (PAM). Use when a user asks to create, read, update, or delete PAM entitlements, request temporary access, or approve/deny pending PAM grants. Do NOT use for permanent IAM policy bindings, troubleshooting IAM permission errors, or general Google Cloud resource provisioning.

`/data/data/com.termux/files/home/.config/opencode/skills/iam-helper-for-privileged-access-management/SKILL.md`

## iam-helper-for-troubleshooting

Diagnoses, remediates, and manages Identity and Access Management (IAM) access issues on Google Cloud. Supports two distinct operational modes: (1) Requester Flow for developers encountering access denials (capturing error context, self-service PAM JIT activations, elevated developer self-remediation, or logging structured tickets), and (2) Resolver Flow for privileged administrators (authoritative Policy Troubleshooter analysis, deny policy exemptions, least-privilege role discovery, and PAM/IAM provisioning).

`/data/data/com.termux/files/home/.config/opencode/skills/iam-helper-for-troubleshooting/SKILL.md`

## iap-agent-platform-troubleshooting

Diagnoses Identity-Aware Proxy (IAP) denials of outbound requests from Gemini Enterprise Agent Platform agents that run on Agent Runtime and send traffic through Agent Gateway. Use when an agent request fails with "Egress request is not authorized", when Cloud Audit Logs show an IAP egressViaIAP decision with granted false, when IAP audit entries are missing while debugging agent egress, or when Access policies, IAP allow policies, policy bindings, or Agent Registry entries might block agent egress. Don't use for Gemini model IAM permission errors (such as aiplatform.endpoints.predict), Agent Platform API errors, or Agent Runtime deployment or 500 errors (use agent-platform-troubleshooting instead). Don't use for setting up, creating, or connecting an Agent Gateway, or for IAP web apps, IAP TCP forwarding, or SSH.

`/data/data/com.termux/files/home/.config/opencode/skills/iap-agent-platform-troubleshooting/SKILL.md`

## icm-architect

Design a process, idea or body of knowledge into an ICM (Interpretable Context Methodology) workspace, where folder structure is the agent architecture, or restructure an existing folder, repo or vault into one. Use for "make this an ICM", "ICM this", "build me a workspace", "structure this for agents", "map this repo", "audit this folder", "what would a change hit", a second brain, team brain or context map, or turning transcripts and research into material for lectures, scripts or docs.

`/data/data/com.termux/files/home/.config/opencode/skills/icm-architect/SKILL.md`

## idea-refine

Refines raw ideas into sharp, actionable concepts through structured divergent and convergent thinking. Use when an idea is still vague, when you need to stress-test assumptions before committing to a plan, or when you want to expand options before converging on one. Triggers on "ideate", "refine this idea", or "stress-test my plan".

`/data/data/com.termux/files/home/.config/opencode/skills/idea-refine/SKILL.md`

## ima-dai-sdk

Integrates the Google Interactive Media Ads (IMA) Dynamic Ad Insertion (DAI) SDK into websites, web apps, mobile apps, or TV apps. Use when: - A video player needs to load and play HLS or DASH streams in web apps, Android apps, iOS apps, tvOS apps, Cast (CAF) receivers, or Roku channels. - The app needs to make use of a Google DAI livestream event asset key, or content source CMS ID, video ID for video on demand. Don't use this skill to load and play a VAST or VMAP URL.

`/data/data/com.termux/files/home/.config/opencode/skills/ima-dai-sdk/SKILL.md`

## ima-sdk-client-side

Supports Interactive Media Ads (IMA) SDK. Use this skill for client-side ad insertion when you are requesting video ads for websites, apps, TVs or other platforms using VAST or VMAP. Do not use for Dynamic Ad Insertion (DAI), SSAI, or SGAI.

`/data/data/com.termux/files/home/.config/opencode/skills/ima-sdk-client-side/SKILL.md`

## image

When the user wants to create, generate, edit, or optimize marketing images, or asks which approach to take (generate, design, or photograph): blog heroes, social graphics, product mockups, banners, OG images. For ad images, see ad-creative. For video, see video.

`/data/data/com.termux/files/home/.config/opencode/skills/image/SKILL.md`

## implement-spec

Implement the result of /to-spec and /to-tickets in code.

`/data/data/com.termux/files/home/.config/opencode/skills/implement-spec/SKILL.md`

## implement

Implement a piece of work based on a spec or set of tickets.

`/data/data/com.termux/files/home/.config/opencode/skills/implement/SKILL.md`

## improve-codebase-architecture

Scan a codebase for deepening opportunities, present them as a visual HTML report, then grill through whichever one you pick.

`/data/data/com.termux/files/home/.config/opencode/skills/improve-codebase-architecture/SKILL.md`

## incremental-implementation

Delivers changes incrementally in thin, verifiable slices. Use when implementing any feature or change that touches more than one file, or when picking up the next task from a plan. Use when rolling a change out behind a feature flag, when you're about to write a large amount of code at once, or when a task feels too big to land in one step.

`/data/data/com.termux/files/home/.config/opencode/skills/incremental-implementation/SKILL.md`

## influencer-marketing

When the user wants creator, influencer, or ambassador partnerships, or asks which creators fit, what to pay, which rights to buy, or whether a sponsorship worked: vetting, contracts, briefs, UGC, newsletter and podcast sponsorships, FTC disclosure. For affiliate payouts, see referrals. For community advocacy, see community-marketing. For creator content as ads, see ad-creative.

`/data/data/com.termux/files/home/.config/opencode/skills/influencer-marketing/SKILL.md`

## inherit-legacy-style

Prevent AI style drift on legacy projects by scanning the codebase for implicit conventions, resolving conflicts with the operator one at a time, and writing an enforceable .ai-style-rules.md (Golden Files, naming rules, DONTs) plus an optional CLAUDE.md hook. Use when onboarding an AI agent onto a hand-written legacy codebase or extracting a project's unwritten coding rules.

`/data/data/com.termux/files/home/.config/opencode/skills/inherit-legacy-style/SKILL.md`

## integration-connectors-network-troubleshooting

Diagnoses network connectivity, Private Service Connect, load balancer, firewall, and Cloud DNS failures for Google Cloud Integration Connectors across public and private backends. Use when a connection fails with CData socket error codes 10001-10005 (Connection refused, No route to host, Proxy authentication failed, Connection timed out, or Connection reset), URL scheme errors, UnknownHostException, UnresolvedAddressException, PENDING Private Service Connect Endpoint Attachments, or static IP allowlist drops. Do not use for OAuth, Secret Manager, caller IAM, schema refresh, or HTTP 429 node throttling (use integration-connectors-troubleshooting).

`/data/data/com.termux/files/home/.config/opencode/skills/integration-connectors-network-troubleshooting/SKILL.md`

## integration-connectors-troubleshooting

Diagnoses Google Cloud Integration Connectors connections that fail to provision, enter ERROR or AUTHORIZATION_REQUIRED state, fail schema refresh, return HTTP 403 or 429, drop events, or incur unexpected node charges. Use when troubleshooting Connectors REST v1 or v2 APIs, Secret Manager or OAuth credentials, cross-project service accounts, runtime entityTypes or actions, Cloud Logging trace IDs, or VPC Service Controls. Do not use for Private Service Connect, DNS, load balancer, or CData socket errors 10001-10005 (use integration-connectors-network-troubleshooting) or workflow execution failures (use application-integration-troubleshooting).

`/data/data/com.termux/files/home/.config/opencode/skills/integration-connectors-troubleshooting/SKILL.md`

## intent-driven-development

Turn ambiguous or high-impact product and engineering changes into scoped, verifiable acceptance criteria before or alongside implementation. Use when a user asks to clarify a feature, define acceptance criteria, de-risk a security/data/migration/integration change, prepare implementation requirements for another agent, or make a complex request testable. Do not trigger for trivial edits, straightforward fixes, active debugging, code review, or implementation requests whose acceptance conditions are already clear unless the user explicitly invokes this skill.

`/data/data/com.termux/files/home/.config/opencode/skills/intent-driven-development/SKILL.md`

## interview-me

Extracts what the user actually wants instead of what they think they should want. Achieves this through one-question-at-a-time interview until ~95% confidence about the underlying intent. Use when an ask is underspecified ("build me X" without "for whom" or "why now"), when the user explicitly invokes ("interview me", "grill me", "are we sure?", "stress-test my thinking"), or when you catch yourself silently filling in ambiguous requirements before any plan, spec, or code exists.

`/data/data/com.termux/files/home/.config/opencode/skills/interview-me/SKILL.md`

## investor-materials

Create and update pitch decks, one-pagers, investor memos, accelerator applications, financial models, and fundraising materials. Use when the user needs investor-facing documents, projections, use-of-funds tables, milestone plans, or materials that must stay internally consistent across multiple fundraising assets.

`/data/data/com.termux/files/home/.config/opencode/skills/investor-materials/SKILL.md`

## investor-outreach

Draft cold emails, warm intro blurbs, follow-ups, update emails, and investor communications for fundraising. Use when the user wants outreach to angels, VCs, strategic investors, or accelerators and needs concise, personalized, investor-facing messaging.

`/data/data/com.termux/files/home/.config/opencode/skills/investor-outreach/SKILL.md`

## ios-redteam-pipeline

End-to-end iOS red-team pipeline — IPA acquisition (App Store extraction, TestFlight, enterprise/ad-hoc sideload), class-dump/Hopper/Ghidra static analysis, Info.plist + entitlements + Keychain secret extraction, App Transport Security (ATS) misconfig + certificate-pinning bypass (frida-ios-dump, objection, SSL Kill Switch 2), URL-scheme / Universal Link hijack, exported-service enumeration, Frida runtime instrumentation. Companion to apk-redteam-pipeline for the iOS side of a mobile app catalogue. Use when target has an iOS app (App Store listing, TestFlight link, enterprise MDM distribution), when an IPA URL is found hosted on a web server, or when post-recon mentions "iOS app" / "mobile app" in scope alongside an Apple developer account.

`/data/data/com.termux/files/home/.config/opencode/skills/ios-redteam-pipeline/SKILL.md`

## java-coding-standards

Java coding standards for Spring Boot and Quarkus services: naming, immutability, Optional usage, streams, exceptions, generics, CDI, reactive patterns, and project layout. Automatically applies framework-specific conventions. Use when writing or reviewing Java in a Spring Boot or Quarkus service.

`/data/data/com.termux/files/home/.config/opencode/skills/java-coding-standards/SKILL.md`

## jpa-patterns

JPA/Hibernate patterns for entity design, relationships, query optimization, transactions, auditing, indexing, pagination, and pooling in Spring Boot. Use when designing JPA entities or relationships, or when a Hibernate query, transaction, or N+1 problem needs fixing.

`/data/data/com.termux/files/home/.config/opencode/skills/jpa-patterns/SKILL.md`

## kotlin-coroutines-flows

Kotlin Coroutines and Flow patterns for Android and KMP — structured concurrency, Flow operators, StateFlow, error handling, and testing. Use when writing coroutines or Flow code on Android or KMP, or debugging cancellation and concurrency.

`/data/data/com.termux/files/home/.config/opencode/skills/kotlin-coroutines-flows/SKILL.md`

## kotlin-exposed-patterns

JetBrains Exposed ORM patterns including DSL queries, DAO pattern, transactions, HikariCP connection pooling, Flyway migrations, and repository pattern. Use when working with the Exposed ORM — DSL or DAO queries, transactions, pooling, or migrations.

`/data/data/com.termux/files/home/.config/opencode/skills/kotlin-exposed-patterns/SKILL.md`

## kotlin-ktor-patterns

Ktor server patterns including routing DSL, plugins, authentication, Koin DI, kotlinx.serialization, WebSockets, and testApplication testing. Use when building a Ktor server — routing, plugins, auth, DI, serialization, or tests.

`/data/data/com.termux/files/home/.config/opencode/skills/kotlin-ktor-patterns/SKILL.md`

## kotlin-patterns

Idiomatic Kotlin patterns, best practices, and conventions for building robust, efficient, and maintainable Kotlin applications with coroutines, null safety, and DSL builders. Use when writing or reviewing Kotlin code and idiomatic structure or null safety is in question.

`/data/data/com.termux/files/home/.config/opencode/skills/kotlin-patterns/SKILL.md`

## kotlin-testing

Kotlin testing patterns with Kotest, MockK, coroutine testing, property-based testing, and Kover coverage. Follows TDD methodology with idiomatic Kotlin practices. Use when writing Kotlin tests with Kotest or MockK, or testing coroutines and checking coverage.

`/data/data/com.termux/files/home/.config/opencode/skills/kotlin-testing/SKILL.md`

## kubernetes-patterns

Kubernetes workload patterns, resource management, RBAC, probes, autoscaling, ConfigMap/Secret handling, and kubectl debugging for production-grade deployments. Use when writing or reviewing Kubernetes manifests, or debugging probes, RBAC, autoscaling, resource limits, or pods that keep getting evicted.

`/data/data/com.termux/files/home/.config/opencode/skills/kubernetes-patterns/SKILL.md`

## laravel-patterns

Laravel architecture patterns, routing/controllers, Eloquent ORM, service layers, queues, events, caching, and API resources for production apps. Use when building or reviewing Laravel apps — controllers, Eloquent, service layers, queues, or API resources.

`/data/data/com.termux/files/home/.config/opencode/skills/laravel-patterns/SKILL.md`

## laravel-security

Laravel security best practices — authentication, authorization, Eloquent safety, CSRF, XSS prevention, API security, and secure deployment configurations. Use when reviewing Laravel auth, Eloquent safety, CSRF, XSS, API security, or deployment configuration.

`/data/data/com.termux/files/home/.config/opencode/skills/laravel-security/SKILL.md`

## laravel-tdd

Laravel testing strategies with PHPUnit, Pest, model factories, HTTP tests, Sanctum authentication testing, mocking, and coverage. Use when writing Laravel tests with PHPUnit or Pest, or driving a Laravel feature test-first.

`/data/data/com.termux/files/home/.config/opencode/skills/laravel-tdd/SKILL.md`

## laravel-verification

Verification loop for Laravel projects: env checks, linting, static analysis, tests with coverage, security scans, and deployment readiness. Use when verifying a Laravel project before merge or deploy — lint, static analysis, tests, coverage, security.

`/data/data/com.termux/files/home/.config/opencode/skills/laravel-verification/SKILL.md`

## last30days

Research the last 30 days; doctor diagnoses broken sources.

`/data/data/com.termux/files/home/.config/opencode/skills/last30days/SKILL.md`

## latency-critical-systems

Optimize and verify latency-sensitive systems — realtime dashboards, market data feeds, streaming agents, execution gateways, queues, and caches — by tracking p50/p95/p99 latency, freshness age, and queue depth, mapping hot paths, and running live readbacks. Use when p95 latency, throughput, or data freshness matters.

`/data/data/com.termux/files/home/.config/opencode/skills/latency-critical-systems/SKILL.md`

## launch

When the user wants to plan a product or feature launch, or asks whether it's ready, when to announce, or how to get noticed: Product Hunt, beta and early access, waitlists, release go-to-market, launch checklists, release notes. For marketing after launch, see marketing-ideas. For the offer, see offers.

`/data/data/com.termux/files/home/.config/opencode/skills/launch/SKILL.md`

## lead-magnets

When the user wants to plan or improve a lead magnet, or asks what to give away for emails or how much to ask in return (gating, form fields): checklists, templates, ebooks, gated guides, content upgrades. For interactive tools, see free-tools. For the follow-up sequence, see emails. For popups that capture emails, see popups.

`/data/data/com.termux/files/home/.config/opencode/skills/lead-magnets/SKILL.md`

## link-building

When the user wants backlinks and mentions that lift rankings and AI citations, or asks how to get sites to link, whether a link tactic is safe, or where to buy placements: link gaps, unlinked mentions, broken links, guest posts, link marketplaces. On paid links, state Google's rule (rel=sponsored or nofollow) and the risk, then let the user decide. For press, see public-relations. For directories, see directory-submissions. For reviews, see referrals. For communities, see community-marketing.

`/data/data/com.termux/files/home/.config/opencode/skills/link-building/SKILL.md`

## liquid-glass-design

iOS 26 Liquid Glass design system — dynamic glass material with blur, reflection, and interactive morphing for SwiftUI, UIKit, and WidgetKit. Use when building iOS 26 Liquid Glass UI in SwiftUI, UIKit, or WidgetKit.

`/data/data/com.termux/files/home/.config/opencode/skills/liquid-glass-design/SKILL.md`

## litert-google-tensor

Compiles LiteRT (.tflite) models ahead-of-time for Google Tensor TPUs (Tensor G5 on Pixel 10, Tensor G6 on Pixel 11) on Linux x86_64 or Google Colab (--colab on macOS, Windows, ARM), benchmarks them with benchmark_model on a USB Pixel or a remote Pixel in Developer Device Platform (DDP) (NPU latency, memory, TPU tile time and energy, CPU baseline), benchmarks Tensor-compiled LiteRT-LM (.litertlm) LLM bundles (tokens per second, time to first token, memory), and packages models for an Android Gradle app as a Google Play AI pack with the NPU runtime and a Kotlin loader. Use when the user asks to compile a .tflite model for the Pixel TPU/NPU, check whether a .tflite or .litertlm is Tensor-compiled, measure NPU performance or LLM tokens per second on a phone or without one, or package or deploy a compiled model into their Android app. Don't use for Qualcomm, MediaTek or Samsung NPUs, GPU-only benchmarking, compiling .litertlm bundles, on-device JIT compilation, non-Gradle builds, or publishing to Google Play.

`/data/data/com.termux/files/home/.config/opencode/skills/litert-google-tensor/SKILL.md`

## living-docs-governance

Keep a long-lived project's documentation from rotting by assigning existing project docs clear constitution, map, status, and history roles, then wiring the active agent harness to those canonical sources. Use in the maintain phase when docs drift from code, agents lose context between sessions, or intentional removals keep being recreated. Prefer adopting the repository's current docs structure over creating new root files. 中文触发：文档治理、活文档、项目状态追踪、防文档漂移、项目地图、健康仪表盘、删除区、长期项目治理

`/data/data/com.termux/files/home/.config/opencode/skills/living-docs-governance/SKILL.md`

## loop-me

Grill me about specs for the workflows I want to build, within this workspace.

`/data/data/com.termux/files/home/.config/opencode/skills/loop-me/SKILL.md`

## m365-entra-attack

Microsoft 365 / Entra ID red-team attack chain — current 2026 reality. AADSTS code reference, user enumeration vectors (with hardening status), Smart Lockout math, Conditional Access bypass options, ROPC + SAML SSO browser flow, Burp/Playwright templates. Built from authorized red-team work where ROPC spray surfaced pre-existing lockouts and CA-blocked credentials, plus real-time external attacker activity correlation. Use for any M365/Entra credential attack, password spray, user enumeration, CA-bypass exploration, or active-attacker-detection scenario.

`/data/data/com.termux/files/home/.config/opencode/skills/m365-entra-attack/SKILL.md`

## make-interfaces-feel-better

Apply concrete design-engineering details that make interfaces feel polished. Use when reviewing or improving UI spacing, typography, borders, shadows, motion, hit areas, icons, text wrapping, and interaction states.

`/data/data/com.termux/files/home/.config/opencode/skills/make-interfaces-feel-better/SKILL.md`

## managed-airflow-dag-authoring

Provides guidance for authoring Apache Airflow DAGs in Managed Service for Apache Airflow (MSAA; formerly Cloud Composer). Covers environment context discovery, Airflow 2 vs 3 compatibility, authoring best practices, and local/remote validation processes. Use when creating or extending an Airflow DAG. Don't use when authoring Python code unrelated to Airflow DAGs.

`/data/data/com.termux/files/home/.config/opencode/skills/managed-airflow-dag-authoring/SKILL.md`

## managed-airflow-dag-troubleshooting

Provides guidance for troubleshooting Apache Airflow DAGs (failed DAG runs and task instances) in Managed Service for Apache Airflow (MSAA; formerly Cloud Composer). Use when figuring out reasons for DAG run or task instance failures. Don't use when looking for overall recommendations for Managed Airflow environment performance.

`/data/data/com.termux/files/home/.config/opencode/skills/managed-airflow-dag-troubleshooting/SKILL.md`

## managed-airflow-migrations

Provides guidance for migrating Apache Airflow DAGs in Managed Service for Apache Airflow (MSAA; formerly Cloud Composer). Covers migration to Airflow 2.11.1 (MSAA Gen 2 and 3) and Airflow 3 (MSAA Gen 3), including environment inspection, GCS download/upload and scanning patterns for breaking changes. Use when migrating the DAG code to newer Airflow version. Don't use when checking DAG run failures unrelated to code migration.

`/data/data/com.termux/files/home/.config/opencode/skills/managed-airflow-migrations/SKILL.md`

## managed-airflow-recommendations

Provides recommendations and best practices for creating, configuring, tuning and optimizing Managed Service for Apache Airflow (MSAA; formerly Cloud Composer) environments. Use when the user asks for guidance, recommendations, or best practices on configuring Managed Airflow environments, scaling Airflow environments, preventing workload restarts, or analyzing system health. Don't use for troubleshooting individual DAG or task run failures, authoring DAGs, or migrating DAGs to newer Airflow versions.

`/data/data/com.termux/files/home/.config/opencode/skills/managed-airflow-recommendations/SKILL.md`

## market-research

Conduct market research, competitive analysis, investor due diligence, and industry intelligence with source attribution and decision-oriented summaries. Use when the user wants market sizing, competitor comparisons, fund research, technology scans, or research that informs business decisions.

`/data/data/com.termux/files/home/.config/opencode/skills/market-research/SKILL.md`

## marketing-council

When the user wants several expert takes on a marketing decision, or asks what a famous marketer would say about it: a simulated board (Seth Godin, David Ogilvy, April Dunford, Byron Sharp, and more), each grounded in their documented frameworks, where they disagree, and a recommendation. To execute, hand off to the relevant skill.

`/data/data/com.termux/files/home/.config/opencode/skills/marketing-council/SKILL.md`

## marketing-ideas

When the user wants marketing ideas or growth tactics for a software product, or asks what to try to get attention or the next customers with little time or budget, or after the obvious channels. Draws on a library of 139 ideas. For a specific channel, see that skill (ads, social, emails, and others). For a full plan, see marketing-plan.

`/data/data/com.termux/files/home/.config/opencode/skills/marketing-ideas/SKILL.md`

## marketing-loops

When the user wants a recurring marketing job an AI agent runs on a cadence or trigger, or asks what a weekly or daily automated check should do, remember, and when it should stop: SEO and ads checks, churn watches, outbound triage. For one-off ideas, see marketing-ideas. For the test loop, see ab-testing.

`/data/data/com.termux/files/home/.config/opencode/skills/marketing-loops/SKILL.md`

## marketing-plan

When the user wants a full marketing or go-to-market plan for a client, an advised company, or their own product, or asks how to sequence or prioritize several initiatives with a fixed team and budget: channels, budget, team, goals across AARRR, market sizing. For positioning first, see product-marketing. For ideas only, see marketing-ideas.

`/data/data/com.termux/files/home/.config/opencode/skills/marketing-plan/SKILL.md`

## marketing-psychology

When the user wants to apply psychology to marketing, or asks why buyers behave or value things as they do, or whether a persuasion tactic is honest: biases, mental models, anchoring, social proof, scarcity, loss aversion, framing. For a page, see cro. For pricing tactics, see pricing. For copy, see copywriting.

`/data/data/com.termux/files/home/.config/opencode/skills/marketing-psychology/SKILL.md`

## mcp-dependency-review

Statically review MCP configuration for mutable package references before approval or CI, without executing discovered MCP servers.

`/data/data/com.termux/files/home/.config/opencode/skills/mcp-dependency-review/SKILL.md`

## mcp-server-patterns

Build MCP servers with Node/TypeScript SDK — tools, resources, prompts, Zod validation, stdio vs Streamable HTTP. Use Context7 or official MCP docs for latest API. Use when building or debugging an MCP server — tools, resources, prompts, validation, or transport choice.

`/data/data/com.termux/files/home/.config/opencode/skills/mcp-server-patterns/SKILL.md`

## media-use

Get or make any media for a HyperFrames video - music, sound effects, images, icons, logos, voiceover, avatar and generated video, transcripts, cutouts, colour grades and looks - with HeyGen or free local tools, and mix placed audio. Also for footage that looks dark, flat or dull, or should be stylized or hidden.

`/data/data/com.termux/files/home/.config/opencode/skills/media-use/SKILL.md`

## meme-coin-audit

Meme coin and token security audit — rug pull detection (honeypot, hidden mint, fee manipulation, LP lock bypass), Solana SPL token analysis (freeze authority, mint authority, metadata mutability), Token-2022 extension risks (transfer hooks, permanent delegate), DEX liquidity pool attacks (sandwich amplification, LP drain, bonding curve exploits), pump.fun/Raydium/Jupiter integration risks, and real exploit examples from 2024-2025. Use for any token audit, rug pull assessment, meme coin security review, or pre-investment due diligence.

`/data/data/com.termux/files/home/.config/opencode/skills/meme-coin-audit/SKILL.md`

## metric-reconciliation

Reconcile two reports that disagree on the same metric before anyone acts on either number. Use when two dashboards, exports, APIs, or agent summaries show different values for the same metric (revenue, signups, orders, spend, churn) or when asked why the numbers do not match. Produces a six-field comparison spec, a bridge that accounts for every unit of the gap, the owning system for the definition, and a recurring check that keeps the number consistent.

`/data/data/com.termux/files/home/.config/opencode/skills/metric-reconciliation/SKILL.md`

## mid-engagement-ir-detection

Methodology for detecting client SOC patches, attacker activity, and security-state changes that occur DURING a red-team engagement — and converting those observations into deliverable findings. Built from authorized red-team work where the client patched a confirmed SQLi within 30 minutes of detection AND an external attacker locked multiple new accounts during a single test session. Use when (a) running ANY active engagement against a monitored target, (b) a previously-confirmed finding stops reproducing, (c) baseline timing shifts unexpectedly, or (d) you notice response patterns changing during testing.

`/data/data/com.termux/files/home/.config/opencode/skills/mid-engagement-ir-detection/SKILL.md`

## migrate-to-rust

Clones, analyzes, plans, and migrates legacy codebases (C++, Fortran, Java, Python, C, Shell) from a GitHub URL or local directory to a modern, high-performance, deterministic, 100% Safe Rust architecture, tracking live telemetry across every task bucket, test failure/fix cycle, and Profile-Guided Optimization (PGO) stage, and producing a first-person AI storytelling report and interactive HTML infographic. Use when migrating a GitHub repository or local codebase to Rust, porting legacy C++, Fortran, Python, or Java workloads to memory-safe Rust, designing Struct-of-Arrays (SoA) or SIMD Rust architectures, or optimizing Rust ports with LLVM PGO. Don't use for unrelated non-Rust refactoring or single-line syntax questions.

`/data/data/com.termux/files/home/.config/opencode/skills/migrate-to-rust/SKILL.md`

## migrate-to-shoehorn

Migrate test files from `as` type assertions to @total-typescript/shoehorn. Use when user mentions shoehorn, wants to replace `as` in tests, or needs partial test data.

`/data/data/com.termux/files/home/.config/opencode/skills/migrate-to-shoehorn/SKILL.md`

## ml-adoption-playbook

End-to-end methodology for AI agents and software engineers to add machine learning algorithms to existing non-ML codebases. Covers problem framing, data readiness, architectural decoupling, and baseline model integration. Use when adding a machine learning capability to a codebase that has none, from problem framing through a baseline model.

`/data/data/com.termux/files/home/.config/opencode/skills/ml-adoption-playbook/SKILL.md`

## mldiagnostics-byo-profile

Opens and imports existing standalone XProf .xplane.pb trace files from Cloud Storage (GCS) or local disk into managed Cloud XProf as Bring-Your-Own-Profile (BYO) runs using gcloud alpha mldiagnostics. Use when viewing offline TPU or GPU .xplane.pb traces in managed XProf without a live workload, staging local or bucket-root traces into a scanned GCS prefix, fixing empty scanned session lists, 30-second timeouts, or P4SA GCS permission errors, or cleaning up imported BYO runs. Don't use for live profiling on active training runs (use mldiagnostics-profile-capture), failure, hang, or automated profile analysis (use mldiagnostics-run-analysis), deep HLO/roofline analysis, discovering existing training runs (use mldiagnostics-mlrun-discovery), or cluster and daemon setup (use mldiagnostics-infra-setup).

`/data/data/com.termux/files/home/.config/opencode/skills/mldiagnostics-byo-profile/SKILL.md`

## mldiagnostics-infra-setup

Sets up and audits Google Cloud ML Diagnostics infrastructure for TPU and GPU training workloads on GKE Standard, Slurm (Cluster Director), and Compute Engine VMs, covering Cluster Director APIs, least-privilege IAM, Cloud Logging Log Analytics, managed add-ons, node daemons, and optional OpenTelemetry routing. Use when enabling ML Diagnostics on a Google Cloud project or cluster, onboarding GKE/Slurm/VM fleets, or fixing missing ML Diagnostics charts, mldiagnostics-daemon or diagon-daemon 403 pull errors, or daemon heartbeat failures. Don't use for editing Python training code or SDK parameters, enriching Kubernetes workload manifests (JobSet, LeaderWorkerSet, RayJob), discovering runs (use mldiagnostics-mlrun-discovery), capturing live profiles (use mldiagnostics-profile-capture), importing .xplane.pb traces (use mldiagnostics-byo-profile), or diagnosing run failures and monitored events (use mldiagnostics-run-analysis).

`/data/data/com.termux/files/home/.config/opencode/skills/mldiagnostics-infra-setup/SKILL.md`

## mldiagnostics-mlrun-discovery

Finds, lists, filters, and inspects TPU and GPU training runs, workload mappings, profiler targets, and XProf sessions in Google Cloud ML Diagnostics across GKE, Slurm (Cluster Director), and Compute Engine VMs using gcloud alpha mldiagnostics. Use when locating a training run or mlrun ID from a GKE Job/JobSet, Slurm job ID, or VM workload name, listing active, failed, or recent runs, comparing run configs, or retrieving GCS profile paths, host topology, and Cloud Console or XProf dashboard URIs. Don't use for triggering live profile captures (use mldiagnostics-profile-capture), root-cause or monitored-event analysis (use mldiagnostics-run-analysis), importing standalone GCS or local traces (use mldiagnostics-byo-profile), or cluster and daemon setup (use mldiagnostics-infra-setup).

`/data/data/com.termux/files/home/.config/opencode/skills/mldiagnostics-mlrun-discovery/SKILL.md`

## mldiagnostics-profile-capture

Profiles active TPU and GPU training workloads on GKE, Slurm (Cluster Director), and Compute Engine VMs using managed Cloud XProf and gcloud alpha mldiagnostics: triggers live on-demand XProf captures, manages Preview continuous profiling sweeps and snapshots, and troubleshoots failed captures. Use when profiling a running JAX, PyTorch, or TorchTPU job, taking a live XProf trace or continuous snapshot, or fixing missing profiler targets, port 9999 errors, or FAILED_PRECONDITION capture errors. Don't use for discovering ML runs without a capture request (use mldiagnostics-mlrun-discovery), importing existing GCS or local .xplane.pb traces (use mldiagnostics-byo-profile), diagnosing run failures, hangs, or monitored events (use mldiagnostics-run-analysis), deep HLO or roofline trace analysis, cluster or daemon setup (use mldiagnostics-infra-setup), or SDK code edits.

`/data/data/com.termux/files/home/.config/opencode/skills/mldiagnostics-profile-capture/SKILL.md`

## mldiagnostics-run-analysis

Summarizes failures, hangs, performance regressions, and automated XProf analysis reports for Google Cloud ML Diagnostics MachineLearningRuns across GKE, Slurm (Cluster Director), and Compute Engine / Custom workloads. Inspects monitored events and analyzerReports, runs user-triggered ON_DEMAND_ANALYSIS checks using gcloud alpha mldiagnostics, retrieves automated profile /analysis JSON reports, and routes deep trace or cluster triage to specialized tools. Use when diagnosing why an ML run failed, stalled, or slowed down, triggering an on-demand performance or slice-health check, or fetching an automated profile analysis summary. Don't use for discovering unknown run IDs or workload inventory (use mldiagnostics-mlrun-discovery), capturing live XProf traces (use mldiagnostics-profile-capture), importing standalone GCS traces (use mldiagnostics-byo-profile), cluster or daemon setup (use mldiagnostics-infra-setup), or raw trace timeline and HLO analysis in XProf UI.

`/data/data/com.termux/files/home/.config/opencode/skills/mldiagnostics-run-analysis/SKILL.md`

## mle-workflow

Production machine-learning engineering workflow for data contracts, reproducible training, model evaluation, deployment, monitoring, and rollback. Use when building, reviewing, or hardening ML systems beyond one-off notebooks.

`/data/data/com.termux/files/home/.config/opencode/skills/mle-workflow/SKILL.md`

## module-governance

Establish or maintain a business module's local agent instructions, domain-context links, and interface ownership when implementing a new module or changing its responsibilities. Reuse project-level rules and existing ECC workflows; ordinary bug fixes, styling, and read-only design discussions do not start module documentation setup.

`/data/data/com.termux/files/home/.config/opencode/skills/module-governance/SKILL.md`

## module-regression

Govern cross-module regression in large repositories with a REGRESSION.md ledger that records each module's downstream consumers and executable acceptance command. After a change, run the changed module and every affected downstream command, and use observed exit codes as regression evidence under the project's delivery policy. Use for module regression, regression ledgers, impact audits, downstream verification, and changes where modifying A may break B.

`/data/data/com.termux/files/home/.config/opencode/skills/module-regression/SKILL.md`

## motion-advanced

Advanced motion patterns for React / Next.js — drag & drop, gestures, text animations, SVG path drawing, custom hooks, imperative sequences (useAnimate), loaders, and the full API decision tree. Requires motion-foundations. Use when building drag and drop, gestures, text or SVG animation, or imperative animation sequences in React or Next.js.

`/data/data/com.termux/files/home/.config/opencode/skills/motion-advanced/SKILL.md`

## motion-foundations

Motion tokens, spring presets, performance rules, device adaptation, accessibility enforcement, and SSR safety for React / Next.js using motion/react. Foundation layer — all other motion skills depend on this. Use when setting up motion tokens, spring presets, reduced-motion handling, or SSR-safe animation in React or Next.js.

`/data/data/com.termux/files/home/.config/opencode/skills/motion-foundations/SKILL.md`

## motion-patterns

Production-ready animation patterns for React / Next.js — button, modal, toast, stagger, page transitions, exit animations, scroll, and layout — built on motion-foundations tokens and springs. Use when animating a specific UI element in React or Next.js — button, modal, toast, stagger, page transition, or scroll.

`/data/data/com.termux/files/home/.config/opencode/skills/motion-patterns/SKILL.md`

## mybatis-patterns

MyBatis and MyBatis-Spring patterns for mapper design, XML and annotation SQL, result mapping, dynamic SQL safety, transactions, batching, pagination, and query performance. Use when building or reviewing Java persistence code with MyBatis, Spring Boot, MyBatis-Spring, or MyBatis-based legacy applications.

`/data/data/com.termux/files/home/.config/opencode/skills/mybatis-patterns/SKILL.md`

## mysql-patterns

MySQL and MariaDB schema, query, indexing, transaction, replication, and connection-pool patterns for production backends. Use when designing MySQL or MariaDB schemas and indexes, or when a query, transaction, or replica lags.

`/data/data/com.termux/files/home/.config/opencode/skills/mysql-patterns/SKILL.md`

## nestjs-patterns

NestJS architecture patterns for modules, controllers, providers, DTO validation, guards, interceptors, config, and production-grade TypeScript backends. Use when building or reviewing a NestJS backend — modules, providers, DTO validation, guards, or interceptors.

`/data/data/com.termux/files/home/.config/opencode/skills/nestjs-patterns/SKILL.md`

## nextjs-turbopack

Next.js 16+ and Turbopack guidance — incremental Rust bundling, file-system caching, faster dev startup and HMR, Turbopack vs webpack tradeoffs, and the middleware.ts to proxy.ts filename change. Use when developing or debugging Next.js 16+ apps, diagnosing slow dev startup or hot reload, choosing between bundlers, or reviewing middleware/proxy file naming.

`/data/data/com.termux/files/home/.config/opencode/skills/nextjs-turbopack/SKILL.md`

## nuxt4-patterns

Nuxt 4 app patterns for hydration safety, performance, route rules, lazy loading, and SSR-safe data fetching with useFetch and useAsyncData. Use when building or reviewing a Nuxt 4 app, or debugging hydration mismatches and SSR-safe data fetching.

`/data/data/com.termux/files/home/.config/opencode/skills/nuxt4-patterns/SKILL.md`

## nvidia-ontology-management

Model and publish Auto Ontology semantics. Use for terms, relationships, measures, imports, MCP write requests, and governed results; not deployment or querying.

`/data/data/com.termux/files/home/.config/opencode/skills/nvidia-ontology-management/SKILL.md`

## nvidia-ontology-query

Query Auto Ontology and validate what it returns. Use for MCP or REST access, readiness, auth, conversations, empty or unanswered ask_question results, and checking generated SQL and rows for wrong measures, units, populations, lineage, joins, source columns, or truncation.

`/data/data/com.termux/files/home/.config/opencode/skills/nvidia-ontology-query/SKILL.md`

## nvidia-ontology-setup

Set up or troubleshoot the Auto Ontology runtime. Use for Helm (the official install), Docker Compose, developer setup, and MCP connection to an existing deployment.

`/data/data/com.termux/files/home/.config/opencode/skills/nvidia-ontology-setup/SKILL.md`

## observability-and-instrumentation

Instruments code so production behavior is visible and diagnosable. Use when adding logging, metrics, tracing, or alerting. Use when shipping any feature that runs in production and you need evidence it works. Use when production issues are reported but you can't tell what happened from the available data.

`/data/data/com.termux/files/home/.config/opencode/skills/observability-and-instrumentation/SKILL.md`

## offensive-active-directory

Active Directory attack methodology for internal network red team engagements. Covers reconnaissance (BloodHound, PowerView, ADExplorer), credential abuse (Kerberoasting, ASREProasting, NTLM relay, LLMNR/NBT-NS poisoning), privilege escalation (ACL abuse, GPO abuse, unconstrained/constrained delegation), lateral movement (Pass-the-Hash, Pass-the-Ticket, Overpass-the-Hash, WMI/WinRM/PsExec), persistence (Golden/Silver/Diamond Tickets, DCSync, DCShadow, AdminSDHolder, Skeleton Key), forest trust attacks, ADCS abuse (ESC1-ESC15), and modern MDI/Defender for Identity evasion. Use when assessing on-prem AD, hybrid AD/Entra ID environments, or ADCS deployments.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-active-directory/SKILL.md`

## offensive-advanced-redteam

Comprehensive red team operations methodology covering full engagement lifecycle from planning through reporting. Addresses engagement scoping and rules of engagement negotiation, multi-tier C2 infrastructure design with redirectors and domain fronting, malleable traffic profiles and beacon tradecraft, OPSEC discipline including attribution avoidance and indicator management, EDR and AMSI evasion techniques using direct syscalls and unhooking, data collection with chain-of-custody controls, and structured reporting with purple team debrief workflows. Covers assumed-breach, external-to-internal, insider threat, and hybrid physical-cyber engagement scenarios with MITRE ATT&CK mapping throughout. Targets operators planning or executing adversary simulation engagements against mature defenders.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-advanced-redteam/SKILL.md`

## offensive-anti-forensics

Anti-forensics and evidence destruction techniques for red team operators conducting authorized engagements. Covers log clearing on Windows (wevtutil, Clear-EventLog, ETW provider patching) and Linux (journal truncation, utmp/wtmp binary editing, syslog manipulation), timestamp manipulation via Timestomp and SetMACE to defeat timeline analysis, filesystem-level anti-forensics including NTFS Alternate Data Streams for payload hiding and secure deletion with sdelete/shred, memory artifact removal to counter live forensics, disk artifact manipulation targeting MFT entries and USN journal records, network forensics evasion through encrypted C2 channels and DNS-over-HTTPS tunneling, and anti-VM/sandbox detection to avoid dynamic analysis environments. Tools: Timestomp, wevtutil, sdelete, shred, MimiPenguin, Invoke-Phant0m. Aligns to MITRE ATT&CK T1070 (Indicator Removal), T1027 (Obfuscated Files or Information), T1497 (Virtualization/Sandbox Evasion). Each technique includes the forensic artifact it targets, the destruction or manipulation method, and the defender perspective so operators understand detection gaps they must account for.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-anti-forensics/SKILL.md`

## offensive-basic-exploitation

Week 5 exploit development curriculum. Foundational exploitation techniques: controlling EIP/RIP, ROP chain construction, ret2libc, shellcode injection, heap spraying, bypass techniques for ASLR/NX/stack canaries. Use when building initial PoCs or understanding classic exploitation primitives.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-basic-exploitation/SKILL.md`

## offensive-bluetooth-ble

Bluetooth Low Energy (BLE) attack methodology — GATT enumeration, characteristic read/write without auth, pairing downgrade (Just Works forced), LE Secure Connections bypass, MITM via active relay, sniffing with Sniffle (TI CC1352) / Ubertooth / Frontline, encryption key extraction (LE Legacy Pairing crackable, LE Secure Connections strong), proximity authentication abuse (cars, locks), and companion-app trust analysis. Use for IoT BLE devices, smart locks, fitness trackers, medical devices, BLE beacons, or any device pairing over BLE.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-bluetooth-ble/SKILL.md`

## offensive-bluetooth-classic

Bluetooth Classic (BR/EDR) attack methodology — device discovery, service enumeration via SDP, LMP/L2CAP layer attacks, legacy PIN cracking (BlueBorne / KNOB), Bluetooth file-transfer abuse (BlueSnarfing legacy), unauthenticated profile abuse (HSP, HFP, OPP), and modern relevance against older industrial / automotive / accessory targets. Use when in-scope devices use Bluetooth Classic (Bluetooth ≤ 4.0 BR/EDR) — common in legacy car kits, industrial sensors, older medical devices, and audio accessories.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-bluetooth-classic/SKILL.md`

## offensive-bug-identification

Systematic bug identification methodology: source code review patterns, black-box testing strategies, taint analysis, dangerous function hunting, data flow tracing, and automated scanning setup. Use for code audits, bug bounty triage, or building vulnerability identification pipelines.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-bug-identification/SKILL.md`

## offensive-c2-frameworks

Command and Control framework deployment, configuration, and operational tradecraft for red team engagements. Covers Cobalt Strike (malleable C2 profiles, Beacon types HTTP/HTTPS/DNS/SMB, Beacon Object Files for in-memory execution, sleep and jitter tuning, named pipe pivoting), Sliver (implant generation across mTLS/WireGuard/DNS transport, operator multiplayer mode, armory extensions), Mythic (agent ecosystem with Apollo/Poseidon/Medusa, C2 profile configuration, translation containers), Havoc (Demon agent with sleep obfuscation via Ekko/Zilean, indirect syscalls, dotnet inline execution), Metasploit (msfvenom payload generation, multi/handler staging, Meterpreter post-exploitation modules), redirector architecture using Apache mod_rewrite and Nginx, domain fronting through CDN providers, DNS-based C2 for restrictive network egress, and TLS certificate management for infrastructure OPSEC. Tools: Cobalt Strike, Sliver, Mythic, Havoc, Metasploit Framework. Aligns to MITRE ATT&CK T1071 (Application Layer Protocol), T1573 (Encrypted Channel), T1090 (Proxy/Connection Proxy).

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-c2-frameworks/SKILL.md`

## offensive-crash-analysis

Week 4 exploit development curriculum. Crash triage and analysis methodology: WinDbg/GDB analysis, ASAN/MSAN output interpretation, exploitability assessment, register/stack trace reading, root cause identification. Use when analyzing crash dumps, assessing exploitability, or understanding fuzzer-generated crashes.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-crash-analysis/SKILL.md`

## offensive-crypto-attacks

Systematic methodology for identifying and exploiting cryptographic implementation weaknesses in real-world applications. Covers padding oracle attacks against CBC-mode ciphers with PKCS7 padding (Vaudenay's original attack through modern padbuster automation), ECB mode exploitation including block cut-and-paste and byte-at-a-time decryption, hash length extension attacks against SHA1/SHA256/MD5-based MACs using HashPump, RSA vulnerabilities including small public exponent, common modulus, Bleichenbacher PKCS1v1.5 padding oracle, and Coppersmith's method for partial key recovery. Addresses weak PRNG exploitation targeting time-seeded generators and Mersenne Twister MT19937 state recovery from observed outputs, timing side-channel attacks against comparison operations, nonce reuse in AES-GCM leading to authentication key recovery, and key derivation weaknesses including insufficient iteration counts and missing salts. Primary tooling includes padbuster, RsaCtfTool, hashpump, and PyCryptodome for building custom exploit payloads. Maps to CWE-327 (Use of a Broken or Risky Cryptographic Algorithm), CWE-328 (Use of Weak Hash), and CWE-330 (Use of Insufficiently Random Values). Emphasizes black-box identification of vulnerable implementations before transitioning to targeted exploitation.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-crypto-attacks/SKILL.md`

## offensive-data-exfiltration

Dense methodology covering DNS exfiltration (dnscat2, iodine, dns2tcp), HTTPS tunneling (domain fronting, CDN abuse, legitimate service channels), ICMP tunneling (icmpsh, ptunnel-ng), cloud storage dead drops (S3 presigned URLs, Azure Blob SAS tokens, GCS signed URLs), email-based exfil (SMTP, EWS, draft method), steganography (image, audio, document metadata), encoding/encryption (base64 chunking, XOR, AES), covert channels (custom protocol tunneling, HTTP header encoding, timing channels), and data staging (compression, splitting, encryption). Tools: dnscat2, iodine, dns2tcp, PacketWhisper, chisel, stunnel, icmpsh, ptunnel-ng, steghide, zsteg, OpenStego. MITRE ATT&CK: T1048 (Exfiltration Over Alternative Protocol), T1041 (Exfiltration Over C2 Channel), T1567 (Exfiltration Over Web Service), T1029 (Scheduled Transfer), T1030 (Data Transfer Size Limits), T1132 (Data Encoding), T1001 (Data Obfuscation). Use when planning or executing data exfiltration during authorized red team engagements or post-exploitation.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-data-exfiltration/SKILL.md`

## offensive-deauth-disassoc

Deauthentication and disassociation attacks against 802.11 networks — targeted single-client deauth for handshake capture, broadcast deauth for DoS (with authorization), action-frame attacks bypassing 802.11w (PMF), beacon flooding, mdk4 / aireplay-ng tooling, and rate-limit / PMF-aware operation. Use to coerce client reconnection (handshake capture, evil-twin roaming), as targeted DoS, or to test PMF posture.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-deauth-disassoc/SKILL.md`

## offensive-edr-evasion

EDR evasion offensive checklist: hook unhooking (user/kernel), direct syscalls, PPID spoofing, process injection variants, AMSI bypass, ETW patching, memory encryption, and behavior-based evasion. Use when planning EDR bypass during red team engagements or researching AV/EDR evasion techniques.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-edr-evasion/SKILL.md`

## offensive-evil-twin

Evil Twin / KARMA / Mana access point methodology — rogue AP construction with hostapd-mana / wifiphisher / airgeddon, KARMA universal probe response, Mana selective probe response, captive portal phishing, deauth-driven client coercion to attacker AP, MAC randomization defeat via PNL leak analysis, post-association MITM (DNS, ARP, transparent proxy), credential capture for portal/web/SMB, and detection-evasion tactics. Use to coerce client devices onto an attacker-controlled AP, intercept their traffic, harvest credentials, or deliver payloads via captive portal.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-evil-twin/SKILL.md`

## offensive-exploit-dev-course

Full exploit development course roadmap and syllabus: weekly topics, recommended reading, lab setup, and learning path from vulnerability classes through advanced exploitation. Use to structure exploit dev training or onboard new researchers.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-exploit-dev-course/SKILL.md`

## offensive-exploit-development

Exploit development operational guide: environment setup, debugging workflow, PoC development lifecycle, writing reliable exploits, using pwntools/pwndbg, heap exploitation techniques, and weaponization considerations. Use when actively developing exploits or setting up an exploit dev environment.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-exploit-development/SKILL.md`

## offensive-fuzzing-course

Week 2 of the exploit development curriculum. Covers fuzzing methodology: target selection, corpus generation, coverage-guided fuzzing with AFL++/libFuzzer, structured fuzzing, and triage/deduplication. Use when setting up fuzz campaigns, selecting harness strategies, or triaging fuzzer output.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-fuzzing-course/SKILL.md`

## offensive-fuzzing

Practical offensive fuzzing methodology covering target identification, fuzzer selection (AFL++, libFuzzer, Honggfuzz, Boofuzz, syzkaller), harness writing, corpus curation, mutation strategies, coverage measurement, and crash triage. Use when setting up or running fuzz campaigns against any target: file parsers, network protocols, kernel drivers, EDR engines, embedded firmware, or language runtimes.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-fuzzing/SKILL.md`

## offensive-initial-access

Initial access techniques checklist: phishing (spear/smishing), credential stuffing, exposed service exploitation, supply chain attacks, watering hole, VPN/RDP brute force, public-facing application exploitation. Maps to MITRE ATT&CK TA0001. Use when planning initial access phases of red team engagements.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-initial-access/SKILL.md`

## offensive-iot

IoT and embedded device security testing methodology. Covers hardware reconnaissance (UART, JTAG, SWD, SPI flash, I2C EEPROM, eMMC chip-off), firmware acquisition (vendor portals, OTA capture, flash dump, binwalk extraction), firmware analysis (filesystem mounting, binary triage, hardcoded secrets, default credential discovery), bootloader attacks (U-Boot console, secure-boot bypass, fault injection), runtime attacks on embedded Linux/RTOS (busybox CVEs, MTD writes, /dev/mem), wireless protocol attacks (Zigbee, BLE, Z-Wave, LoRaWAN, Thread/Matter, sub-GHz), MQTT/CoAP/Modbus/BACnet/OPC-UA exploitation, mobile companion app analysis, cloud-IoT API abuse, and side-channel/glitching basics. Use for IoT pentest, smart-home assessment, ICS/OT testing, or embedded vulnerability research.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-iot/SKILL.md`

## offensive-keylogger-arch

Low-level keylogger architecture design: kernel driver hooks (WH_KEYBOARD_LL, SetWindowsHookEx), ETW-based input capture, user-mode vs kernel-mode approaches, stealth techniques, and data exfiltration. Use for understanding input capture mechanisms, EDR evasion research, or malware architecture analysis.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-keylogger-arch/SKILL.md`

## offensive-krack-fragattacks

KRACK (CVE-2017-13077..082) and FragAttacks (CVE-2020-24586..588 + 26139-26147) — key reinstallation, fragmentation, and aggregation attacks against WPA2 supplicants. Covers Vanhoef's test scripts, viability against modern patched stacks (mostly mitigated post-2021), residual unpatched embedded devices and IoT vendors, and the practical limitations of these attacks in modern engagements. Use when assessing legacy supplicants, embedded clients, or vendors with poor patch cadence.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-krack-fragattacks/SKILL.md`

## offensive-lateral-movement

Comprehensive lateral movement tradecraft for authorized red team engagements covering credential-based movement (pass-the-hash, pass-the-ticket, overpass-the-hash), NTLM relay attacks (ntlmrelayx with PetitPotam, DFSCoerce, PrinterBug coercion), remote execution protocols (WMI, WinRM, DCOM, PsExec and alternatives), RDP session hijacking, and network pivoting through tunneling tools (chisel, ligolo-ng, SSH tunnels, SOCKS proxies). Provides operator-ready command sequences for mimikatz, crackmapexec/netexec, impacket suite, and evil-winrm with emphasis on OPSEC considerations, SMB signing bypass, and detection evasion. Maps to MITRE ATT&CK T1021 (Remote Services), T1550 (Use Alternate Authentication Material), and sub-techniques. Includes defender-perspective detection guidance for blue team awareness and a rapid engagement cheatsheet for common lateral movement scenarios encountered during internal penetration tests and assumed-breach exercises.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-lateral-movement/SKILL.md`

## offensive-linux-privesc

Comprehensive Linux privilege escalation methodology for offensive security engagements. Covers the full attack surface from a low-privilege shell to root: SUID/SGID binary abuse via GTFOBins, Linux capabilities exploitation (cap_setuid, cap_dac_override, cap_dac_read_search), sudo misconfigurations including NOPASSWD rules and Baron Samedit (CVE-2021-3156), cron job abuse through writable scripts, PATH hijacking, and wildcard injection with tar/rsync/chown. Includes writable /etc/passwd attacks, NFS no_root_squash exploitation, kernel exploits (DirtyPipe CVE-2022-0847, DirtyCow CVE-2016-5195, PwnKit CVE-2021-4034), Docker group container escapes, LD_PRELOAD and LD_LIBRARY_PATH hijacking for shared library injection, systemd service misconfigurations, and sensitive file enumeration for credential harvesting. Integrates automated enumeration with LinPEAS, linux-exploit-suggester, pspy for process monitoring, and GTFOBins for binary exploitation. Each technique includes detection signatures and defender-side visibility to support purple team operations. Maps to MITRE ATT&CK T1548 (Abuse Elevation Control Mechanism) and related sub-techniques. Designed for authorized penetration testing, red team engagements, and CTF competitions where you hold a low-privilege shell and need to escalate to root.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-linux-privesc/SKILL.md`

## offensive-lorawan-sub-ghz

LoRaWAN and sub-GHz (433 / 868 / 915 MHz) attack methodology — LoRaWAN ABP/OTAA join attack, network/session key reuse, frame counter replay, downlink injection on TTN/Helium-style networks, sub-GHz protocol replay (KeeLoq garage doors, fixed-code remotes, TPMS spoofing, smart plug telemetry), HackRF / RTL-SDR / Flipper Zero workflows, signal analysis with Inspectrum / Universal Radio Hacker, and reconstruction of proprietary packet formats. Use for LoRaWAN deployments (smart cities, asset tracking, industrial telemetry), or any wireless device using the unlicensed 433/868/915 MHz bands (garage openers, doorbells, IoT sensors, RC equipment).

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-lorawan-sub-ghz/SKILL.md`

## offensive-mitigations

Security mitigation reference and bypass catalog: ASLR, DEP/NX, RELRO, stack canaries, CFI, sandboxing, seccomp. Covers both detection of enabled mitigations and known bypass techniques. Use when assessing target hardening or planning exploit mitigation bypasses.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-mitigations/SKILL.md`

## offensive-netexec

Use this skill whenever the user asks about NetExec (nxc) — a network exploitation and post-exploitation tool for Active Directory environments. Triggers include: any mention of 'nxc', 'netexec', 'crackmapexec' successor questions, AD enumeration, SMB/LDAP/WinRM/MSSQL/SSH/RDP/VNC/WMI/FTP/NFS protocol attacks, password spraying, credential dumping (SAM, NTDS, LSASS, DPAPI), Kerberoasting, ASREPRoasting, lateral movement, BloodHound collection, module usage, or any pentest workflow involving Windows domain environments. This skill covers ALL protocols, ALL modules, and ALL core features of NetExec. Always provide full command examples with correct flags and options.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-netexec/SKILL.md`

## offensive-network-attacks

Dense description covering ARP spoofing, LLMNR/NBT-NS/mDNS poisoning, DNS poisoning, MITM attacks, VLAN hopping, DHCP attacks, 802.1X/NAC bypass, IPv6 attacks. Tools: Bettercap, Responder, mitm6, Ettercap, Wireshark. MITRE T1557, T1040. Use when conducting internal network assessments or testing Layer 2/3 attack surface.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-network-attacks/SKILL.md`

## offensive-osint

Operational arsenal for authorized external red-team and bug-bounty recon. Concrete probes, wordlists, regexes, dorks, curl one-liners for: subdomain enum, GraphQL/Swagger/REST discovery, identity fabric (Entra/Okta/ADFS/Google/SAML/M365 deep — Teams/SharePoint/OneDrive), cloud bucket enum (S3/GCS/Azure), CDN/WAF bypass, origin discovery, vendor fingerprinting (Citrix/F5/Pulse/Fortinet/PaloAlto/Cisco/VMware), CI/CD exposure, 48-pattern secret-scan catalog (AWS/GCP/GitHub/Stripe/Slack/Anthropic/OpenAI/Atlassian/DataDog/npm/PyPI), Postman workspaces, breach correlation (HudsonRock/HIBP/DeHashed/IntelX), TLS/JA3 audit, certificate transparency, JS endpoint extraction, package registry leaks, mobile/APK recon, sat imagery, sector-specific recon (healthcare DICOM, finance SWIFT, ICS/SCADA Modbus/BACnet). Detail content in 15 modular reference files, loaded on demand. Use for any authorized recon: scoping, asset discovery, attack-path mapping, secret triage, severity scoring.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-osint/SKILL.md`

## offensive-persistence

Comprehensive persistence tradecraft for authorized red team engagements covering Windows and Linux mechanisms. Windows techniques include registry Run/RunOnce keys, scheduled tasks, WMI event subscriptions, DLL search order hijacking, COM object hijacking, Startup folder drops, service creation, Security Support Provider (SSP) DLL injection, and Active Directory persistence (AdminSDHolder abuse, DCShadow, Golden Ticket, Silver Ticket, Skeleton Key, SID History injection). Linux techniques include cron and at jobs, systemd timers and services, SSH authorized_keys injection, shell profile backdoors (.bashrc/.bash_profile), PAM module backdoors, LD_PRELOAD hijacking, kernel module rootkits, web shells, and Git hook abuse. Provides operator-ready command sequences for SharPersist, Impacket ticketer, schtasks, sc.exe, crontab, and systemctl with OPSEC considerations for each method. Maps to MITRE ATT&CK T1547 (Boot or Logon Autostart), T1053 (Scheduled Task/Job), T1546 (Event Triggered Execution), T1556 (Modify Authentication Process), and sub-techniques. Includes detection indicators and a rapid engagement cheatsheet.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-persistence/SKILL.md`

## offensive-phishing

Phishing campaign execution methodology for authorized red team engagements. Covers end-to-end campaign lifecycle: infrastructure provisioning (GoPhish, SMTP relay configuration, domain acquisition and aging, SPF/DKIM/DMARC alignment), payload delivery vectors (Office macro weaponization, HTA droppers, ISO/IMG container abuse, LNK shortcut hijacking, OneNote embedded payloads, HTML smuggling), email authentication bypass techniques (SPF softfail exploitation, DKIM replay attacks, display name spoofing, homoglyph and cousin domain registration), credential harvesting with MFA bypass (EvilGinx2 transparent proxy, Modlishka session relay, pixel-perfect HTML cloning), spear phishing pretext development informed by OSINT, email security gateway evasion, QR code phishing (quishing), and callback phishing for initial access. Integrates with GoPhish for campaign management, EvilGinx2 for adversary-in-the-middle credential interception, King Phisher for template design, and the Social Engineering Toolkit for payload generation. Maps to MITRE ATT&CK T1566 (Phishing) and sub-techniques T1566.001 (Spearphishing Attachment), T1566.002 (Spearphishing Link), T1566.003 (Spearphishing via Service). Assumes you have written authorization and a defined scope before any campaign execution.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-phishing/SKILL.md`

## offensive-shellcode

Shellcode development reference for offensive security engagements. Use when writing custom x86/x64 shellcode, implementing position-independent code (PIC), building shellcode loaders, evading AV/EDR detection, or converting PE files to shellcode. Covers null byte avoidance, API hashing, encoder/decoder patterns, staged vs stageless payloads, Windows PEB traversal, and cross-platform shellcode techniques.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-shellcode/SKILL.md`

## offensive-social-engineering

Social engineering attack techniques beyond email phishing for authorized red team and physical penetration testing engagements. Covers pretexting methodology (persona creation, authority and urgency psychological triggers, rapport building), vishing (voice phishing via caller ID spoofing, IVR system exploitation, VoIP infrastructure setup with Twilio/Asterisk), smishing (SMS-based phishing, carrier gateway abuse, short code impersonation), physical social engineering (tailgating and piggybacking, RFID badge cloning with Proxmark3, lock picking and bypass, dumpster diving for sensitive documents), USB drop attacks (Rubber Ducky keystroke injection, Bash Bunny multi-vector payloads, O.MG cable covert implants, BadUSB firmware attacks), watering hole attack planning and execution, and OSINT-driven targeting (LinkedIn harvesting, organizational chart reconstruction, employee pattern analysis). Integrates with the Social Engineering Toolkit for attack automation, Proxmark3 for RFID/NFC cloning, USB Rubber Ducky and Bash Bunny for physical payload delivery, and BeEF for browser exploitation. Maps to MITRE ATT&CK T1598 (Phishing for Information), T1566 (Phishing), T1091 (Replication Through Removable Media), and T1189 (Drive-by Compromise). All techniques require explicit written authorization and defined rules of engagement.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-social-engineering/SKILL.md`

## offensive-tls-attacks

Comprehensive methodology for auditing and exploiting TLS/SSL implementations and misconfigurations across network services and mobile applications. Covers protocol downgrade attacks including POODLE (CVE-2014-3566) against SSLv3 CBC padding, DROWN (CVE-2016-0800) cross-protocol attack leveraging SSLv2 export ciphers to decrypt TLS sessions, and FREAK (CVE-2015-0204) forcing RSA export-grade key exchange. Addresses BEAST (CVE-2011-3389) exploiting CBC IV predictability in TLS 1.0, CRIME (CVE-2012-4929) and BREACH targeting TLS-level and HTTP-level compression oracles respectively, and Heartbleed (CVE-2014-0160) for OpenSSL memory disclosure. Covers certificate validation bypass techniques for applications with improper hostname verification or chain validation, certificate pinning bypass using Frida and Objection for mobile application interception, HSTS bypass via NTP manipulation and subdomain exploitation, TLS 1.3 0-RTT replay attacks against non-idempotent endpoints, mutual TLS (mTLS) authentication attacks including client certificate theft and relay, and Certificate Transparency log monitoring for reconnaissance. Primary tooling includes testssl.sh for comprehensive TLS auditing, sslyze for Python-integrated scanning, sslscan for quick cipher enumeration, and tlsx for high-speed TLS probing at scale. Maps to CWE-295 (Improper Certificate Validation), CWE-319 (Cleartext Transmission of Sensitive Information), and CWE-757 (Selection of Less-Secure Algorithm During Negotiation).

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-tls-attacks/SKILL.md`

## offensive-vuln-classes

Exploit development curriculum covering core vulnerability classes with real-world CVE case studies: stack/heap buffer overflows, use-after-free, integer overflows, format strings, type confusion, and race conditions. Use when learning or teaching vuln classes, researching specific CVE patterns, or building exploit dev knowledge.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-vuln-classes/SKILL.md`

## offensive-wifi-recon

Wi-Fi reconnaissance methodology — adapter selection, monitor mode and packet injection setup, regulatory domain handling, multi-band airspace mapping, hidden SSID discovery, BSSID/ESSID/channel/PMF/encryption fingerprinting, client probe analysis, vendor OUI lookup, war-driving with Kismet/airodump-ng/Wigle, and structured airspace data capture for downstream attacks. Use at the start of any wireless engagement to build the target map before active attacks; covers 2.4 GHz, 5 GHz, and 6 GHz (Wi-Fi 6E) bands and adapter compatibility for each.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-wifi-recon/SKILL.md`

## offensive-wifi

Wireless / 802.11 attack methodology for red team engagements and wireless security assessments. Covers monitor-mode setup, WPA/WPA2-PSK handshake capture and PMKID attacks, WPA3 SAE downgrade and Dragonblood, WPA-Enterprise (EAP) attacks (MSCHAPv2 cracking, EAP-TLS cert theft, evil-twin RADIUS), Karma / Known Beacons / Mana evil twin attacks, captive-portal phishing, KRACK and FragAttacks, WPS Pixie Dust, deauthentication and disassociation attacks, rogue AP construction (hostapd-mana), 802.1X bypass, MAC randomization defeat, BLE/Zigbee/IEEE 802.15.4 sidebands, and Wi-Fi 6/6E/7 considerations. Use when scoping wireless pentest, war-driving an estate, or testing corporate wireless segmentation.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-wifi/SKILL.md`

## offensive-windows-boundaries

Windows security boundary taxonomy and attack surface enumeration: kernel/user boundary, sandbox boundaries (LPAC, AppContainer), COM/RPC boundaries, hypervisor boundary, trust level transitions. Use when planning privilege escalation paths, sandbox escapes, or understanding Windows security architecture.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-windows-boundaries/SKILL.md`

## offensive-windows-mitigations

Deep-dive on Windows exploit mitigations: ASLR, DEP/NX, CFG, CET/Shadow Stack, SEHOP, Heap Guard, ACG, Arbitrary Code Guard. Covers both the protection mechanism and known bypass techniques. Use when researching Windows exploit mitigations, planning bypass strategies, or understanding protection depth.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-windows-mitigations/SKILL.md`

## offensive-windows-privesc

Comprehensive Windows privilege escalation methodology for offensive security engagements. Covers the full attack surface from a standard user shell to NT AUTHORITY\\SYSTEM: token impersonation via SeImpersonate and SeAssignPrimaryToken privileges using JuicyPotato, PrintSpoofer, GodPotato, SweetPotato, and RoguePotato; service misconfigurations including unquoted service paths, weak service DACLs, writable service binaries, and insecure service creation permissions; AlwaysInstallElevated MSI exploitation; DLL hijacking through search order abuse, phantom DLL loading, and writable PATH directory injection; UAC bypass techniques via fodhelper.exe, eventvwr.exe, CMSTP, and environment variable manipulation; scheduled task abuse for writable task actions and new task creation; registry autorun exploitation for persistence and escalation; PrintNightmare (CVE-2021-34527) for remote and local privilege escalation; and credential harvesting from SAM database extraction, DPAPI blob decryption, LSA secret dumping, and Credential Manager enumeration. Integrates automated enumeration with WinPEAS, PowerUp, SharpUp, Seatbelt, and BeRoot. Each technique includes detection signatures and defender-side visibility for purple team operations. Maps to MITRE ATT&CK T1548 (Abuse Elevation Control Mechanism) and T1574 (Hijack Execution Flow). Designed for authorized penetration testing, red team engagements, and CTF competitions where you hold a standard user shell and need to escalate to SYSTEM or local Administrator.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-windows-privesc/SKILL.md`

## offensive-wpa-enterprise

WPA/WPA2/WPA3-Enterprise (802.1X / EAP) attack methodology — EAP method identification (PEAP-MSCHAPv2, EAP-TTLS, EAP-TLS, EAP-GTC, EAP-PWD, EAP-FAST), evil-twin RADIUS attacks with eaphammer for credential capture, MSCHAPv2 challenge-response cracking, EAP-TLS client certificate theft paths (DPAPI, NDES, AD CS auto-enrollment), supplicant validation bypass (missing server cert validation, missing CN pinning, BYOD misconfigurations), and post-capture pivots into AD via cracked domain credentials. Use for corporate Wi-Fi engagements where the network is 802.1X authenticated.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-wpa-enterprise/SKILL.md`

## offensive-wpa2-psk

WPA/WPA2-PSK attack methodology — four-way handshake capture via targeted deauthentication, PMKID attacks (no client required), hcxdumptool / hcxpcapngtool conversion to hashcat hc22000 format, GPU-accelerated cracking with dictionary, mask, and rule-based attacks, vendor default-PSK generators (UPC, Sky, BT, etc.), 802.11r FT key cracking, opportunistic key cache analysis, and signal-level optimization. Use when the in-scope network is WPA/WPA2 Personal — the most common consumer/SMB encryption mode.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-wpa2-psk/SKILL.md`

## offensive-wpa3-sae

WPA3 / SAE (Simultaneous Authentication of Equals) attack methodology — transition-mode (mixed WPA2/WPA3) downgrade, Dragonblood side-channel attacks (CVE-2019-9494, 9495, 13377, 13456), SAE auth flooding for AP CPU exhaustion, Hash-to-Element (H2E) timing analysis, group downgrade, and 6 GHz / Wi-Fi 6E spec implications (PMF mandatory, no transition mode allowed). Use when target advertises WPA3-SAE or WPA3-Personal/Enterprise, or operates in 6 GHz where WPA3 + PMF are required by spec.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-wpa3-sae/SKILL.md`

## offensive-wps

WPS (Wi-Fi Protected Setup) PIN attack methodology — Pixie Dust offline attack against vulnerable chipsets (Ralink, Realtek, Broadcom, MediaTek), online PIN brute-force with reaver/bully, lockout handling, time-of-day evasion, WPS push-button vulnerability windows, and PIN-to-PSK derivation. Use when a target SOHO router exposes WPS — common on consumer ISP gear, often left enabled by default even when WPS attacks have been known for over a decade.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-wps/SKILL.md`

## offensive-z-wave

Z-Wave attack methodology — sniffing with Z-Force / EZ-Wave / RTL-SDR + ZniffMobile, S0 (legacy) network-key derivation flaw and key reuse, S2 (modern) ECDH commissioning analysis, replay/injection on unauthenticated nodes, default-key brute-force on test deployments, and home-automation hub pivots. Use when targeting Z-Wave smart home devices (door locks, sensors, garage controllers) — common in mid-2010s smart home deployments still in production.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-z-wave/SKILL.md`

## offensive-zigbee-thread-matter

Zigbee, Thread, and Matter mesh-protocol attack methodology — IEEE 802.15.4 sniffing with TI CC2531 / CC2540 / Sonoff Zigbee Dongle E, KillerBee toolkit, Touchlink commissioning abuse with the well-known transport key, replay/injection attacks, Zigbee Cluster Library command abuse for door locks and bulbs, Thread network credential theft, Matter commissioning chain analysis, and 6LoWPAN/IPv6 routing exploitation. Use when targeting smart-home or commercial mesh deployments, Zigbee-based door locks, lighting, or sensor networks.

`/data/data/com.termux/files/home/.config/opencode/skills/offensive-zigbee-thread-matter/SKILL.md`

## offers

When the user wants to design or improve the offer itself, or asks why it isn't selling or how to add urgency honestly: value stacking, bonuses, guarantees, scarcity, payment plans, upsells. Best for services, courses, coaching, and high-ticket B2B; for self-serve SaaS, read pricing first. For price and tiers, see pricing. For the page, see copywriting. For the launch, see launch. For sales collateral, see sales-enablement.

`/data/data/com.termux/files/home/.config/opencode/skills/offers/SKILL.md`

## okta-attack

Okta-as-IdP red-team attack chain — tenant discovery, user enumeration (multiple vectors), authentication flow analysis (factors enumeration, push-notification fatigue, SMS bypass), password spray with lockout discipline, Okta-specific phishing primitives (kits, FastPass abuse, OIDC redirect_uri tampering), MFA enumeration, post-compromise admin API surface. Many enterprise orgs use Okta instead of (or alongside) Entra ID. Distinct endpoints, distinct rate-limiting, distinct factor flows. Use when recon shows `<tenant>.okta.com`, `<tenant>.okta-emea.com`, `<tenant>.oktapreview.com`, or autodiscover-style records pointing at Okta IdP.

`/data/data/com.termux/files/home/.config/opencode/skills/okta-attack/SKILL.md`

## onboarding

When the user wants better onboarding and activation, or asks why new users don't stick or what the first session should do: first-run experience, aha moments, checklists, empty states, time to value. For the signup flow itself, see signup. For onboarding emails, see emails.

`/data/data/com.termux/files/home/.config/opencode/skills/onboarding/SKILL.md`

## osint-methodology

Plan and run OSINT for authorized red-team reconnaissance and external attack-surface assessments. Use for seed discovery, asset expansion and enrichment, exposure analysis, and reporting. Covers asset graphs, identity and authentication mapping, APIs, JavaScript, mobile and cloud surfaces, exposure confidence and severity, detectability-aware probing, read-only validation, CVE/EPSS/KEV prioritization, threat-actor attribution, cryptocurrency tracing, image and video forensics, and chronolocation.

`/data/data/com.termux/files/home/.config/opencode/skills/osint-methodology/SKILL.md`

## parallel-execution-optimizer

Speed up a task by turning it into a dependency graph of parallel lanes with a lane matrix, batched reads and checks, write surfaces isolated by file, worktree, branch, or service, and a final verification table. Use when the user wants a task done much faster through parallel work, concurrent agents, batched tool calls, isolated worktrees, many independent verification lanes, or bounded homogeneous work that reuses shared preparation while record operations remain sequential, without losing correctness.

`/data/data/com.termux/files/home/.config/opencode/skills/parallel-execution-optimizer/SKILL.md`

## patch-diff

Invoke this skill when the task is recovering a vulnerability from a vendor fix: a CVE with a patch but no public PoC, Patch Tuesday triage, a distribution backport gap, or a closed-source security patch that needs root-cause analysis. Diff the patched and unpatched builds, infer the bug class from the added guards, and verify with a PoC that crashes only the unpatched build.

`/data/data/com.termux/files/home/.config/opencode/skills/patch-diff/SKILL.md`

## pathways-workload

Debugs failed, crashing, slow, or hung Pathways on Cloud workloads (JAX training or inference on Cloud TPU in GKE, run as a JobSet, PathwaysJob, or LeaderWorkerSet). Use when a Pathways workload fails to start, crashes, restarts, slows down, or hangs; when elastic training recovery, in-memory Snapshotter restores, or Suspend-Resume with colocated Python fail; or when troubleshooting IFRT proxy or ALTS handshake errors, multi-slice MXLA latency spikes, DEADLINE_EXCEEDED lost connection to peer, host OOM kills, persistent compilation cache errors, ImagePullBackOff, or JAX and Pathways version mismatches. Don't use for GKE workloads that don't use Pathways, or for creating clusters or deploying new Pathways workloads.

`/data/data/com.termux/files/home/.config/opencode/skills/pathways-workload/SKILL.md`

## paywalls

When the user wants to create or improve in-app paywalls and upgrade moments, or asks when or how hard to ask free users to pay (after they've seen value): upgrade screens, upsell modals, feature gates, limit-reached and trial-expired screens, mobile subscription paywalls. For public pricing pages, see cro. For pricing decisions, see pricing.

`/data/data/com.termux/files/home/.config/opencode/skills/paywalls/SKILL.md`

## perfect-docs

The target state for a library's documentation site: quick starts, Learn, Guides and Reference, one home per fact, concepts taught in learning-graph order, every code example checked against the source, every export covered, rigorous cross-links, redirects for every moved URL. Use when writing, restructuring or auditing a docs site, deciding where a piece of documentation belongs, or adding a check that keeps docs true to the code.

`/data/data/com.termux/files/home/.config/opencode/skills/perfect-docs/SKILL.md`

## performance-optimization

Optimizes application performance across frontend, backend, queries, and databases. Use when performance requirements exist, when you suspect performance regressions, when Core Web Vitals or load times need improvement, when N+1 query patterns need fixing, or when profiling reveals bottlenecks. Use when asked why code is slow or how to make it fast, even when the code is pasted inline and the fix looks obvious.

`/data/data/com.termux/files/home/.config/opencode/skills/performance-optimization/SKILL.md`

## perl-patterns

Modern Perl 5.36+ idioms, best practices, and conventions for building robust, maintainable Perl applications. Use when writing or reviewing modern Perl 5.36+ code.

`/data/data/com.termux/files/home/.config/opencode/skills/perl-patterns/SKILL.md`

## perl-security

Comprehensive Perl security covering taint mode, input validation, safe process execution, DBI parameterized queries, web security (XSS/SQLi/CSRF), and perlcritic security policies. Use when reviewing Perl input handling, process execution, DBI queries, or web-facing code.

`/data/data/com.termux/files/home/.config/opencode/skills/perl-security/SKILL.md`

## perl-testing

Perl testing patterns using Test2::V0, Test::More, prove runner, mocking, coverage with Devel::Cover, and TDD methodology. Use when writing Perl tests with Test2::V0 or Test::More, or measuring coverage.

`/data/data/com.termux/files/home/.config/opencode/skills/perl-testing/SKILL.md`

## planning-and-task-breakdown

Breaks work into ordered tasks. Use when you have a spec or clear requirements and need to break work into implementable tasks. Use when a task feels too large to start, when you need to estimate scope, or when parallel work is possible.

`/data/data/com.termux/files/home/.config/opencode/skills/planning-and-task-breakdown/SKILL.md`

## ponytail-review

Quality review of a change: is the logic right, is it safe, does it hold under real load, is risky code tested, is it fast enough, and is every line needed. Reads the connected code, not only the diff. Each finding is explained in plain English. Use for "review this", "code review", "review the last commit", "review my PR", "is this over-engineered", /ponytail-review.

`/data/data/com.termux/files/home/.config/opencode/skills/ponytail-review/SKILL.md`

## popups

When the user wants to create or improve popups, modals, slide-ins, sticky bars, and banners, or asks whether one will help or annoy and when to show it: exit intent, email capture, scroll and time triggers, announcements. For forms and pages outside popups, see cro.

`/data/data/com.termux/files/home/.config/opencode/skills/popups/SKILL.md`

## postgres-patterns

PostgreSQL database patterns for query optimization, schema design, indexing, and security. Based on Supabase best practices. Use when designing PostgreSQL schemas, indexes, or RLS policies, or when a query is too slow.

`/data/data/com.termux/files/home/.config/opencode/skills/postgres-patterns/SKILL.md`

## pr

Use when writing a PR body.

`/data/data/com.termux/files/home/.config/opencode/skills/pr/SKILL.md`

## pricing

When the user wants to set pricing and packaging, or asks what to charge, whether to raise prices, or how to move existing customers: tiers, value metrics, per-seat vs usage, freemium and trials, willingness to pay, pricing pages. For in-app upgrade screens, see paywalls. For offers on services, courses, and high-ticket B2B, see offers.

`/data/data/com.termux/files/home/.config/opencode/skills/pricing/SKILL.md`

## prisma-patterns

Prisma ORM patterns for TypeScript backends — schema design, query optimization, transactions, pagination, and critical traps like updateMany returning count not records, $transaction timeouts, migrate dev resetting the DB, @updatedAt skipped on bulk writes, and serverless connection exhaustion. Use when writing a Prisma schema or query, or debugging transactions, migrations, or serverless connection limits.

`/data/data/com.termux/files/home/.config/opencode/skills/prisma-patterns/SKILL.md`

## product-capability

Translate PRD intent, roadmap asks, or product discussions into an implementation-ready capability plan that exposes constraints, invariants, interfaces, and unresolved decisions before multi-service work starts. Use when the user needs an ECC-native PRD-to-SRS lane instead of vague planning prose.

`/data/data/com.termux/files/home/.config/opencode/skills/product-capability/SKILL.md`

## product-lens

Validate the why before building through four product diagnostics — a YC-style product diagnostic that produces PRODUCT-BRIEF.md with a go/no-go recommendation, a founder review scoring product-market-fit signals, a user journey audit measuring time-to-value, and ICE feature prioritization. Use when pressure-testing product direction, choosing between features, sanity-checking a launch, or converting a vague idea into a product brief.

`/data/data/com.termux/files/home/.config/opencode/skills/product-lens/SKILL.md`

## product-marketing

When the user wants to create or update the product marketing context doc (.agents/product-marketing.md), or asks what belongs in it or whether positioning or ICP is clear enough: product, ICP, positioning, competitors, customer language, brand voice. Use it before other marketing skills on a new project, when the audience or positioning changes, and to log learnings.

`/data/data/com.termux/files/home/.config/opencode/skills/product-marketing/SKILL.md`

## production-audit

Local-evidence production readiness audit for shipped apps, pre-launch reviews, post-merge checks, and "what breaks in prod?" questions without sending repo data to an external audit service. Use when auditing production readiness before launch, after a merge, or when asked what breaks in prod.

`/data/data/com.termux/files/home/.config/opencode/skills/production-audit/SKILL.md`

## programmatic-seo

When the user wants SEO pages at scale from templates and data, or asks whether a page set will rank or look thin: location, integration, comparison, directory, and '[X] for [Y]' pages, each useful rather than thin. For SEO audits, see seo-audit. For content planning, see content-strategy.

`/data/data/com.termux/files/home/.config/opencode/skills/programmatic-seo/SKILL.md`

## prospecting

When the user wants to find and qualify prospects for outbound, or asks who to target first, which signal to prioritize, or where to spot buyers with the problem: buying signals, enrichment, verification, account research. Verify emails before a sequence, never scrape LinkedIn: define audiences in Sales Navigator and pull contacts from licensed data. For outreach, see cold-email. For competitor research, see competitor-profiling.

`/data/data/com.termux/files/home/.config/opencode/skills/prospecting/SKILL.md`

## prototype

Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like.

`/data/data/com.termux/files/home/.config/opencode/skills/prototype/SKILL.md`

## public-relations

When the user wants press and media coverage, or asks what to say to a reporter, whether a story is newsworthy, or how to handle a crisis: pitches, press releases, media lists, HARO, op-eds, podcast guest prep, newsjacking (public relations, not pull requests). For directories, see directory-submissions. For launches, see launch. For cold outreach to prospects, see cold-email.

`/data/data/com.termux/files/home/.config/opencode/skills/public-relations/SKILL.md`

## python-patterns

Pythonic idioms, PEP 8 standards, type hints, and best practices for building robust, efficient, and maintainable Python applications. Use when writing or reviewing Python code and idiomatic structure, typing, or PEP 8 is in question.

`/data/data/com.termux/files/home/.config/opencode/skills/python-patterns/SKILL.md`

## python-testing

Python testing strategies using pytest, TDD methodology, fixtures, mocking, parametrization, and coverage requirements. Use when writing pytest tests — fixtures, mocks, parametrization, or coverage.

`/data/data/com.termux/files/home/.config/opencode/skills/python-testing/SKILL.md`

## pytorch-patterns

PyTorch deep learning patterns and best practices for building robust, efficient, and reproducible training pipelines, model architectures, and data loading. Use when writing or reviewing PyTorch training loops, model architectures, or data loading, or when a run will not reproduce.

`/data/data/com.termux/files/home/.config/opencode/skills/pytorch-patterns/SKILL.md`

## quarkus-patterns

Quarkus 3.x LTS architecture patterns with Camel for messaging, RESTful API design, CDI services, data access with Panache, and async processing. Use for Java Quarkus backend work with event-driven architectures. Use when building or reviewing a Quarkus service, especially with Camel messaging or Panache data access.

`/data/data/com.termux/files/home/.config/opencode/skills/quarkus-patterns/SKILL.md`

## quarkus-security

Quarkus security implementation patterns: JWT and OIDC authentication, @RolesAllowed RBAC and SecurityIdentity checks, Bean Validation and custom validators, parameterized Panache queries, BCrypt password hashing, CORS and security headers, rate limiting, audit logging, Vault or environment-variable secrets, and dependency CVE scanning. Use when adding authentication or authorization, validating input, managing secrets, or hardening a Quarkus application.

`/data/data/com.termux/files/home/.config/opencode/skills/quarkus-security/SKILL.md`

## quarkus-tdd

Test-driven development for Quarkus 3.x LTS using JUnit 5, Mockito, REST Assured, Camel testing, and JaCoCo. Use when adding features, fixing bugs, or refactoring event-driven services.

`/data/data/com.termux/files/home/.config/opencode/skills/quarkus-tdd/SKILL.md`

## quarkus-verification

Verification loop for Quarkus projects: build, static analysis (Checkstyle, PMD, SpotBugs), tests with JaCoCo coverage, OWASP dependency and container security scans, GraalVM native compilation, health checks, and config validation. Use when verifying a Quarkus service before a PR, after major refactoring or dependency upgrades, or pre-deploy.

`/data/data/com.termux/files/home/.config/opencode/skills/quarkus-verification/SKILL.md`

## rails-patterns

Ruby on Rails framework patterns for Rails 7.1+ and 8.x apps. Covers the directory contract, skinny controllers with service objects, form objects, query objects, idiomatic ActiveRecord, background jobs, ViewComponent, Hotwire, and the Rails 8 Solid stack. Use when building or reviewing Rails apps, controllers, models, services, jobs, or views.

`/data/data/com.termux/files/home/.config/opencode/skills/rails-patterns/SKILL.md`

## rails-security

Ruby on Rails security practices for Rails 7.1+ and 8.x apps. Covers production configuration, authentication, authorization, strong parameters, SQL injection, XSS and output escaping, CSRF, file uploads, API security, credentials, untrusted boundaries, and dependency scanning. Use when reviewing or writing Rails authentication, authorization, input handling, uploads, or deployment configuration.

`/data/data/com.termux/files/home/.config/opencode/skills/rails-security/SKILL.md`

## rea-video

逆向拆解一条视频是怎么做出来的——逐镜头判断实拍 / 影视片段 / AI 生成 / 3D 渲染 / 2D 动画 / 定格动画 / 代码模板渲染 / 录屏截图 / 静态图推拉 / 静帧，以及实拍是否经过 AI 加工（换脸、对口型、风格化），标出后期叠加层（逐句字幕时间轴、花字、标题、贴纸 / GIF / 表情包、画中画）和用户真实素材，拆解人声、背景音乐、音效（卡在哪个画面事件上）与剪辑节奏，并给出可执行的复刻方案（可用 capsule-cinema、ChatCut 等复刻）；也能抓魔术揭秘、反转、高潮、穿帮等特殊时刻，出逐帧图解和慢放。当用户给出参考视频、问"这条视频怎么做的 / 是不是 AI / 用了什么素材 / 怎么复刻 / 想二创或做一条同款 / 魔术怎么变的 / 抓高光"时使用。Use when the user shares a reference video and asks how it was made, whether it is AI, what footage it uses, how to remake it, or how a magic trick works; reply in the user's language.

`/data/data/com.termux/files/home/.config/opencode/skills/rea-video/SKILL.md`

## react-native-patterns

React Native and Expo app patterns — Expo Router navigation, state separation (server/client/route/form), TanStack Query data fetching with Zod, performant lists, NativeWind/StyleSheet styling, native APIs, and secure storage. Use when building or editing React Native / Expo screens, components, navigation, or data layers.

`/data/data/com.termux/files/home/.config/opencode/skills/react-native-patterns/SKILL.md`

## react-patterns

React 18/19 patterns including hooks discipline, server/client component boundaries, Suspense + error boundaries, form actions, data fetching, state management decision trees, and accessibility-first composition. Use when writing or reviewing React components.

`/data/data/com.termux/files/home/.config/opencode/skills/react-patterns/SKILL.md`

## react-performance

React and Next.js performance optimization patterns adapted from Vercel Engineering's React Best Practices (https://github.com/vercel-labs/agent-skills). Organizes 70+ rules across 8 priority categories — waterfalls, bundle size, server-side, client fetching, re-render, rendering, JS micro-perf, advanced. Use when writing, reviewing, or refactoring React/Next.js code for performance.

`/data/data/com.termux/files/home/.config/opencode/skills/react-performance/SKILL.md`

## react-testing

React component testing with React Testing Library, Vitest/Jest, MSW for network mocking, accessibility assertions with axe, and the decision boundary between component tests and Playwright/Cypress end-to-end runs. Use when writing or fixing tests for React components, hooks, or pages.

`/data/data/com.termux/files/home/.config/opencode/skills/react-testing/SKILL.md`

## recon-scope-triage

Triage ASM/recon output for ownership before testing — separate the target's real assets from namespace-collision noise. Automated recon keyword-matches on the brand name, so for any target whose name is a common/dictionary word, the output is dominated by assets belonging to UNRELATED same-named companies (repos, cloud buckets, mobile apps, breach corpora, typosquats). Built from an authorized engagement where an ASM report's "Criticals" were overwhelmingly false positives and the combo/repos/mobile/bucket lists were polluted with unrelated same-named orgs. Use at the START of any engagement, immediately on receiving any ASM/recon/OSINT dataset, BEFORE testing anything.

`/data/data/com.termux/files/home/.config/opencode/skills/recon-scope-triage/SKILL.md`

## redis-patterns

Redis data structure patterns, caching strategies, distributed locks, rate limiting, pub/sub, and connection management for production applications. Use when adding caching, a distributed lock, rate limiting, or pub/sub with Redis, or when key design needs review.

`/data/data/com.termux/files/home/.config/opencode/skills/redis-patterns/SKILL.md`

## redteam-mindset

Red-team operator discipline — the mindset corrections that separate offensive testing from defensive WAPT. Built from authorized red-team work where conservative defaults caused multiple findings to be missed and one to be incorrectly retracted. Use at the START of any red-team engagement and again whenever feeling stuck or considering "stopping" on a defended target. The single most important skill to load when scope is "external red team" not "bug bounty / WAPT".

`/data/data/com.termux/files/home/.config/opencode/skills/redteam-mindset/SKILL.md`

## redteam-report-template

Client-facing red-team deliverable format — codifies the Subject / Observations / Description / Impact / Recommendation / PoC structure used for external red-team engagements (not bug-bounty platform reports). Different audience, different tone, different cadence. Built from an authorized engagement deliverable where 14 findings were packaged into a 52KB MD + 2.2MB DOCX with 16 embedded screenshots. Use when the engagement is "external red team for an enterprise client" (not H1/Bugcrowd/Intigriti), when generating the final report, when the client has specified a custom report format, or when packaging findings into DOCX/PDF.

`/data/data/com.termux/files/home/.config/opencode/skills/redteam-report-template/SKILL.md`

## referrals

When the user wants referral and affiliate programs or word of mouth, or asks what to reward, how much to pay, or which loop to start with: refer-a-friend incentives, commissions and payouts, partner programs, 'made with' badges, review campaigns. For launch virality, see launch. For creator deals, see influencer-marketing.

`/data/data/com.termux/files/home/.config/opencode/skills/referrals/SKILL.md`

## regex-vs-llm-structured-text

Decision framework for parsing structured text (quizzes, forms, invoices, receipts, tables) with a hybrid regex-first pipeline — regex extraction handles 95%+ cheaply, a confidence scorer flags low-confidence items, and an LLM validator fixes only the edge cases. Use when choosing between regex and LLM for text extraction, building a cheap document parser, or optimizing extraction cost and accuracy.

`/data/data/com.termux/files/home/.config/opencode/skills/regex-vs-llm-structured-text/SKILL.md`

## regression-hunting

Use when re-testing a target you've hunted before, on a retainer/continuous-scope program, or any time the question is "what changed since last time?" rather than "what's here?". Diff-based hunting against the deterministic `cbh diff` engine — surfaces new assets, new ranked endpoints, tech-stack drift, status-code flips, and newly flagged secrets since the last recon snapshot, so re-runs find fresh surface instead of re-reading surface already cleared.

`/data/data/com.termux/files/home/.config/opencode/skills/regression-hunting/SKILL.md`

## remotion-to-hyperframes

Bring existing video code or footage into HyperFrames and verify it frame by frame against the original - Remotion first, also Motion Canvas, Lottie, Three.js, p5.js, canvas or plain HTML/CSS animation, or renders from Manim, After Effects or Blender. Use to port, convert, migrate or reuse work made with another tool.

`/data/data/com.termux/files/home/.config/opencode/skills/remotion-to-hyperframes/SKILL.md`

## report-writing

Bug bounty report writing for H1/Bugcrowd/Intigriti/Immunefi — report templates, human tone guidelines, impact-first writing, CVSS 3.1 scoring, title formula, impact statement formula, severity decision guide, downgrade counters, pre-submit checklist. Validation gates and the submittability/always-rejected decision are owned by triage-validation; this skill owns the written report itself (templates, tone, formulas). Use after validating a finding and before submitting. Never use "could potentially" — prove it or don't report.

`/data/data/com.termux/files/home/.config/opencode/skills/report-writing/SKILL.md`

## research

Investigate a question against high-trust primary sources and capture the findings as a Markdown file in the repo. Use when the user wants a topic researched, docs or API facts gathered, or reading legwork delegated to a background agent.

`/data/data/com.termux/files/home/.config/opencode/skills/research/SKILL.md`

## retrieving-developer-knowledge

Searches, retrieves, and synthesizes official Google developer documentation across Google Cloud, AI/Gemini, Android, Chrome, Web, Flutter, Go, Firebase, and other Google developer platforms. Integrates with the Developer Knowledge MCP server (search_documents, get_documents, answer_query) or the Developer Knowledge REST API fallback. Use when searching for gcloud CLI commands, API syntax, IAM permissions, official documentation, architectural comparisons, or product choice overviews. Don't use for local filesystem lookups or non-Google documentation.

`/data/data/com.termux/files/home/.config/opencode/skills/retrieving-developer-knowledge/SKILL.md`

## retro

Conduct a retrospective on a coding session.

`/data/data/com.termux/files/home/.config/opencode/skills/retro/SKILL.md`

## reverse-any-video

Rebuild any video file as an editable HyperFrames project - motion graphics, talking heads, live action or AI-generated footage - checked against the original frame by frame. Use to reverse, recreate, remake, replicate or copy a video, or 「复刻这个视频」「照着这个视频做一个」.

`/data/data/com.termux/files/home/.config/opencode/skills/reverse-any-video/SKILL.md`

## reverse-api-engineer

Reverse engineer a website's private HTTP API into a typed, runnable client (Python, TypeScript, Go and 7 more) with the reverse-api-engineer CLI. A browser performs the task while rae reads the site's real network traffic, then a model writes the client. Use when the user wants to call a site programmatically and it has no public API, or the public one lacks what the browser can do. Skip it when an official API or SDK already covers the task.

`/data/data/com.termux/files/home/.config/opencode/skills/reverse-api-engineer/SKILL.md`

## reverse-engineer-marketing

When the user wants to know how another company grew and what to copy, or asks what a competitor did and when: a dated log of their moves against their traffic from public data, archives, job posts, reviews, and their funnel, compared with the user's data, ending in plays routed to other skills. Also finds where competitors are weak. For a snapshot profile, see competitor-profiling. For comparison pages, see competitors.

`/data/data/com.termux/files/home/.config/opencode/skills/reverse-engineer-marketing/SKILL.md`

## revops

When the user wants to design revenue operations, or asks when a lead is ready for sales or why sales and marketing disagree on lead quality: lifecycle stages, MQL and SQL, scoring, routing, handoff, pipeline stages, CRM automation. For outbound copy, see cold-email. For email flows, see emails.

`/data/data/com.termux/files/home/.config/opencode/skills/revops/SKILL.md`

## rust-patterns

Idiomatic Rust patterns, ownership, error handling, traits, concurrency, and best practices for building safe, performant applications. Use when writing or reviewing Rust code and ownership, error handling, traits, or concurrency is in question.

`/data/data/com.termux/files/home/.config/opencode/skills/rust-patterns/SKILL.md`

## rust-testing

Rust testing patterns including unit tests, integration tests, async testing, property-based testing, mocking, and coverage. Follows TDD methodology. Use when writing Rust tests — unit, integration, async, property-based, or coverage.

`/data/data/com.termux/files/home/.config/opencode/skills/rust-testing/SKILL.md`

## sales-enablement

When the user wants sales collateral, or asks what to give a champion or rep, or how to answer an objection or make the case: decks, one-pagers, objection handling, demo scripts, talk tracks, battle cards, proposals, win-loss. For public comparison pages, see competitors. For buyer research, see customer-research. For website copy, see copywriting. For cold emails, see cold-email. For the offer, see offers.

`/data/data/com.termux/files/home/.config/opencode/skills/sales-enablement/SKILL.md`

## scaffold-exercises

Create exercise directory structures with sections, problems, solutions, and explainers that pass linting. Use when user wants to scaffold exercises, create exercise stubs, or set up a new course section.

`/data/data/com.termux/files/home/.config/opencode/skills/scaffold-exercises/SKILL.md`

## schema

When the user wants to add, fix, or validate schema markup (JSON-LD), or asks which type fits a page or whether some markup is allowed: product, review, recipe, FAQ, rich result eligibility (FAQ no longer earns Google rich results), Search Console errors. For broader SEO, see seo-audit. For AI search, see ai-seo.

`/data/data/com.termux/files/home/.config/opencode/skills/schema/SKILL.md`

## search-first

Research-before-coding workflow. Search for existing tools, libraries, and patterns before writing custom code. Systematizes the "search for existing solutions before implementing" approach. Use when starting new features or adding functionality.

`/data/data/com.termux/files/home/.config/opencode/skills/search-first/SKILL.md`

## secops-cases

Manage Google Security Operations (SecOps) SOAR cases throughout their lifecycle. Use when listing, creating, inspecting, updating, or closing SOAR cases; adding investigative comments and notes; updating case priority or description; or linking and grouping security alerts within cases. Supports both remote Google SecOps MCP tools and local fallback tools. Don't use for SIEM UDM searches or detection rule authoring.

`/data/data/com.termux/files/home/.config/opencode/skills/secops-cases/SKILL.md`

## secops-detection-engineering

Author, validate, test, and deploy YARA-L 2.0 detection rules and evaluate end-to-end detection coverage gaps in Google SecOps. Use when writing new detection rules, tuning existing rules, validating syntax, testing logic against historical telemetry, or evaluating detection coverage against threat intelligence blogs, CVE disclosures, and Threat Detection Opportunities (TDOs) using synthetic UDM events and long-running coverage analysis. Don't use for alert triage (use secops-triage), deep forensic event reconstruction on infected hosts (use secops-investigate), or case management operations (use secops-cases).

`/data/data/com.termux/files/home/.config/opencode/skills/secops-detection-engineering/SKILL.md`

## secops-hunt

Expert guidance for proactive threat hunting in Google SecOps. Use when proactively hunting for threats, retroactively analyzing indicators of compromise (IoCs), performing prevalence searches across enterprise events, hunting for MITRE ATT&CK techniques, or detecting behavioral and statistical outliers using UDM queries. Don't use for incoming alert triage (use secops-triage), active incident response and timeline deep-dives on a known breach (use secops-investigate), or detection rule authoring (use secops-detection-engineering).

`/data/data/com.termux/files/home/.config/opencode/skills/secops-hunt/SKILL.md`

## secops-investigate

Expert guidance for deep security incident and entity investigations in Google SecOps. Use when investigating cases, analyzing entities (hosts, IPs, domains, hashes, users), extracting and searching UDM events, performing asset and user timeline analysis, and detecting lateral movement across enterprise networks. Don't use for detection rule authoring or YARA-L tuning (use secops-detection-engineering), proactive hypothesis-driven hunting (use secops-hunt), initial alert triage (use secops-triage), or basic case status updates (use secops-cases).

`/data/data/com.termux/files/home/.config/opencode/skills/secops-investigate/SKILL.md`

## secops-logging-best-practices

Configures and audits practitioner event logging and priority SIEM ingestion baselines for Google SecOps (DoD/NSA/CISA Priority Logs, NSA DoW OT Zero Trust CSI_HARDENING_OT_WITH_ZT, Joint CSI 2024, CSA 250204 Network Appliances, ASD/ACSC WELF, DISA CC/CSP SRG V1R7 IL4/IL5/IL6, CISA BOD 25-01 and SCuBA). Use when configuring or auditing Windows WEF and Sysmon, WELF SACL noise pruning, Linux AuditD, Debian 12 rsyslog/systemd-journald dual emission, Bindplane OP collector sizing and routing, Kubernetes audit-policy.yaml, OT Engineering Workstations (EWS), WireGuard dump key redaction, or non-EDR network appliances and server BMCs. Don't use for SIEM storage tiering or OTTL data pipeline architecture, authoring YARA-L 2.0 detection rules (use secops-detection-engineering), proactive threat hunting (use secops-hunt), or alert triage (use secops-triage).

`/data/data/com.termux/files/home/.config/opencode/skills/secops-logging-best-practices/SKILL.md`

## secops-siem-data-architecture

Designs Google SecOps SIEM data architectures, Bindplane OP (observiq-otel-collector) Dual Replication (365-day hot search + Cloud Storage WORM), chronicle/googlecloud exporters, OTTL filter/transform and logProcessingPipelines processors, multi-tenant MSSP namespaces, storage tiering, Data Export API, BigQuery/BigLake retention, rehydration, Cloud DLP sanitization, and compliance architectures (OMB M-26-14, CISA LRA, NIST SP 800-92r1, DoW OT Zero Trust, CDM HWAM/SWAM, OMB M-25-21, DISA SRG IL4/IL5/IL6, IRS Pub 1075, CJIS, MARS-E, NERC CIP). Use when designing SIEM ingestion pipelines, OTTL processors, Data Export/BigQuery retention, or compliance logging architectures. Don't use for OS-level audit policies (use secops-logging-best-practices), YARA-L 2.0 rules (use secops-detection-engineering), threat hunting (use secops-hunt), or alert triage (use secops-triage).

`/data/data/com.termux/files/home/.config/opencode/skills/secops-siem-data-architecture/SKILL.md`

## secops-triage

Expert guidance for security alert triage in Google SecOps. Use when investigating and triaging security alerts, determining false positives vs. true positives, assessing entity risk, adjusting alert severity or priority, and closing or escalating alerts and cases. Don't use for deep multi-hop incident investigations across host timelines (use secops-investigate), proactive threat hunting or retroactive IoC sweeps (use secops-hunt), or authoring new detection rules (use secops-detection-engineering).

`/data/data/com.termux/files/home/.config/opencode/skills/secops-triage/SKILL.md`

## security-and-hardening

Hardens code against vulnerabilities. Use when auditing an input handler for vulnerabilities, when handling user input, authentication, data storage, or external integrations, or when checking a login flow is safe against the OWASP Top Ten. Use when building any feature that accepts untrusted data, manages user sessions or session cookies, or interacts with third-party services. Use when auditing dependencies for known vulnerabilities, triaging package-manager audit findings, or assessing supply-chain risk in a new package. Use when personal data or privacy compliance (GDPR, CCPA) is involved.

`/data/data/com.termux/files/home/.config/opencode/skills/security-and-hardening/SKILL.md`

## security-arsenal

Security payloads, bypass tables, wordlists, gf pattern names, always-rejected bug list, and conditionally-valid-with-chain table. Use when you need specific payloads for XSS/SSRF/SQLi/XXE/NoSQLi/command injection/SSTI/IDOR/path-traversal/HTTP smuggling/WebSocket/MFA bypass, or bypass techniques. Submittability and the always-rejected / what-NOT-to-submit decision are owned by triage-validation.

`/data/data/com.termux/files/home/.config/opencode/skills/security-arsenal/SKILL.md`

## security-audit

Security guidance and vulnerability review for codebases, APIs, services, CLI tools, libraries, and daemons. Use for security questions, focused reviews, vulnerability research, security audits, pen tests, or the security review of one change (a diff, branch, merge request, or pull request, in a session or in CI). Run a full audit only for explicit codebase audit or pen-test requests, full/comprehensive/end-to-end reviews, or requested report artifacts.

`/data/data/com.termux/files/home/.config/opencode/skills/security-audit/SKILL.md`

## security-review

Security review checklist and patterns for adding authentication, handling user input, managing secrets, creating API endpoints, or implementing payment and sensitive features.

`/data/data/com.termux/files/home/.config/opencode/skills/security-review/SKILL.md`

## seo-audit

When the user wants to audit or diagnose SEO, or asks why traffic dropped, a page won't rank, or whether a setup like canonicals, hreflang, or redirects is right: technical SEO, indexing, Google updates, on-page and titles, Core Web Vitals, local SEO. Start here when someone just says their SEO is bad. For pages at scale, see programmatic-seo. For structured data, see schema. For AI search, see ai-seo.

`/data/data/com.termux/files/home/.config/opencode/skills/seo-audit/SKILL.md`

## servicehealth-incident-correlation

Checks Personalized Service Health (PSH) events and resource-level impacts to determine whether a Google Cloud incident affects a project or its resources, returning an impact verdict with affected resources, published symptoms, and workarounds. Use when asked whether Google Cloud is having an outage or affecting a project or its resources, when looking up a PSH event, or when triaging live Google Cloud workload issues or alerts whose symptoms suggest a possible Google Cloud service disruption—even if the user does not suspect an outage. Don't use for local code or build errors, routine alerts or automations that neither ask for a service health check nor suggest a platform disruption, configuring PSH alerts, or checking non-project-specific public status.

`/data/data/com.termux/files/home/.config/opencode/skills/servicehealth-incident-correlation/SKILL.md`

## setup-matt-pocock-skills

Configure this repo for the engineering skills: set up its issue tracker, triage label vocabulary, and domain doc layout. Run once before first use of the other engineering skills.

`/data/data/com.termux/files/home/.config/opencode/skills/setup-matt-pocock-skills/SKILL.md`

## setup-pre-commit

Set up Husky pre-commit hooks with lint-staged (Prettier), type checking, and tests in the current repo. Use when user wants to add pre-commit hooks, set up Husky, configure lint-staged, or add commit-time formatting/typechecking/testing.

`/data/data/com.termux/files/home/.config/opencode/skills/setup-pre-commit/SKILL.md`

## setup-ts-deep-modules

Wire dependency-cruiser into a TypeScript repo so each package is a deep module, with implementation hidden in subfolders and reachable only through its entry-point files. User-invoked.

`/data/data/com.termux/files/home/.config/opencode/skills/setup-ts-deep-modules/SKILL.md`

## shannon

Run Shannon, Keygraph's open-source AI pentester, against a web app or API the user is authorized to test. Use to start, monitor, or stop a Shannon scan, or to read and fix the findings in its report.

`/data/data/com.termux/files/home/.config/opencode/skills/shannon/SKILL.md`

## shipping-and-launch

Prepares production launches. Use when preparing to deploy to production, or when asking what needs to be in place before shipping. Use when you need a pre-launch checklist, when setting up monitoring, when planning a staged rollout, or when you need a rollback strategy.

`/data/data/com.termux/files/home/.config/opencode/skills/shipping-and-launch/SKILL.md`

## sign-in-with-google-web

Implement, configure, and secure Sign In With Google (SiwG) using Google Identity Services (GIS / `https://accounts.google.com/gsi/client`) across web architectures. Use when creating Google sign-in buttons, implementing Google One Tap with FedCM, integrating GIS in React/Next.js/Angular/HTML, verifying ID tokens on backend runtimes (Python/Node.js/Go/Java), enforcing Google Workspace domain restrictions (`hd`), securing client-side ID tokens via WebCrypto nonces or encrypted IndexedDB, embedding in cross-origin iframes via the Intermediate Iframe API (`https://accounts.google.com/gsi/intermediate`), configuring Content Security Policy (CSP), COOP, and Permissions Policy (`identity-credentials-get`) headers, or handling sign-out and revocation. Don't use for legacy Google Sign-In (`gapi.auth2`), Google Cloud IAM service accounts, or Android/iOS native Credential Manager.

`/data/data/com.termux/files/home/.config/opencode/skills/sign-in-with-google-web/SKILL.md`

## signup

When the user wants better signup, registration, and trial start flows, or asks which fields or steps to cut or whether to require a card: SSO and drop-off before an account exists. For what happens after signup, see onboarding. For lead forms that don't create an account, see cro.

`/data/data/com.termux/files/home/.config/opencode/skills/signup/SKILL.md`

## site-architecture

When the user wants to plan or restructure a website, or asks which pages they need or where something belongs: hierarchy, navigation, URL structure, internal linking, website builders and migrations. Not XML sitemaps (see seo-audit). For structured data, see schema.

`/data/data/com.termux/files/home/.config/opencode/skills/site-architecture/SKILL.md`

## slideshow

Build a HyperFrames slideshow to present live - slides, fragment reveals, branching hotspots and presenter mode with speaker notes, served by `hyperframes present` - or turn an existing page into one. Use when the person wants a deck or presentation rather than a rendered video.

`/data/data/com.termux/files/home/.config/opencode/skills/slideshow/SKILL.md`

## sms

When the user wants SMS, MMS, or WhatsApp marketing, or asks whether texting is worth it or a message is allowed: abandoned cart, win-back, and promo texts, WhatsApp templates and windows, TCPA and A2P 10DLC compliance, SMS vs email. For email, see emails. For phone capture popups, see popups.

`/data/data/com.termux/files/home/.config/opencode/skills/sms/SKILL.md`

## social

When the user wants organic social content for LinkedIn, X, Instagram, TikTok, or Facebook, or asks what to post, which format to favor, or from which account: posts, threads, carousels, short-form video scripts, calendars, build-in-public posts from commits, listening. No AI tells like 'it's not X, it's Y' or broetry. For content strategy, see content-strategy. For paid ads, see ad-creative. For press, see public-relations.

`/data/data/com.termux/files/home/.config/opencode/skills/social/SKILL.md`

## software-factory

Shared language for designing a software factory: the tasks it runs and the services it plugs into.

`/data/data/com.termux/files/home/.config/opencode/skills/software-factory/SKILL.md`

## source-driven-development

Grounds every implementation decision in official documentation. Use when you want to verify an approach against the official docs before implementing it, or when you want authoritative, source-cited code free from outdated patterns. Use when building with any framework or library where correctness matters.

`/data/data/com.termux/files/home/.config/opencode/skills/source-driven-development/SKILL.md`

## spanner-basics

Assists in provisioning instances and databases, designing performant schemas, and querying data in Cloud Spanner on Google Cloud. Use when designing primary keys, writing SQL queries or client library code, or diagnosing performance issues.

`/data/data/com.termux/files/home/.config/opencode/skills/spanner-basics/SKILL.md`

## spanner-graph-query-tuning

Tunes and troubleshoots Spanner Graph on Google Cloud ISO GQL queries and execution plans. Use when optimizing slow Spanner Graph GQL queries, diagnosing distributed cross apply versus hash join execution operators and index seek prefixes, eliminating multi-arm star query Cartesian products with chained query aggregation, bounding super-node fan-out, decorrelating slow subqueries or optional matches, optimizing deep quantified variable-length paths, or applying join method, index, and path factorization query hints. Don't use for relational-to-property-graph schema mapping over existing relational tables (use spanner-relational-to-graph) or physical schema, table, and interleaving design (use spanner-graph-schema-best-practices).

`/data/data/com.termux/files/home/.config/opencode/skills/spanner-graph-query-tuning/SKILL.md`

## spanner-graph-schema-best-practices

Designs, reviews, and optimizes physical table schemas, indexes, and graph topologies for Spanner Graph on Google Cloud. Use when creating a new Spanner Graph schema, selecting node and edge primary key types, optimizing forward, reverse, or per-node Top-K edge traversals, designing interleaved node or edge tables and covering indexes, configuring cascading deletes and row deletion policies (TTL), evaluating schematized versus schemaless dynamic label graphs, or folding 1:1 and N:1 edges into node tables. Don't use for tuning GQL query syntax or execution plans without schema changes (use spanner-graph-query-tuning), or when creating a zero-change graph overlay on existing relational tables (use spanner-relational-to-graph).

`/data/data/com.termux/files/home/.config/opencode/skills/spanner-graph-schema-best-practices/SKILL.md`

## spanner-relational-to-graph

Analyzes existing Spanner relational schemas on Google Cloud (DDL, foreign keys, interleaved tables, and junction tables) and generates `CREATE PROPERTY GRAPH` DDL statements (`NODE TABLES`, `EDGE TABLES`) without modifying underlying relational tables. Use when mapping existing Spanner tables to a Spanner Graph, identifying node and edge candidates from relational tables, creating SQL bridge views for implicit `ARRAY`/`JSON` or type-mismatched relationships, mapping polymorphic or self-referential tables, or troubleshooting `CREATE PROPERTY GRAPH` DDL compiler errors. Don't use for greenfield physical table design (use spanner-graph-schema-best-practices) or tuning slow ISO GQL queries (use spanner-graph-query-tuning).

`/data/data/com.termux/files/home/.config/opencode/skills/spanner-relational-to-graph/SKILL.md`

## spec-driven-development

Creates specs before coding. Use when starting a new project, feature, or significant change and no specification exists yet. Use when drafting a PRD or requirements document with objectives and scope, or when requirements are unclear, ambiguous, or only exist as a vague idea. Use when a single requirement spans several independently testable capabilities and needs decomposing into a capability map of modules before specifying. Use when evolving a shipped spec — scoping a V1, deferring ideas to a V2 backlog, or writing a follow-up spec for a change to an existing feature.

`/data/data/com.termux/files/home/.config/opencode/skills/spec-driven-development/SKILL.md`

## springboot-patterns

Spring Boot architecture patterns, REST API design, layered services, data access, caching, async processing, and logging. Use for Java Spring Boot backend work. Use when building or reviewing a Spring Boot backend — REST layer, services, data access, caching, or async work.

`/data/data/com.termux/files/home/.config/opencode/skills/springboot-patterns/SKILL.md`

## springboot-security

Spring Security best practices for authn/authz, validation, CSRF, secrets, headers, rate limiting, and dependency security in Java Spring Boot services. Use when reviewing Spring Security authn/authz, validation, CSRF, secrets, headers, or rate limiting.

`/data/data/com.termux/files/home/.config/opencode/skills/springboot-security/SKILL.md`

## springboot-tdd

Test-driven development for Spring Boot using JUnit 5, Mockito, MockMvc, Testcontainers, and JaCoCo. Use when adding features, fixing bugs, or refactoring.

`/data/data/com.termux/files/home/.config/opencode/skills/springboot-tdd/SKILL.md`

## springboot-verification

Run the full Spring Boot verification loop — Maven or Gradle build, SpotBugs, PMD, and Checkstyle static analysis, unit and Testcontainers integration tests with JaCoCo coverage, OWASP dependency and secret scans, and diff review — producing a pass/fail readiness report. Use when preparing a Spring Boot pull request, validating coverage thresholds, or running pre-deploy verification.

`/data/data/com.termux/files/home/.config/opencode/skills/springboot-verification/SKILL.md`

## strategic-compact

Suggests manual context compaction at logical intervals to preserve context through task phases rather than arbitrary auto-compaction.

`/data/data/com.termux/files/home/.config/opencode/skills/strategic-compact/SKILL.md`

## style-sampling

Make a new episode in a proven video style - Collage Explainer, Finance Explainer, Animated Science Explainer, 3D Brand Explainer, 3D True Crime - on the person's topic. Use for "an episode of", "in the style of", "sample this style", 「用这个风格做一集」. One video to copy is reverse-any-video.

`/data/data/com.termux/files/home/.config/opencode/skills/style-sampling/SKILL.md`

## supply-chain-attack-recon

External recon for software supply-chain attack surface — package-namespace squatting candidates, dependency-confusion vulnerabilities, GitHub Actions injection openings, container image registry exposure, SBOM mining, internal-package-name leakage, and CI/CD configuration exposure. Reconnaissance and identification ONLY — actual package publishing / typosquat attacks are EXTERNAL-OFFENSIVE and require explicit written sign-off because they can affect the entire npm/PyPI ecosystem. Use when the target has a public GitHub org, when their build artifacts/SBOMs are reachable, when their docker images are on Docker Hub/GHCR, or when you find internal package names in their JS bundles.

`/data/data/com.termux/files/home/.config/opencode/skills/supply-chain-attack-recon/SKILL.md`

## swift-actor-persistence

Thread-safe data persistence in Swift using actors — in-memory cache with file-backed storage, eliminating data races by design. Use when persisting data in Swift and a data race or thread-safety problem needs designing out.

`/data/data/com.termux/files/home/.config/opencode/skills/swift-actor-persistence/SKILL.md`

## swift-concurrency-6-2

Swift 6.2 Approachable Concurrency — single-threaded by default, @concurrent for explicit background offloading, isolated conformances for main actor types. Use when adopting Swift 6.2 concurrency — offloading with @concurrent or resolving main-actor isolation.

`/data/data/com.termux/files/home/.config/opencode/skills/swift-concurrency-6-2/SKILL.md`

## swift-protocol-di-testing

Protocol-based dependency injection for testable Swift code — mock file system, network, and external APIs using focused protocols and Swift Testing. Use when Swift code needs testing and file system, network, or external APIs must be mocked.

`/data/data/com.termux/files/home/.config/opencode/skills/swift-protocol-di-testing/SKILL.md`

## swiftui-patterns

SwiftUI architecture patterns, state management with @Observable, view composition, navigation, performance optimization, and modern iOS/macOS UI best practices. Use when building or reviewing SwiftUI views, @Observable state, navigation, or render performance.

`/data/data/com.termux/files/home/.config/opencode/skills/swiftui-patterns/SKILL.md`

## tdd-workflow

Test-driven development workflow: write a failing test first, watch it fail, implement the smallest change to green, then refactor with 80%+ coverage across unit, integration, and E2E tests. Use when writing a new feature, fixing a bug, refactoring, or when told to write failing tests first.

`/data/data/com.termux/files/home/.config/opencode/skills/tdd-workflow/SKILL.md`

## tdd

Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor", or wants integration tests.

`/data/data/com.termux/files/home/.config/opencode/skills/tdd/SKILL.md`

## teach

Teach the user a new skill or concept, within this workspace.

`/data/data/com.termux/files/home/.config/opencode/skills/teach/SKILL.md`

## test-collaboration

Inventory and govern a project's test assets. Connect requirements, business rules, risks, bugs, and cross-boundary contracts to stable TEST-IDs and executable evidence in the repository's existing test registry or TESTS.md. Use for test inventory, test gap analysis, unit/integration/contract/E2E/smoke classification, bug-to-test regression protection, consumer/provider contract testing, test-necessity review, and pre-delivery evidence review.

`/data/data/com.termux/files/home/.config/opencode/skills/test-collaboration/SKILL.md`

## test-driven-development

Drives development with tests using the red-green-refactor loop. Use when implementing any logic, fixing any bug, or changing any behavior. Use when you need to prove that code works, when a bug report arrives, or when you're about to modify existing functionality. Use when asked to add tests to a function, fix a bug in it or change its behavior, even when the code is pasted inline, the request does not mention tests and the answer looks obvious from reading it. The skill writes the failing test first and changes the function second, never the change alone.

`/data/data/com.termux/files/home/.config/opencode/skills/test-driven-development/SKILL.md`

## third-party-code-review

Mandatory before using any third-party code (public exploits/PoCs, GitHub raw files, gists, cloned repos, pip/npm/go packages, scripts piped to a shell). Read it whenever you are about to download, clone, install or run code you did not write yourself. Explains the operator-approval gate, how to pre-audit the code, and the SHA-256 blocklist.

`/data/data/com.termux/files/home/.config/opencode/skills/third-party-code-review/SKILL.md`

## to-questionnaire

Turn a decision you can't fully answer into a questionnaire for someone else to fill in.

`/data/data/com.termux/files/home/.config/opencode/skills/to-questionnaire/SKILL.md`

## to-spec

Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of what you've already discussed.

`/data/data/com.termux/files/home/.config/opencode/skills/to-spec/SKILL.md`

## to-tickets

Break a plan, spec, or the current conversation into a set of tracer-bullet tickets, each declaring its blocking edges, published to the configured tracker (edges as text in one file per ticket locally, or native blocking links on a real tracker).

`/data/data/com.termux/files/home/.config/opencode/skills/to-tickets/SKILL.md`

## transitions-dev

Production-ready CSS transitions for web apps. Use when implementing notification badges, dropdowns, modals, panel reveals, page transitions, card resizes, number pop-ins, subtle number changes, text swaps, icon swaps, success checks, avatar group hovers, error state shakes, search/input clear, skeleton loaders, shimmer text, sliding tabs, tooltips, staggered text reveals, card hover tilt, plus-to-menu morph, accordions, toasts, like buttons, learn-more hovers, checkbox checks, spinning counters, toggles, AI thinking states, reasoning streams, streaming text, matrix dot loaders, banner stacking, button press and loading states, focus rings, floating labels, radios, drawers and sheets, progress bars, spinners, chips, list row enter and exit, carousels, pagination, file dropzones, rating stars, copy to clipboard, or table sort reorder. Triggers on "add a transition", "animate the dropdown", "make the modal open smoothly", "swap icon", "page slide", "stagger animation", "open / close transition", "make it animate", "fade between", "success animation", "form error", "shake on invalid", "hover lift", "avatar stack hover", "clear the search", "skeleton loader", "loading shimmer", "shimmer text", "sliding tabs", "segmented control", "tooltip", "reveal text", "tilt card", "3D hover tilt", "cursor glare", "plus to menu", "FAB morph", "accordion", "collapsible", "expand / collapse", "disclosure", "toast", "snackbar", "like button", "heart animation", "learn more arrow", "checkbox", "check animation", "spinning counter", "subtle number change", "live stat update", "odometer", "slot machine digits", "toggle", "switch", "thinking states", "AI status line", "agent reasoning", "reasoning stream", "streaming text", "stream words in", "matrix loader", "dot loader", "banner stack", "stacked toasts", "button press", "pressable", "loading button", "focus ring", "focus-visible", "floating label", "radio", "bottom sheet", "drawer", "drag to dismiss", "progress bar", "spinner", "chip", "tag input", "remove tag", "animated list", "row enter / exit", "carousel", "slider gallery", "pagination", "pager", "dropzone", "file upload", "star rating", "copy button", "copied tooltip", "sort table", "FLIP". Also "motion tokens", "scan for ad-hoc transitions", "replace hardcoded durations with motion tokens", "tokenize my animations", and the commands transitions reveal, transitions review, transitions apply, transitions refine.

`/data/data/com.termux/files/home/.config/opencode/skills/transitions-dev/SKILL.md`

## transitions-ds

Motion for design-system components, from transitions.dev. Every state of buttons, icon buttons, inputs, floating labels, checkboxes, radios, switches, ratings, dropzones, date pickers, selects, dropdowns, popovers, dialogs, sheets, drawers, tooltips, toasts, toast stacks, tabs, accordions, pagination, page-by-page flows, carousels, sidebars, steppers, progress bars, spinners, dot loaders, skeletons, shimmer text, streaming text, badges, chips, table rows, table sort and number changes, plus semantic motion tokens (--motion-*), a component state matrix (hover, press, focus, disabled, loading, open, closed, enter, exit) and Radix / shadcn data-state adapters. Use when building or auditing a component library or design system, wiring shadcn/ui or Radix animations, adding hover, press, focus or loading states, or setting up motion tokens. Triggers on "design system motion", "component states", "motion tokens for my design system", "animate shadcn", "Radix data-state animation", "tw-animate-css", "button press", "loading button", "focus ring", "floating label", "sheet / drawer animation", "table row enter exit", "sidebar collapse", "stepper", "date picker animation", "page by page", "loading text", "streaming text", "dot loader", "reduced motion for components", "scan my design system", "propose transitions for my components", and the commands transitions ds scan, transitions ds reveal, transitions ds audit, transitions ds apply, transitions ds tokens.

`/data/data/com.termux/files/home/.config/opencode/skills/transitions-ds/SKILL.md`

## transitions-polish

Polish and refine existing motion against the transitions.dev motion-token scale — duration, distance, scale, blur, and easing — plus the rules for WHEN each token applies (open/close asymmetry, hover-in vs hover-out, stagger offsets, and intent delays). An add-on to the transitions-dev skill, focused on tuning what already animates rather than adding new transitions. Use when the user asks to "polish my transitions", "refine the motion", "tune the timing / easing", "make the animation feel better / less janky", "tighten the durations", "fix the stagger", "align to the motion tokens", "audit the motion", "review my animations", "scan for ad-hoc transitions", "tokenize my animations", or runs the commands transitions review or transitions polish. Also drives the Refine panel's Small refinement feature. Triggers on "motion polish", "transition polish", "refine motion", "timing feels off", "too slow / too fast", "stagger", "delay", "open close timing", "hover in out".

`/data/data/com.termux/files/home/.config/opencode/skills/transitions-polish/SKILL.md`

## transitions-ui-generation

Make any UI, headline or image appear as if an AI agent is generating it, or show an agent working on UI already on screen. Variants: ui (a dotted wireframe drawn from the element's own structure, then the real UI behind a scan line), generation (the same in finer dots, the UI fading straight in), text (each glyph traced along its outline in flowing dots), small-text, image (sketch, halftone, colour dots, then the photo), auto, transform (an old UI morphing into a new one), scan (a band of dots sweeping over a UI on screen) and analyze (its parts tracked and labelled). Modes: skeleton, and skeleton + generation texts. Any framework. Use for a \"generation animation\", \"AI generating the UI\", \"agent building the component\", \"wireframe to UI reveal\", \"make it look generated\", \"headline generation\", \"image generation reveal\", \"morph old UI into new\", \"agent scanning the UI\", \"analyzing the screen\", or AI output being built. Commands: transitions generate, transitions generate texts, transitions generate preview.

`/data/data/com.termux/files/home/.config/opencode/skills/transitions-ui-generation/SKILL.md`

## triage-validation

Finding validation before writing any report — 7-Question Gate (all 7 questions), 4 pre-submission gates, always-rejected list, conditionally valid with chain table, CVSS 3.1 quick reference, severity decision guide, report title formula, 60-second pre-submit checklist. Use BEFORE writing any report. One wrong answer = kill the finding and move on. Saves N/A ratio.

`/data/data/com.termux/files/home/.config/opencode/skills/triage-validation/SKILL.md`

## triage

Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs.

`/data/data/com.termux/files/home/.config/opencode/skills/triage/SKILL.md`

## typescript-patterns

TypeScript patterns for strict, type-safe, maintainable code in modern TypeScript and JavaScript applications. Covers strict compiler configuration, type design, narrowing, discriminated unions, generics, async and error handling, module boundaries, dependency hygiene, and type-level testing. Use when writing or reviewing TypeScript or JavaScript code.

`/data/data/com.termux/files/home/.config/opencode/skills/typescript-patterns/SKILL.md`

## unified-memory

Share durable, inspectable context and handoffs between Claude, Codex, Hermes, Cursor, OpenCode, and other agents through the local ECC Memory Vault. Use when an agent must save work state, transfer context, resume another agent's task, or search shared project knowledge.

`/data/data/com.termux/files/home/.config/opencode/skills/unified-memory/SKILL.md`

## using-agent-skills

Discovers and invokes agent skills. Use when starting a session, or when you need to decide which skill or workflow applies to the piece of work at hand. This is the meta-skill that governs how all other skills are discovered and invoked.

`/data/data/com.termux/files/home/.config/opencode/skills/using-agent-skills/SKILL.md`

## verification-loop

Verify coding changes with project-pinned build, type, lint, test, security, and diff checks. Use when verifying work after completing a feature or refactor, before creating a PR, or when quality gates must pass.

`/data/data/com.termux/files/home/.config/opencode/skills/verification-loop/SKILL.md`

## video-shotcraft

Create cinematic product videos from frontend projects or webpages with Remotion, real page captures, shot cards, the Ink Press template, beat sync and sound design. Use for full product promos, reproducing Ink Press, single shot-card effects, or finding, adding, replacing and aligning sound effects in an existing product video or shot, including candidate-only SFX searches. 用真实页面、镜头卡与 Ink Press 模板制作产品宣传片；用户要求用 video-shotcraft 做视频、复刻模板、制作单镜头，或给已完成的产品片/镜头找音效候选、加音效、换音效、对齐声音时使用。

`/data/data/com.termux/files/home/.config/opencode/skills/video-shotcraft/SKILL.md`

## video

When the user wants to create video with AI tools or code, or asks which approach to use (screen recording, AI avatar, generated, or templated) or how to make videos repeatably: product demos, AI generation (Veo, Sora, HeyGen), programmatic video with Remotion. For what to post, see social. For video ads, see ad-creative.

`/data/data/com.termux/files/home/.config/opencode/skills/video/SKILL.md`

## vite-patterns

Vite build tool patterns including config, plugins, HMR, env variables, proxy setup, SSR, library mode, dependency pre-bundling, and build optimization. Activate when working with vite.config.ts, Vite plugins, or Vite-based projects.

`/data/data/com.termux/files/home/.config/opencode/skills/vite-patterns/SKILL.md`

## vmware-vcenter-attack

VMware vSphere / vCenter Server external attack matrix — version fingerprinting, the high-impact CVE chain (CVE-2021-21972 vRealize unauth file upload, CVE-2021-21985 vSAN plugin RCE, CVE-2022-22954 Workspace ONE SSTI, CVE-2023-20887 Aria RCE, CVE-2024-37085 ESXi AD bypass, CVE-2023-34048 vCenter DCERPC OOB write APT-exploited), default credentials, SSO configuration disclosure, vmdir LDAP enumeration, ESXi Open SLP RCE history. ONLY for vCenter / Workspace ONE / Aria instances exposed to the internet — internal-network vCenter is out of scope per the external-only boundary. Use when recon shows port 443 with vCenter banner, `/ui` redirect, `/websso/SAML2/Metadata`, or VMware product fingerprints.

`/data/data/com.termux/files/home/.config/opencode/skills/vmware-vcenter-attack/SKILL.md`

## vue-patterns

Vue.js 3 Composition API patterns, component architecture, reactivity best practices, Pinia state management, Vue Router navigation, and Nuxt SSR patterns. Activates for Vue, Nuxt, Vite, or Pinia projects. Use when building or reviewing Vue 3, Nuxt, or Pinia code — Composition API, reactivity, or router navigation.

`/data/data/com.termux/files/home/.config/opencode/skills/vue-patterns/SKILL.md`

## wait-what

Stop. That last message did not land: re-pitch it.

`/data/data/com.termux/files/home/.config/opencode/skills/wait-what/SKILL.md`

## wayfinder

Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear.

`/data/data/com.termux/files/home/.config/opencode/skills/wayfinder/SKILL.md`

## web2-recon

Web2 recon pipeline — subdomain enumeration (subfinder, Chaos API, assetfinder), live host discovery (dnsx, httpx), URL crawling (katana, waybackurls, gau), directory fuzzing (ffuf), JS analysis (LinkFinder, SecretFinder), continuous monitoring (new subdomain alerts, JS change detection, GitHub commit watch). Use when starting recon on any web2 target or when asked about asset discovery, subdomain enum, or attack surface mapping.

`/data/data/com.termux/files/home/.config/opencode/skills/web2-recon/SKILL.md`

## web3-audit

Smart contract security audit — 10 DeFi bug classes (accounting desync, access control, incomplete path, off-by-one, oracle, ERC4626, reentrancy, flash loan, signature replay, proxy), pre-dive kill signals (TVL < $500K etc), Foundry PoC template, grep patterns for each class, and real Immunefi paid examples. Use for any Solidity/Rust contract audit or when deciding whether a DeFi target is worth hunting.

`/data/data/com.termux/files/home/.config/opencode/skills/web3-audit/SKILL.md`

## wizard

Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infrastructure, setting up credentials or CI secrets, walking an unfamiliar third-party dashboard, or running a one-off migration or cutover. Don't invoke this for steps the agent can perform itself.

`/data/data/com.termux/files/home/.config/opencode/skills/wizard/SKILL.md`

## workload-manager-basics

Use this skill to manage Google Cloud Workload Manager evaluations, rules, scanned resources, and validation results by using public client libraries and the REST API. Use when you need to inspect workload best-practice rules, create and run evaluations for Google Cloud general best practices, SAP, SQL Server, or custom organizational rules, review violations, export results to BigQuery, or automate Workload Manager through client libraries because no service-specific public CLI or MCP server is available. Don't use for general Google Compute Engine instance management, VPC configuration, or standard IAM auditing.

`/data/data/com.termux/files/home/.config/opencode/skills/workload-manager-basics/SKILL.md`

## writing-beats

Writing, exploit; assemble raw material into a journey of beats, grounding each term before a beat leans on it.

`/data/data/com.termux/files/home/.config/opencode/skills/writing-beats/SKILL.md`

## writing-for-agents

Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md.

`/data/data/com.termux/files/home/.config/opencode/skills/writing-for-agents/SKILL.md`

## writing-fragments

Writing, explore: mine raw fragments, no structure yet.

`/data/data/com.termux/files/home/.config/opencode/skills/writing-fragments/SKILL.md`

## writing-shape

Writing, exploit: shape raw material into an article, paragraph by paragraph.

`/data/data/com.termux/files/home/.config/opencode/skills/writing-shape/SKILL.md`

## yoruba-localization-testing

Test Yoruba (yo) and English bilingual interfaces for tone marks, underdots, Unicode normalization, translation fallback, and accessibility.

`/data/data/com.termux/files/home/.config/opencode/skills/yoruba-localization-testing/SKILL.md`

