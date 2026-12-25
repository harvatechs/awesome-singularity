# Security Policy

## Scope

Awesome Singularity is a bibliographic catalog and static-generation toolchain. It is designed to remain offline-capable and safe to audit:

- **No untrusted execution**: Maintainers and automated workflows must never execute submitted external proof code, scripts, or binaries on the host machine.
- **SSRF & URL safety**: `scripts/validate.py` and `scripts/audit_links.py` reject non-HTTPS schemes (`javascript:`, `http:`, `file:`) and block private, loopback, and link-local IP addresses.
- **CSV formula injection protection**: `scripts/generate.py` neutralizes spreadsheet formula prefixes (`=`, `+`, `-`, `@`, `\t`, `\r`) in `exports/catalog.csv`.
- **Read-only CI**: GitHub Actions workflows run with `permissions: contents: read`, `persist-credentials: false`, and pinned action SHAs.

## Reporting a Vulnerability

If you discover a security issue in the validation, generation, link-auditing scripts, or GitHub Actions workflows, please open a private security advisory on GitHub or report it directly to the `harvatechs/awesome-singularity` maintainers without disclosing exploit details publicly.
