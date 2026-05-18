# QRNG — Quantum Random Number Generator

A free, open-source **Quantum Random Number Generator** built with IBM's Qiskit simulator. Generates truly random numbers using the fundamental principles of quantum mechanics which runs entirely online.

> No quantum hardware required. No API keys. No cost. Just quantum randomness, accessible globally.

---

## Table of Contents

- [👋 Not a Developer? Start Here](#-not-a-developer-start-here)
- [What Is This?](#what-is-this)
- [How It Works — The Quantum Theory](#how-it-works--the-quantum-theory)
- [Why Quantum Randomness Matters](#why-quantum-randomness-matters)
- [Real World Applications](#real-world-applications)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation](#installation)
  - [Running with Docker](#running-with-docker)
  - [Running Locally](#running-locally)
- [Using the API](#using-the-api)
- [Using the Web Interface](#using-the-web-interface)
- [Running Tests](#running-tests)
- [Using QRNG in Your Own Project](#using-qrng-in-your-own-project)
- [Contributing](#contributing)
- [License](#license)

---

## 👋 Not a Developer? Start Here.

You don't need to understand code, quantum physics, or anything technical to use this tool. If someone has shared a link with you, this section is all you need.

### What Does This Tool Do?

It generates **truly random numbers** — not the fake kind most computers use, but numbers whose outcome is physically impossible to predict, even in theory. It uses quantum mechanics (the science of how atoms and particles behave) to create randomness at the most fundamental level of reality.

Think of it like flipping a perfectly fair coin, except instead of a coin it's a quantum particle, and instead of heads or tails you get any number you ask for.

---

### How to Use It

Simply **open this link in your browser:**

### 🌐 **[https://qrng--gurbani4444kaur.replit.app](https://qrng--gurbani4444kaur.replit.app)**

It works globally — share this link with anyone, anywhere, and they can use it immediately. No installation. No sign-up. Nothing to download.

---

### Using the Web Interface

When you open the link, you'll land on a simple page with buttons and input boxes.

**🎲 To get a random whole number:**

1. Find the box labelled **Min** — type the smallest number you want (e.g. `1`)
2. Find the box labelled **Max** — type the largest number you want (e.g. `100`)
3. Click **Generate**
4. Your number appears instantly on screen

> Good for: picking a lottery number, choosing a random winner, rolling a dice with any number of sides

**📊 To get a random decimal:**

1. Click **Generate Float**
2. A decimal number between 0 and 1 appears (like `0.7318...`)

> Good for: probability experiments, research, statistical sampling

**🔐 To get a random security key or token:**

1. Type how many characters you want in the **n** box (`16` is a safe default)
2. Click **Generate**
3. A string of random characters appears — copy it and use it wherever you need

> Good for: generating a strong password, a unique ID, or a security token

---

### Frequently Asked Questions

**Do I need to install anything?**
No. If the link opens in your browser, you're done. Nothing to download or set up on your end.

**Is it free?**
Yes. Completely free. It runs on a hosted server — no cloud fees, no subscriptions, no hidden costs.

**Can I use the same link multiple times?**
Yes. Every time you open the link or click Generate, a completely new random number is created from scratch.

**Can anyone predict my number?**
No. Unlike regular computer randomness, quantum randomness has no pattern and no algorithm behind it. It is physically impossible to predict — not just difficult, but impossible by the laws of physics.

**What if the link doesn't work?**
Try refreshing your browser. If that doesn't help, contact whoever shared the link with you.

**Can I bookmark the link?**
Yes. Bookmark the link and every click gives you a fresh random number.

---

## What Is This?

Every computer program that needs randomness — a game, a security system, a financial simulation — has to ask: *where does the randomness come from?*

Most programs use a **Pseudo-Random Number Generator (PRNG)**. These are mathematical algorithms that *look* random but are fundamentally deterministic. Given the same starting point (called a seed), a PRNG will always produce the same sequence. This is why classical randomness can theoretically be predicted if you know the seed.

**QRNG is different.** It generates randomness from the laws of quantum physics — the same laws that govern how atoms and subatomic particles behave. These outcomes are not just hard to predict — they are fundamentally unpredictable. There is no seed. There is no algorithm. The randomness is intrinsic to the quantum state itself.

This project implements a QRNG using:
- **IBM's Qiskit framework** to build quantum circuits
- **Qiskit's AerSimulator** to run those circuits locally on your CPU (free, no hardware needed)
- **FastAPI + Uvicorn** to expose the results through a REST API and web interface
- **Docker** to package everything so it runs anywhere with a single command

---

## How It Works — The Quantum Theory

### Classical Bits vs Qubits

A classical computer bit is always either `0` or `1`. It has a definite value at all times.

A **qubit** (quantum bit) is different. Thanks to a quantum property called **superposition**, a qubit can exist in a combination of `0` and `1` *at the same time* until you look at it. The moment you measure it, it "collapses" to either 0 or 1 with equal probability.

```
Classical bit:   always 0  OR  always 1    (certain)

Qubit:           0 AND 1 simultaneously    (superposition)
                         |
                    you measure it
                         |
                   50% → 0   50% → 1        (genuinely random)
```

### The Hadamard Gate

To put a qubit into superposition, we apply a **Hadamard gate** — a fundamental quantum operation. Think of it like spinning a coin: once it's spinning, it is neither heads nor tails. When it lands, the outcome is random.

```
|0⟩  ──[ H ]──  Measure  ──►  0 or 1 with equal probability
```

### Building a Full Random Number

One qubit gives us one random bit (0 or 1). To generate larger numbers, we run multiple qubits in parallel:

```
Circuit with 8 qubits:

|0⟩ ──[H]── M ──► 1
|0⟩ ──[H]── M ──► 0
|0⟩ ──[H]── M ──► 1
|0⟩ ──[H]── M ──► 1
|0⟩ ──[H]── M ──► 0
|0⟩ ──[H]── M ──► 0
|0⟩ ──[H]── M ──► 1
|0⟩ ──[H]── M ──► 0

Result bitstring: "10110010"
As integer:        178
```

Each run of this 8-qubit circuit gives one random integer between 0 and 255. Chain this together for any range, float, byte string, or hex value you need.

### Why the Simulator is Valid

This project uses Qiskit's `AerSimulator` instead of real quantum hardware. The simulator faithfully models quantum mechanical behavior on your CPU — the same probabilistic outcomes, the same superposition mechanics. For QRNG purposes, the simulator's quantum behavior is indistinguishable from real quantum hardware.

---

## Why Quantum Randomness Matters

### The Problem with Pseudo-Randomness

PRNGs are deterministic. This creates real problems:

- **Security:** If an attacker discovers the seed or algorithm state, they can predict all past and future outputs. Many historical cryptographic breaches trace back to weak PRNGs.
- **Simulation accuracy:** In complex simulations like Monte Carlo methods, PRNG sequences can contain subtle correlations that introduce systematic errors into results — errors that are nearly impossible to detect.
- **Fairness:** In gaming and lotteries, PRNGs can theoretically be reverse-engineered, undermining trust.

### What Quantum Randomness Solves

Quantum randomness is **provably unpredictable**. There is no seed to steal, no algorithm to reverse-engineer. The unpredictability is not a feature of the software — it is guaranteed by the laws of quantum mechanics.

Research has demonstrated that even state-of-the-art Monte Carlo simulations in physics (such as critical dynamics in 128×128 Ising lattices) are sensitive to the subtle correlations present in PRNGs, while QRNG shows zero such bias.

---

## Real World Applications

### 1. Cryptography and Cybersecurity

Encryption keys, session tokens, nonces, and one-time pads all require unpredictable randomness. A weak RNG is one of the most common and catastrophic points of failure in security systems. QRNG eliminates that weak point entirely.

**Practical example:** Generating TLS session keys, SSH keypairs, or JWT secrets using QRNG instead of `os.urandom()`.

### 2. Financial Modelling and Risk Engineering

Monte Carlo simulations are the backbone of modern quantitative finance — used in option pricing, portfolio risk estimation, Value-at-Risk (VaR) calculations, and stress testing. These simulations are only as good as their randomness source.

In 2024, **Quantum Dice partnered with HSBC** to apply QRNG to financial Monte Carlo simulations. Their findings showed that quantum random numbers sample the probability space more efficiently than classical PRNGs, reducing the number of iterations needed for accurate convergence.

Research from Stevens Institute of Technology demonstrated that quantum random numbers achieve greater accuracy than PRNGs when simulating **fractional Brownian motion** — the mathematical model used in financial derivatives pricing.

**Practical example:** Plug QRNG into a Black-Scholes Monte Carlo pricer or a VaR simulation engine to reduce sampling bias.

### 3. Scientific Simulation

Physics, chemistry, and biology research depend heavily on stochastic simulation. Molecular dynamics, protein folding, climate modelling, and lattice QCD all use Monte Carlo methods extensively.

Studies have shown that for critical dynamics simulations — such as phase transitions in Ising lattice models — PRNG sequences introduce detectable correlations at moderate lattice sizes (128×128), while QRNG shows no such bias.

**Practical example:** Use QRNG as the entropy source in a molecular dynamics simulation or agent-based model.

### 4. AI and Machine Learning

Training neural networks, reinforcement learning environments, dropout regularization, random weight initialization, and data augmentation all rely on random number generation. Better randomness can lead to more unbiased models and fairer training dynamics.

**Practical example:** Seed a PyTorch or TensorFlow training run with QRNG-generated values for provably unbiased initialization.

### 5. Gaming, Lotteries, and Online Casinos

Fairness and unpredictability are legal and commercial requirements in gaming. QRNGs are increasingly being adopted in regulated online casinos and national lotteries as a verifiable proof of fairness.

**Practical example:** Use QRNG to generate card shuffles, dice rolls, slot outcomes, or lottery draws with provable fairness.

### 6. Blockchain and Distributed Systems

Smart contracts and decentralized applications frequently need on-chain randomness for NFT generation, validator selection, governance, and game mechanics. QRNG provides an off-chain source of verifiable randomness.

**Practical example:** Use the QRNG API as a randomness oracle for a Solidity smart contract.

### 7. IoT Security

Devices with limited computational resources often rely on weak entropy sources for key generation. QRNG exposed via a lightweight API provides a strong external entropy source for IoT device provisioning.

---

## Tech Stack

| Component | Technology | Purpose |
|---|---|---|
| Quantum circuits | Qiskit 1.x | Building and running quantum circuits |
| Quantum simulator | Qiskit Aer (AerSimulator) | Simulating quantum behavior on CPU |
| REST API | FastAPI | HTTP endpoints for random number generation |
| Web server | Uvicorn | ASGI server running the FastAPI app |
| Testing | Pytest + httpx | Unit and integration tests |
| Containerization | Docker + Docker Compose | Packaging and deployment |
| Language | Python 3.11+ | Core implementation language |

---

## 📂 Project Structure

```text
qrng/
├── .github/
│   └── workflows/
│       └── tests.yml             # GitHub Actions automated testing pipeline
├── docs/
│   └── theory.md                 # Quantum mechanics theory and explanations
├── examples/
│   └── basic_usage.py            # Example scripts for using the package
├── qrng/                         # Main application package
│   ├── __init__.py               # Package initialization
│   ├── cli.py                    # Command-Line Interface (CLI) configuration
│   ├── core.py                   # Core logic (rejection sampling, boundaries)
│   ├── simulator.py              # Qiskit quantum circuit simulator logic
│   └── web.py                    # FastAPI web server and web UI
├── tests/                        # Pytest automated test suite
│   ├── test_core.py              # Tests for core generation logic
│   └── test_simulator.py         # Tests for the quantum simulator
├── .gitignore                    # Files ignored by Git
├── CONTRIBUTING.md               # Guidelines for contributing to the project
├── Dockerfile                    # Docker container build instructions
├── LICENSE                       # Project license
├── README.md                     # Project documentation
├── requirements.txt              # Python dependency list
└── setup.py                      # Local package installation configuration
```

---

## Getting Started

### Prerequisites

| Tool | Version | Download |
|---|---|---|
| Python | 3.11 or higher | [python.org](https://python.org/downloads) |
| Git | Any recent version | [git-scm.com](https://git-scm.com) |
| Docker Desktop | Any recent version | [docker.com](https://www.docker.com/products/docker-desktop) |

---

### Installation

**Step 1 — Clone the repository**

```bash
git clone git@github.com:YOURUSERNAME/qrng.git
cd qrng
```

**Step 2 — Create and activate a virtual environment**

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac / Linux
source venv/bin/activate
```

**Step 3 — Install dependencies**

```bash
pip install -r requirements.txt
```

**Step 4 — Verify the installation**

```bash
python -c "from qiskit_aer import AerSimulator; print('Quantum simulator ready.')"
```

Expected output: `Quantum simulator ready.`

---

### Running with Docker

Recommended for most users. Docker handles the full environment automatically.

```bash
docker compose up --build
```

Then open the application in your browser (check the output for the URL).

To stop:
```bash
docker compose down
```

---

### Running Locally

```bash
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

uvicorn qrng.web:app --reload
```

The application will start on a local port. Check the terminal output for the exact URL.

---

## Using the API

### `GET /health`
```bash
curl https://qrng--gurbani4444kaur.replit.app/health
# {"status": "ok"}
```

### `GET /random/int`
```bash
curl "https://qrng--gurbani4444kaur.replit.app/random/int?min=1&max=100"
# {"value": 57, "min": 1, "max": 100, "type": "integer"}
```

### `GET /random/float`
```bash
curl https://qrng--gurbani4444kaur.replit.app/random/float
# {"value": 0.7318493, "type": "float"}
```

### `GET /random/bytes`
```bash
curl "https://qrng--gurbani4444kaur.replit.app/random/bytes?n=32"
# {"value": "a3f19c2d847e1b56f0234dc891a7023b", "bytes": 32, "type": "hex"}
```

### From Python

```python
import httpx

BASE_URL = "https://qrng--gurbani4444kaur.replit.app"

print(httpx.get(f"{BASE_URL}/random/int", params={"min": 1, "max": 100}).json())
print(httpx.get(f"{BASE_URL}/random/float").json())
print(httpx.get(f"{BASE_URL}/random/bytes", params={"n": 32}).json())
```

### From JavaScript

```javascript
const res = await fetch('https://qrng--gurbani4444kaur.replit.app/random/int?min=1&max=100');
const data = await res.json();
console.log(data.value);
```

---

## Using the Web Interface

Open the Replit deployment in your browser:

### 🌐 **[https://qrng--gurbani4444kaur.replit.app](https://qrng--gurbani4444kaur.replit.app)**

For the **interactive API documentation** (try every endpoint in the browser):

- **[https://qrng--gurbani4444kaur.replit.app/docs](https://qrng--gurbani4444kaur.replit.app/docs)**

---

## Running Tests

```bash
pytest tests/ -v
```

Expected output:
```
tests/test_circuit.py::test_circuit_returns_bitstring PASSED
tests/test_circuit.py::test_bitstring_correct_length PASSED
tests/test_generator.py::test_integer_in_range PASSED
tests/test_generator.py::test_float_between_zero_and_one PASSED
tests/test_api.py::test_health_endpoint PASSED
tests/test_api.py::test_random_int_endpoint PASSED
tests/test_api.py::test_random_float_endpoint PASSED

7 passed in 3.42s
```

Tests run automatically on every push to GitHub via GitHub Actions.

---

## Using QRNG in Your Own Project

### Option 1 — Call the API directly

Use the Replit deployment or your own instance:

```python
import httpx

BASE_URL = "https://qrng--gurbani4444kaur.replit.app"

# Get a random integer
response = httpx.get(f"{BASE_URL}/random/int", params={"min": 1, "max": 100})
print(response.json())

# Get a random float
response = httpx.get(f"{BASE_URL}/random/float")
print(response.json())

# Get random bytes
response = httpx.get(f"{BASE_URL}/random/bytes", params={"n": 32})
print(response.json())
```

### Option 2 — Install as a Python package

```bash
git clone git@github.com:YOURUSERNAME/qrng.git
pip install -e ./qrng
```

```python
from qrng.generator import QuantumGenerator

gen = QuantumGenerator()
print(gen.random_int(min=1, max=100))
print(gen.random_float())
print(gen.random_bytes(n=32))
```

### Option 3 — Docker + any language

```bash
docker compose up -d
curl http://localhost:8000/random/int?min=0&max=255
```

### Drop-in replacement for Python's `random` module

```python
import httpx

class QuantumRandom:
    def __init__(self, base_url="https://qrng--gurbani4444kaur.replit.app"):
        self.base_url = base_url

    def randint(self, a, b):
        r = httpx.get(f"{self.base_url}/random/int", params={"min": a, "max": b})
        return r.json()["value"]

    def random(self):
        r = httpx.get(f"{self.base_url}/random/float")
        return r.json()["value"]

rng = QuantumRandom()
print(rng.randint(1, 6))    # Quantum dice roll
print(rng.random())         # Quantum float
```

---

## Contributing

### Setting Up for Development

```bash
git clone git@github.com:YOURUSERNAME/qrng.git
cd qrng

python -m venv venv
venv\Scripts\activate      # Windows
source venv/bin/activate   # Mac/Linux

pip install -r requirements.txt
pytest tests/ -v
```

### Branching Strategy

Never commit directly to `main`. Create a branch for every change:

```bash
git checkout -b feat/add-random-uuid-endpoint
git add .
git commit -m "feat: add random UUID generation endpoint"
git push origin feat/add-random-uuid-endpoint
```

Then open a **Pull Request** on GitHub.

### Commit Message Format

This project uses [Conventional Commits](https://www.conventionalcommits.org/):

```
feat:     a new feature
fix:      a bug fix
docs:     documentation changes
test:     adding or fixing tests
chore:    maintenance, dependency updates
refactor: code change that is neither a fix nor a feature
```

### Pull Request Checklist

- [ ] All existing tests pass (`pytest tests/ -v`)
- [ ] New functionality has tests
- [ ] README updated if endpoints or features were added
- [ ] Commit messages follow Conventional Commits

### Ideas for Contributions

- New output formats (UUID, Base64, alphanumeric strings)
- A Python client library (`pip install qrng-client`)
- Performance benchmarks comparing QRNG vs PRNG
- Statistical test suite (NIST SP 800-22)
- Improved web interface
- Cloud deployment guides (Railway, Render, Fly.io)

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

MIT means: use it freely in personal or commercial projects, modify it, distribute it — just keep the copyright notice.

---

## Acknowledgements

- [IBM Qiskit](https://qiskit.org/) - the open-source quantum computing framework
- [Qiskit Aer](https://github.com/Qiskit/qiskit-aer) - the high-performance quantum circuit simulator
- [FastAPI](https://fastapi.tiangolo.com/) - the modern Python web framework
- Research by Tudor et al. (Stevens Institute of Technology) on quantum random numbers in financial engineering
- Quantum Dice & HSBC collaboration on QRNG-enhanced Monte Carlo simulations (2024)

---

*Built with quantum mechanics. Runs on your laptop. Accessible globally.*
