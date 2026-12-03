# Cryptography-Based Secure Network Access System (Project A)

Graduate Cybersecurity Major Project prototype implementing authenticated key exchange, encrypted application framing, Argon2id credential verification, server-side session management, default-deny RBAC, SHA-256 file integrity checks, and secret-free security audit logging, accompanied by a local Web Portal UI and automated `pytest` verification suite.

> **Academic & Experimental Disclaimer (A-SR-02):** The custom `SNA-KEX-v1` (X25519 + Ed25519 + HKDF-SHA256) and `SNA-AEAD-v1` (AES-256-GCM) protocol is an **experimental laboratory teaching protocol** designed to demonstrate cryptographic access control and protocol security properties. It is **not** a production replacement for audited TLS 1.3 implementations.

## Tested Environment
- **Python**: `3.11.9` (`requires-python >= 3.11`)
- **Platform**: Windows (`10.0.26300`)
- **Core Cryptographic Libraries**: `cryptography>=42.0.0`, `argon2-cffi>=23.1.0`
- **Test Runner**: `pytest>=8.0.0`

## Project Structure
```text
├── .env.example                    # Sanitized configuration template (no secrets)
├── pyproject.toml                  # Project metadata and pytest config
├── requirements.txt                # Locked dependency floor
├── run_web.py                      # Starts TCP server (8443) + Web Portal (http://127.0.0.1:8080)
├── src/
│   ├── config.py                   # Environment-driven configuration
│   ├── crypto/                     # Argon2id, X25519+Ed25519+HKDF, AES-256-GCM, SHA-256
│   ├── protocol/                   # Length-prefixed TCP framing & encrypted envelopes
│   ├── auth/                       # Default-deny RBAC, rate limiter, session manager
│   ├── storage/                    # SQLite repository (schema.sql) & redacted audit logger
│   ├── server/                     # Threaded TCP server & session state machine
│   ├── client/                     # SecureNetClient API & interactive CLI
│   └── web/                        # Local Web Portal gateway + SPA dashboard
├── scripts/
│   ├── init_lab.py                 # Generates Ed25519 keys, SQLite DB, and sanitized lab fixtures
│   ├── run_demo_scenarios.py       # Runs all 8 mandatory Project A demonstration scenarios
│   └── benchmark_eval.py           # Quantitative performance evaluation -> evidence/
├── tests/                          # 18 automated unit, security, E2E, and web portal tests
├── evidence/                       # Redacted demo logs, CSV/JSON benchmark outputs
└── docs/                           # Concept note, SRS, architecture/diagrams, STRIDE, report
```

## Quick Start (Fresh Installation)

1. **Create and activate an isolated virtual environment:**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

2. **Initialize laboratory keys, SQLite schema, and non-production demo accounts:**
   ```powershell
   python scripts/init_lab.py
   ```
   *(Optionally copy `.env.example` to `.env` to customize ports, TTLs, or lockout thresholds.)*

3. **Option A — Launch the Web Portal + TCP Server (Recommended for interactive demo):**
   ```powershell
   python run_web.py
   ```
   Open **http://127.0.0.1:8080** in your browser.

   **Non-production laboratory fixture credentials** created by `scripts/init_lab.py`:
   - `lab_admin` (`admin` role) — `LabAdmin!2026#Test`
   - `lab_researcher` (`researcher` role) — `LabResearch!2026#Test`
   - `lab_viewer` (`viewer` role) — `LabViewer!2026#Test`

4. **Option B — Run TCP Server and CLI Client separately:**
   ```powershell
   # Terminal 1
   python -m src.server.tcp_server

   # Terminal 2
   python -m src.client.cli --user lab_researcher
   ```

5. **Run Automated Tests, 8 Security Scenarios, and Benchmarks:**
   ```powershell
   pytest
   python scripts/run_demo_scenarios.py
   python scripts/benchmark_eval.py
   ```
