#!/usr/bin/env python3
"""Generate 100,000 deterministic modular Agent Skills (Python 3 stdlib only).

Usage: python3 forge_100k.py [output-directory]
"""
from concurrent.futures import ThreadPoolExecutor, wait, FIRST_COMPLETED
from itertools import product
from pathlib import Path
from time import monotonic
import os
import sys

DOMAINS = (
"Python","FastAPI","Django","Flask","Rust","Go","Java","Kotlin","Scala","CSharp",
"Dotnet","Cpp","C","Ruby","Rails","PHP","Laravel","JavaScript","TypeScript","Node.js",
"Bun","Deno","React","Next.js","Vue","Nuxt","Angular","Svelte","Astro","HTML-CSS",
"Tailwind-CSS","WebAssembly","WebSockets","GraphQL","REST-APIs","gRPC","PostgreSQL","MySQL","SQLite","MongoDB",
"Redis","Elasticsearch","Kafka","RabbitMQ","ClickHouse","DuckDB","Snowflake","BigQuery","Docker","Kubernetes",
"Helm","Terraform","OpenTofu","Ansible","Linux","Bash","PowerShell","Git","GitHub-Actions","GitLab-CI",
"Jenkins","Argo-CD","Prometheus","Grafana","OpenTelemetry","Nginx","Envoy","Cloudflare","AWS","Azure",
"Google-Cloud","Serverless","Networking","Cisco-Networking","Cybersecurity","OAuth","Identity-Access","Cryptography","PyTorch","TensorFlow",
"JAX","Scikit-Learn","Pandas","Polars","NumPy","LLM-Applications","RAG-Systems","AI-Agents","MCP-Servers","Data-Engineering",
"MLOps","Computer-Vision","Natural-Language-Processing","Android","iOS","Flutter","React-Native","Swift","Unity","Unreal-Engine",
)
WORKFLOWS = (
"Performance-Profiler","Security-Hardener","Strict-TDD","Memory-Optimizer","Concurrency-Guard",
"Edge-Case-Hunter","Architecture-Reviewer","API-Designer","Dependency-Auditor","Code-Modernizer",
"Refactoring-Planner","Bug-Reducer","Regression-Tester","Load-Test-Designer","Latency-Investigator",
"Resource-Leak-Detector","Error-Handling-Reviewer","Input-Validator","Schema-Designer","Migration-Planner",
"Observability-Engineer","Logging-Optimizer","Metrics-Designer","Tracing-Instrumenter","Incident-Responder",
"Root-Cause-Analyst","Disaster-Recovery-Planner","Backup-Verifier","Deployment-Validator","Release-Engineer",
"Rollback-Planner","CI-Pipeline-Optimizer","Build-System-Engineer","Configuration-Auditor","Secrets-Protector",
"Access-Control-Reviewer","Threat-Modeler","Vulnerability-Triage","Static-Analysis-Guide","Type-Safety-Enforcer",
"Documentation-Writer","Code-Explainer","Test-Coverage-Improver","Fuzzing-Strategist","Data-Quality-Guardian",
"Query-Optimizer","Caching-Strategist","Reliability-Engineer","Cost-Optimizer","Accessibility-Auditor",
)
CONTEXTS = (
"Zero-Dependency","High-Throughput","Low-Latency","Legacy-Migration","Production-Incident",
"Strict-Typing","Offline-First","Cloud-Native","Edge-Deployment","Serverless","Resource-Constrained",
"Multi-Tenant","High-Availability","Fault-Tolerant","Security-Critical","Compliance-Ready","Large-Scale",
"Small-Team","Monorepo","Cross-Platform",
)

DOMAIN_RULES = {
"Python":"Use idiomatic Python, context managers for owned resources, explicit exceptions, and type hints at public boundaries.",
"FastAPI":"Use Pydantic request and response models, dependency injection, explicit status codes, and async handlers for asynchronous I/O.",
"Django":"Respect app boundaries, ORM query behavior, migrations, middleware order, CSRF protections, and built-in authentication.",
"Flask":"Keep app creation testable, configure extensions centrally, validate untrusted input, and avoid mutable request-global state.",
"Rust":"Use ownership and borrowing deliberately, model failure with Result, avoid needless cloning, and keep unsafe blocks minimal.",
"Go":"Propagate context and errors explicitly, keep interfaces small, run gofmt and go test, and make goroutine cancellation explicit.",
"Java":"Use explicit resource management, immutable value objects where practical, clear package boundaries, and concurrency tests.",
"TypeScript":"Keep strict compiler settings, narrow unknown values at boundaries, use discriminated unions, and avoid unsafe assertions.",
"JavaScript":"Use explicit module boundaries, predictable async control flow, validated external data, and runtime-compatibility tests.",
"React":"Keep components composable, make state ownership explicit, preserve stable keys, and avoid effects for derived render state.",
"Next.js":"Separate server and client responsibilities, validate route inputs, handle caching intentionally, and protect server-only secrets.",
"PostgreSQL":"Use parameterized SQL, inspect query plans, choose constraints and indexes from access patterns, and make migrations safe.",
"Docker":"Use trusted minimal base images, deterministic builds, non-root runtime users, health checks, and narrow build contexts.",
"Kubernetes":"Declare resource requests and limits, use probes appropriately, scope RBAC, and make rollouts observable.",
"Linux":"Prefer auditable tools, least-privilege permissions, explicit process and signal handling, and safe path handling.",
"Cybersecurity":"Use threat-driven controls, least privilege, secure defaults, auditable evidence, and never expose secrets in diagnostics.",
"PyTorch":"Track tensor shapes and devices, control random seeds when needed, and validate training and inference separately.",
"WebSockets":"Define message schemas, authenticate connections, handle disconnects and backpressure, and bound payload sizes.",
"REST-APIs":"Use resource-oriented routes, consistent status and error formats, input validation, pagination, and compatible versioning.",
"GraphQL":"Bound query complexity, authorize fields and mutations, batch data loading safely, and evolve schemas deliberately.",
"Redis":"Choose data structures and TTLs deliberately, handle cache misses and eviction, and make atomic updates explicit.",
"Kafka":"Design keys and partitions around ordering, make consumers idempotent, manage offsets, and monitor lag.",
"Terraform":"Protect state, pin providers, review plans, isolate environments, and keep secrets out of configuration and outputs.",
"AWS":"Apply least-privilege IAM, use managed controls appropriately, tag resources, and make cost and failure domains visible.",
"Azure":"Use managed identity where possible, scope RBAC narrowly, separate environments, and configure diagnostics and budgets.",
"Google-Cloud":"Prefer workload identity, least-privilege IAM, explicit project boundaries, and service-level observability.",
"GitHub-Actions":"Pin third-party actions, scope token permissions, isolate untrusted pull-request code, and cache reproducible artifacts.",
"Prometheus":"Use bounded-cardinality labels, meaningful histogram buckets, scrape health checks, and actionable alerts.",
"Grafana":"Build dashboards around service outcomes, document units and thresholds, and keep alerts actionable and low-noise.",
"OpenTelemetry":"Propagate trace context, avoid sensitive attributes, use semantic conventions, and control telemetry volume.",
"OAuth":"Use authorization code with PKCE for public clients, validate issuer and audience, protect redirect URIs, and check state and nonce.",
"Cryptography":"Use vetted primitives, never design custom cryptographic algorithms, and plan key rotation.",
"LLM-Applications":"Treat model output as untrusted, validate structured responses, constrain tool permissions, and evaluate groundedness.",
"RAG-Systems":"Measure retrieval separately from generation, preserve source metadata, enforce access filters, and cite retrieved evidence.",
"AI-Agents":"Give tools narrow schemas and permissions, validate tool results, set iteration limits, and gate consequential actions.",
"MCP-Servers":"Expose minimal typed tools, validate arguments, return structured errors, and narrowly scope credentials and filesystem access.",
"Pandas":"Prefer vectorized operations, make missing-value behavior explicit, validate dtypes, and avoid accidental large copies.",
"NumPy":"Check shapes and dtypes, use broadcasting intentionally, avoid needless copies, and seed random generators explicitly.",
"Scikit-Learn":"Prevent train-test leakage, fit transforms only on training data, track feature schemas, and evaluate baselines.",
"Node.js":"Handle rejected promises, bound streams and queues, use supported runtime APIs, and shut down servers gracefully.",
"Bash":"Quote expansions, avoid eval, validate paths, and use arrays rather than constructing shell command strings.",
"Networking":"Verify control-plane and data-plane behavior separately, document routing assumptions, and collect timestamped evidence.",
"Cisco-Networking":"Check platform and software compatibility, preserve configuration, validate routing and interface state, and define rollback.",
"Nginx":"Validate configuration before reload, set explicit timeouts and body limits, protect upstream headers, and monitor upstream health.",
"MongoDB":"Design indexes from query patterns, validate schema assumptions, use transactions where required, and restrict server-side scripting.",
"MySQL":"Use transactions and constraints, inspect EXPLAIN plans, use safe migrations, and monitor lock contention.",
"SQLite":"Choose journal and synchronous settings deliberately, use parameterized statements, and account for its single-writer model.",
"RabbitMQ":"Use acknowledgements and durable topology, bound prefetch, design retries and dead-letter handling, and monitor queues.",
"ClickHouse":"Choose ordering keys for query patterns, understand partition pruning, control part creation, and validate aggregations.",
"DuckDB":"Push filters and projections early, use columnar formats where practical, and avoid unnecessary materialization.",
"Elasticsearch":"Map fields explicitly, avoid unbounded mappings, paginate appropriately, and monitor shard and heap pressure.",
"Tailwind-CSS":"Use design tokens and responsive utilities, avoid conflicting classes, and verify focus and contrast.",
"HTML-CSS":"Use semantic elements, responsive layout primitives, accessible labels, and predictable cascade and box-sizing rules.",
"WebAssembly":"Validate memory boundaries, define host imports narrowly, and measure transfer and startup overhead.",
"Flutter":"Keep widget state ownership deliberate, dispose controllers, profile rebuilds, and verify target screen sizes.",
"Android":"Respect lifecycle transitions, use scoped storage and minimal permissions, and test background and process-death behavior.",
"iOS":"Respect app lifecycle and privacy permissions, use structured concurrency, and verify supported OS versions.",
"Swift":"Use value semantics thoughtfully, handle errors explicitly, and align concurrency isolation with shared-state ownership.",
"Unity":"Profile frame time and allocations, manage object lifetimes, and separate gameplay logic from scene wiring.",
"Unreal-Engine":"Profile game and render threads, manage asset references, and keep build and packaging settings reproducible.",
"Data-Engineering":"Make pipelines idempotent, validate contracts at boundaries, track lineage, and recover from partial runs.",
"MLOps":"Version datasets, code, models, and evaluation artifacts together; monitor drift and make promotion reproducible.",
"Serverless":"Design for cold starts, retries, execution limits, and idempotency; keep permissions and event payloads minimal.",
"Ansible":"Keep playbooks idempotent, separate inventory from secrets, use handlers deliberately, and test on limited hosts first.",
"Helm":"Document chart values, render manifests in CI, validate upgrade compatibility, and avoid hidden security defaults.",
"Argo-CD":"Make Git the declarative source of truth, scope sync permissions, review drift, and define safe pruning behavior.",
"Jenkins":"Keep credentials outside pipeline source, isolate agents, pin plugin dependencies, and audit shared-library trust.",
"PowerShell":"Use approved verbs, preserve object pipelines, quote native command arguments safely, and handle terminating errors.",
"OpenTofu":"Protect state and lock files, pin providers, inspect plans, and separate privileged credentials from modules.",
"Vue":"Use component boundaries and typed props, avoid mutating props, and keep reactive state ownership predictable.",
"Angular":"Use dependency injection and typed reactive forms, manage subscription lifetimes, and preserve lazy-loading boundaries.",
"Deno":"Use explicit permissions, pinned imports, and tested runtime compatibility; avoid broad filesystem or network access.",
"Bun":"Verify runtime and package compatibility, keep lockfiles authoritative, and test production behavior rather than assuming Node parity.",
}

WORKFLOW_RULES = {
"Performance-Profiler":"Establish a representative baseline. Profile CPU, memory, I/O, and contention separately; optimize the measured bottleneck and rerun the same workload.",
"Security-Hardener":"Identify trust boundaries and sensitive assets. Apply least privilege, validate external input, protect secrets, and add negative tests.",
"Strict-TDD":"Write a failing test for one observable behavior, implement the smallest correct change, then refactor while keeping tests green.",
"Memory-Optimizer":"Measure allocations and peak memory on representative inputs. Bound caches and buffers, release resources, and verify semantic equivalence.",
"Concurrency-Guard":"List shared mutable state and ownership. Define synchronization rules, make cancellation explicit, and test races and duplicate execution.",
"Edge-Case-Hunter":"Enumerate empty, null, malformed, boundary, oversized, duplicate, reordered, and partial-failure inputs. Add regression tests.",
"Architecture-Reviewer":"Trace dependencies and data flow across module boundaries. Check cohesion, coupling, failure isolation, and clear ownership.",
"API-Designer":"Define consumer goals, request and response schemas, validation, error semantics, pagination, authentication, and compatibility.",
"Dependency-Auditor":"Inventory dependencies, verify provenance and supported versions, inspect known advisories, and propose minimal tested upgrades.",
"Code-Modernizer":"Identify obsolete APIs, check declared runtime support, modernize incrementally, and preserve behavior with tests.",
"Refactoring-Planner":"Map behavior and callers, define small reversible steps, add characterization tests, and separate refactoring from features.",
"Bug-Reducer":"Reproduce the failure, isolate the smallest trigger and code path, state the violated invariant, and add a regression test.",
"Regression-Tester":"Select tests from changed behavior, dependent interfaces, and prior failures. Verify clean setup and deterministic assertions.",
"Load-Test-Designer":"Model realistic arrival rates, concurrency, payload sizes, and duration. Define thresholds, warm-up, steady-state, and overload behavior.",
"Latency-Investigator":"Break latency into measurable spans, compare percentiles, inspect queueing and downstream waits, and validate repeatable traces.",
"Resource-Leak-Detector":"Track lifecycle of files, sockets, tasks, threads, handles, and buffers. Exercise repeated use and shutdown while checking resources.",
"Error-Handling-Reviewer":"Trace expected and unexpected failures, preserve causal context, avoid swallowing exceptions, and return stable safe errors.",
"Input-Validator":"Define accepted types, ranges, sizes, encodings, and formats at each boundary. Reject invalid values and test adversarial inputs.",
"Schema-Designer":"Model entities, invariants, nullability, relationships, and access patterns. Add constraints intentionally and define migration paths.",
"Migration-Planner":"Inventory compatibility risks and data volume, plan expand-and-contract steps, validate backfills, and specify rollback criteria.",
"Observability-Engineer":"Define service indicators, correlate logs, metrics, and traces, and keep telemetry useful without sensitive data.",
"Logging-Optimizer":"Use structured events with stable fields, appropriate levels, correlation identifiers, and redaction. Avoid secret-bearing logs.",
"Metrics-Designer":"Choose counters, gauges, and histograms that answer operational questions. Bound label cardinality and define thresholds.",
"Tracing-Instrumenter":"Create spans around meaningful boundaries, propagate context, record safe attributes, and verify asynchronous traces.",
"Incident-Responder":"Stabilize user impact, gather timestamped evidence, separate hypotheses from facts, apply reversible mitigations, and record follow-ups.",
"Root-Cause-Analyst":"Build an evidence-based timeline, distinguish trigger from contributing conditions, test hypotheses, and define prevention measures.",
"Disaster-Recovery-Planner":"Define recovery objectives, dependencies, restore order, access requirements, and communication paths; validate with an exercise.",
"Backup-Verifier":"Confirm backup coverage, integrity, retention, encryption, and access controls. Perform a restore test and record results.",
"Deployment-Validator":"Check artifact identity, configuration, secrets, health, permissions, and dependencies; define success gates and rollback triggers.",
"Release-Engineer":"Verify versioning, changelog, artifact provenance, compatibility, rollout strategy, and release observability before publishing.",
"Rollback-Planner":"Identify reversible and irreversible changes, preserve known-good artifacts and data, define triggers, and rehearse restoration.",
"CI-Pipeline-Optimizer":"Measure pipeline bottlenecks, parallelize independent work, cache reproducible outputs, and preserve trustworthy test signals.",
"Build-System-Engineer":"Make toolchains and inputs explicit, pin critical versions, separate generated artifacts, and ensure reproducible builds.",
"Configuration-Auditor":"Inventory configuration sources and precedence, validate required values, separate environments, and detect unsafe defaults.",
"Secrets-Protector":"Keep credentials out of source, logs, artifacts, and errors. Use approved stores, narrow scope, rotate exposed values, and audit access.",
"Access-Control-Reviewer":"Map principals to resources and actions, remove excess privileges, check inheritance, and test allowed and denied operations.",
"Threat-Modeler":"Identify assets, actors, entry points, trust boundaries, and abuse cases. Prioritize mitigations and verify controls with tests.",
"Vulnerability-Triage":"Confirm affected components and reachable surfaces, assess exploitability and impact, prioritize remediation, and document controls.",
"Static-Analysis-Guide":"Choose analyzers relevant to language and threat model, configure actionable rules, baseline findings, and validate fixes.",
"Type-Safety-Enforcer":"Model valid states explicitly, narrow untrusted values, eliminate unsafe casts where practical, and expose nullability and errors.",
"Documentation-Writer":"Document purpose, prerequisites, inputs, outputs, examples, failure modes, and verification steps aligned with actual behavior.",
"Code-Explainer":"Describe execution paths, abstractions, data flow, side effects, and failure handling using concrete codebase symbols.",
"Test-Coverage-Improver":"Find meaningful untested branches and invariants, add focused assertions, and prioritize risk over percentage alone.",
"Fuzzing-Strategist":"Choose input boundaries and invariants, use deterministic seeds, minimize failing cases, and convert defects into regression tests.",
"Data-Quality-Guardian":"Define schema, freshness, uniqueness, completeness, and validity checks. Quarantine bad records with traceable reasons.",
"Query-Optimizer":"Capture the query and representative parameters, inspect execution plans, verify indexes and estimates, and compare measured results.",
"Caching-Strategist":"Define cache keys, ownership, TTL, invalidation, and stale-data policy. Bound memory and verify misses, expiry, and refreshes.",
"Reliability-Engineer":"Identify dependencies and failure modes, define service objectives, add bounded retries and timeouts, and validate graceful recovery.",
"Cost-Optimizer":"Measure cost by workload and resource, distinguish fixed from variable spend, and preserve reliability and security controls.",
"Accessibility-Auditor":"Verify semantic structure, keyboard navigation, focus behavior, labels, contrast, and screen-reader feedback.",
}


def kebab(value):
    return value.lower().replace('.', '-').replace('+', '-plus').replace('#', 'sharp').replace(' ', '-')


def skill_name(domain, workflow, context):
    return f'{kebab(domain)}-{kebab(workflow)}-{kebab(context)}'


def skill_text(domain, workflow, context):
    name = skill_name(domain, workflow, context)
    description = (f'Use when working on {domain} code or infrastructure and you need '
                   f'{workflow.lower().replace("-", " ")} under '
                   f'{context.lower().replace("-", " ")} constraints; guides implementation, verification, and operational trade-offs.')
    domain_rules = DOMAIN_RULES.get(domain, f'Apply {domain} ecosystem conventions and verify behavior against supported versions and official platform interfaces.')
    body = f'''# Instructions

## Mission
Apply **{workflow.replace('-', ' ')}** to **{domain}** in a **{context.replace('-', ' ')}** environment. Make the smallest safe change that satisfies the requested outcome and can be independently verified.

## Domain operating rules
{domain_rules}

## Workflow
{WORKFLOW_RULES[workflow]}

## Context constraints
- Treat **{context.replace('-', ' ')}** as a design constraint, not a reason to skip validation. State assumptions that affect correctness or operations.
- Preserve public interfaces unless the task explicitly authorizes a breaking change. Check compatibility with declared versions and configuration.
- Keep credentials, personal data, and production-only values out of source code, generated artifacts, logs, and examples.
- Prefer standard-library or already-approved project tooling. Do not add a dependency without explaining its capability and operational cost.

## Completion checks
1. Inspect relevant files and existing conventions before editing; do not invent APIs or configuration keys.
2. Implement only the scoped change and include focused tests for normal, boundary, and failure behavior.
3. Run relevant checks and report commands and actual outcomes accurately.
4. Summarize changed behavior, remaining risks, and manual verification required. Never claim an unrun test or deployment succeeded.
'''
    return f'---\nname: "{name}"\ndescription: "{description}"\n---\n\n{body}'


def write_one(args):
    root, domain, workflow, context = args
    name = skill_name(domain, workflow, context)
    directory = root / 'skills' / name
    directory.mkdir(parents=True, exist_ok=True)
    (directory / 'SKILL.md').write_text(skill_text(domain, workflow, context), encoding='utf-8', newline='\n')


def write_catalog(root, domain):
    rows = ['# ' + domain + ' skills\n\n', '**1,000 skills** in this domain.\n\n', '| # | Skill | Workflow | Context |\n|---:|---|---|---|\n']
    for number, (workflow, context) in enumerate(product(WORKFLOWS, CONTEXTS), 1):
        name = skill_name(domain, workflow, context)
        rows.append(f'| {number} | [`{name}`](../skills/{name}/SKILL.md) | {workflow} | {context} |\n')
    directory = root / 'catalog'
    directory.mkdir(parents=True, exist_ok=True)
    (directory / (kebab(domain) + '.md')).write_text(''.join(rows), encoding='utf-8', newline='\n')


def write_readme(root):
    rows = ['# Skillforge\n\n', 'A deterministic collection of **100,000 modular Agent Skills**. Each skill is stored at `skills/<skill-name>/SKILL.md`.\n\n', '## Quick install\n\n', '```bash\n', 'npx skills add aarushraskar1/skillforge\n', '```\n\n', '## Catalog\n\n', 'Each domain index contains 1,000 skills.\n\n', '| Domain | Skills | Index |\n|---|---:|---|\n']
    for domain in DOMAINS:
        rows.append(f'| {domain} | 1,000 | [`catalog/{kebab(domain)}.md`](catalog/{kebab(domain)}.md) |\n')
    rows.extend(['\n## Regenerate\n\n', '```bash\npython3 forge_100k.py\npython3 forge_100k.py ./generated\n```\n\n', 'Python 3 standard library only. Taxonomy order and generated contents are deterministic.\n'])
    (root / 'README.md').write_text(''.join(rows), encoding='utf-8', newline='\n')


def main():
    started = monotonic()
    root = Path(os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.'))
    root.mkdir(parents=True, exist_ok=True)
    dimensions = (len(DOMAINS), len(WORKFLOWS), len(CONTEXTS))
    if dimensions != (100, 50, 20):
        raise SystemExit(f'Expected 100 x 50 x 20 taxonomy; got {dimensions}')
    for label, values, expected in [('domains', DOMAINS, 100), ('workflows', WORKFLOWS, 50), ('contexts', CONTEXTS, 20)]:
        if len(set(map(kebab, values))) != expected:
            raise SystemExit(f'{label} contain kebab-case collisions')
    total = 100_000
    print(f'Generating {total:,} skills in {root}', flush=True)
    iterator = iter((root, d, w, c) for d, w, c in product(DOMAINS, WORKFLOWS, CONTEXTS))
    workers = min(32, (os.cpu_count() or 4) * 2)
    limit = workers * 4
    pending = set()
    completed = 0
    last_report = monotonic()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for _ in range(limit):
            try:
                pending.add(pool.submit(write_one, next(iterator)))
            except StopIteration:
                break
        while pending:
            done, pending = wait(pending, return_when=FIRST_COMPLETED)
            for future in done:
                future.result()
                completed += 1
            now = monotonic()
            if now - last_report >= 0.5 or completed == total:
                elapsed = now - started
                rate = completed / elapsed if elapsed else 0
                print(f'\rSkills: {completed:,}/{total:,} ({completed / total:.1%}) | {rate:,.0f}/s | {elapsed:.1f}s', end='', flush=True)
                last_report = now
            while len(pending) < limit:
                try:
                    pending.add(pool.submit(write_one, next(iterator)))
                except StopIteration:
                    break
    print()
    for domain in DOMAINS:
        write_catalog(root, domain)
    write_readme(root)
    names = {skill_name(d, w, c) for d, w, c in product(DOMAINS, WORKFLOWS, CONTEXTS)}
    if len(names) != total:
        raise RuntimeError(f'Expected {total} unique skill names, got {len(names)}')
    print(f'Done: {len(names):,} unique skills, {len(DOMAINS)} catalog files in {monotonic() - started:.2f}s')


if __name__ == '__main__':
    main()
