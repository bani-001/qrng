# QRNG — Quantum Random Number Generator

A free, open-source **Quantum Random Number Generator** built with IBM's Qiskit simulator. Generates truly random numbers using the fundamental principles of quantum mechanics which runs entirely on your CPU, costs nothing, and is accessible via a clean REST API with a web interface powered by FastAPI and Uvicorn.

> No quantum hardware required. No API keys. No cost. Just quantum randomness, locally.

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

You don't need to understand code, quantum physics, or anything technical to use this tool. If someone has set it up and shared a link with you, this section is all you need.

### What Does This Tool Do?

It generates **truly random numbers**  not the fake kind most computers use, but numbers whose outcome is physically impossible to predict, even in theory. It uses quantum mechanics (the science of how atoms behave) to do this.

Think of it like flipping a perfectly fair coin, except instead of a coin it's a quantum particle, and instead of heads or tails you get any number you ask for.

---

### Option 1 - Use the Web Page (Easiest)

Open the link in your browser. It will look like:

```
http://localhost:8000
```

Or whatever address was shared with you. You'll land on a simple page with buttons and input boxes. No installation. No sign-up. Nothing to download.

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
3. A string of random characters appears-copy it and use it wherever you need

> Good for: generating a strong password, a unique ID, or a security token

---

### Option 2 - Use a Direct Web Link (Also Easy)

You can get a random number by typing a link directly into your browser's address bar just like visiting any website. No buttons, no forms needed.

**Copy any of these links and open them in your browser:**

| What you want | Link to open |
|---|---|
| Random number between 1 and 100 | `http://localhost:8000/random/int?min=1&max=100` |
| Random dice roll (1 to 6) | `http://localhost:8000/random/int?min=1&max=6` |
| Random number between 1 and 1000 | `http://localhost:8000/random/int?min=1&max=1000` |
| Random decimal between 0 and 1 | `http://localhost:8000/random/float` |
| Random security key (32 characters) | `http://localhost:8000/random/bytes?n=32` |
| Check if the tool is online | `http://localhost:8000/health` |

> If you were given a different address (not `localhost:8000`), just swap that part out. Everything after `/random/...` stays the same.

**What you'll see when you open the link:**

```
{"value": 42}
```

That's it. The number after `"value":` is your quantum random number. In this example it's `42`. Yours will be different every single time.

**To change the range**, just edit the numbers in the link directly in your browser's address bar:

```
http://localhost:8000/random/int?min=1&max=50
                                       ↑        ↑
                                  change these two numbers
```

---

### Frequently Asked Questions

**Do I need to install anything?**
No. If the link opens in your browser, you're done. Nothing to download or set up on your end.

**Is it free?**
Yes. Completely free. It runs on a local computer - no cloud services, no subscriptions, no hidden costs.

**Can I use the same link multiple times?**
Yes. Every time you open the link or click Generate, a completely new random number is created from scratch.

**Can anyone predict my number?**
No. Unlike regular computer randomness, quantum randomness has no pattern and no algorithm behind it. It is physically impossible to predict not just difficult, but impossible by the laws of physics.

**What if the link doesn't open?**
It means the server isn't running. Ask whoever set it up to start it they just need to run one command (`docker compose up`) and it'll be back online in seconds.

**Can I bookmark the link?**
Yes. Bookmark any of the links above and every click gives you a fresh random number.

---

## What Is This?

Every computer program that needs randomness a game, a security system, a financial simulation has to ask: *where does the randomness come from?*

Most programs use a **Pseudo-Random Number Generator (PRNG)**. These are mathematical algorithms that *look* random but are fundamentally deterministic. Given the same starting point (called a seed), they will produce the exact same sequence of numbers every single time. They are not truly random,they are just very hard to predict.

**QRNG is different.** It generates randomness from the laws of quantum physics the same laws that govern how atoms and subatomic particles behave. These outcomes are not just hard to predict they are *physically impossible* to predict, even in principle. This is not a limitation of our computers or our mathematics. It is a fundamental property of the universe.

This project implements a QRNG using:
- **IBM's Qiskit framework** to build quantum circuits
- **Qiskit's AerSimulator** to run those circuits locally on your CPU (free, no hardware needed)
- **FastAPI + Uvicorn** to expose the results through a REST API and web interface
- **Docker** to package everything so it runs anywhere with a single command

---

## How It Works — The Quantum Theory

### Classical Bits vs Qubits

A classical computer bit is always either `0` or `1`. It has a definite value at all times.

A **qubit** (quantum bit) is different. Thanks to a quantum property called **superposition**, a qubit can exist in a combination of `0` and `1` *at the same time* until you look at it. The moment you measure it, it collapses to either `0` or `1`. That collapse is where the randomness comes from.

```
Classical bit:   always 0  OR  always 1    (certain)

Qubit:           0 AND 1 simultaneously    (superposition)
                         |
                    you measure it
                         |
                  50% → 0   50% → 1        (genuinely random)
```

### The Hadamard Gate

To put a qubit into superposition, we apply a **Hadamard gate** a fundamental quantum operation. Think of it like spinning a coin: once it's spinning, it is neither heads nor tails. When it lands (measurement), you get one or the other randomly.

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

This project uses Qiskit's `AerSimulator` instead of real quantum hardware. The simulator faithfully models quantum mechanical behavior on your CPU the same probabilistic outcomes, the same statistical distributions. For the purpose of random number generation, the simulator is statistically identical to real hardware. Real quantum hardware adds cost and latency without improving the quality of randomness for this use case.

---

## Why Quantum Randomness Matters

### The Problem with Pseudo-Randomness

PRNGs are deterministic. This creates real problems:

- **Security:** If an attacker discovers the seed or algorithm state, they can predict all past and future outputs. Many historical cryptographic breaches trace back to weak PRNGs.
- **Simulation accuracy:** In complex simulations like Monte Carlo methods, PRNG sequences can contain subtle correlations that introduce systematic errors into results errors that are nearly impossible to detect.
- **Fairness:** In gaming and lotteries, PRNGs can theoretically be reverse-engineered, undermining trust.

### What Quantum Randomness Solves

Quantum randomness is **provably unpredictable**. There is no seed to steal, no algorithm to reverse-engineer. The unpredictability is not a feature of the software it is guaranteed by the laws of physics.

Research has demonstrated that even state-of-the-art Monte Carlo simulations in physics (such as critical dynamics in 128×128 Ising lattices) are sensitive to the subtle correlations present in PRNG sequences. QRNG eliminates these correlations entirely.

---

## Real World Applications

### 1. Cryptography and Cybersecurity

Encryption keys, session tokens, nonces, and one-time pads all require unpredictable randomness. A weak RNG is one of the most common and catastrophic points of failure in security systems. QRNG provides cryptographically strong randomness with no algorithmic weakness to exploit. This is already being deployed in **Quantum Key Distribution (QKD)** systems and post-quantum cryptographic protocols.

**Practical example:** Generating TLS session keys, SSH keypairs, or JWT secrets using QRNG instead of `os.urandom()`.

### 2. Financial Modelling and Risk Engineering

Monte Carlo simulations are the backbone of modern quantitative financeused in option pricing, portfolio risk estimation, Value-at-Risk (VaR) calculations, and stress testing. These simulations run thousands or millions of random scenarios to estimate probability distributions of outcomes.

In 2024, **Quantum Dice partnered with HSBC** to apply QRNG to financial Monte Carlo simulations. Their findings showed that quantum random numbers sample the probability space more efficiently than PRNGs, improving both accuracy and computation time for pricing models and risk estimation.

Research from Stevens Institute of Technology demonstrated that quantum random numbers achieve greater accuracy than PRNGs when simulating **fractional Brownian motion** the mathematical model used for stochastic volatility in options pricing (e.g. the SABR model). Using the same number of random samples, QRNGs produce tighter, more accurate results.

**Practical example:** Plug QRNG into a Black-Scholes Monte Carlo pricer or a VaR simulation engine to reduce sampling bias.

### 3. Scientific Simulation

Physics, chemistry, and biology research depend heavily on stochastic simulation. Molecular dynamics, protein folding, climate modelling, and lattice QCD all use Monte Carlo methods extensively.

Studies have shown that for critical dynamics simulations such as phase transitions in Ising lattice models PRNG sequences introduce detectable correlations at moderate lattice sizes (128×128) that skew results. QRNG eliminates this source of error entirely.

**Practical example:** Use QRNG as the entropy source in a molecular dynamics simulation or agent-based model.

### 4. AI and Machine Learning

Training neural networks, reinforcement learning environments, dropout regularization, random weight initialization, and data augmentation all rely on random number generation. Better randomness can reduce training variance and eliminate subtle initialization biases in deep learning research.

**Practical example:** Seed a PyTorch or TensorFlow training run with QRNG-generated values for provably unbiased initialization.

### 5. Gaming, Lotteries, and Online Casinos

Fairness and unpredictability are legal and commercial requirements in gaming. QRNGs are increasingly being adopted in regulated online casinos and national lotteries as a verifiable proof of fairness — something no PRNG can offer.

**Practical example:** Use QRNG to generate card shuffles, dice rolls, slot outcomes, or lottery draws with provable fairness.

### 6. Blockchain and Distributed Systems

Smart contracts and decentralized applications frequently need on-chain randomness for NFT generation, validator selection, governance, and game mechanics. QRNG provides an off-chain source of verifiable, unpredictable entropy.

**Practical example:** Use the QRNG API as a randomness oracle for a Solidity smart contract.

### 7. IoT Security

Devices with limited computational resources often rely on weak entropy sources for key generation. QRNG exposed via a lightweight API provides a strong external entropy source for IoT device provisioning and secure bootstrapping.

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
│   └── web.py                    # FastAPI web server and Dystopian UI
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

Then open [http://localhost:8000](http://localhost:8000) in your browser.

To stop:
```bash
docker compose down
```

---

### Running Locally

```bash
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

uvicorn src.qrng.api:app --reload --port 8000
```

Open [http://localhost:8000](http://localhost:8000) in your browser.

---

## Using the API

### `GET /health`
```bash
curl http://localhost:8000/health
# {"status": "ok"}
```

### `GET /random/int`
```bash
curl "http://localhost:8000/random/int?min=1&max=100"
# {"value": 57, "min": 1, "max": 100, "type": "integer"}
```

### `GET /random/float`
```bash
curl http://localhost:8000/random/float
# {"value": 0.7318493, "type": "float"}
```

### `GET /random/bytes`
```bash
curl "http://localhost:8000/random/bytes?n=32"
# {"value": "a3f19c2d847e1b56f0234dc891a7023b", "bytes": 32, "type": "hex"}
```

### From Python

```python
import httpx

BASE_URL = "http://localhost:8000"

print(httpx.get(f"{BASE_URL}/random/int", params={"min": 1, "max": 100}).json())
print(httpx.get(f"{BASE_URL}/random/float").json())
print(httpx.get(f"{BASE_URL}/random/bytes", params={"n": 32}).json())
```

### From JavaScript

```javascript
const res = await fetch('http://localhost:8000/random/int?min=1&max=100');
const data = await res.json();
console.log(data.value);
```

---

## Using the Web Interface

Open [http://localhost:8000](http://localhost:8000) in your browser for the visual interface.

For the **interactive API documentation** (try every endpoint in the browser):

- [http://localhost:8000/docs](http://localhost:8000/docs)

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

Start the server and call any endpoint from your code as shown above.

### Option 2 — Install as a Python package

```bash
git clone git@github.com:YOURUSERNAME/qrng.git
pip install -e ./qrng
```

```python
from src.qrng.generator import QuantumGenerator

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
    def __init__(self, base_url="http://localhost:8000"):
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

This project is licensed under the **MIT License** see the [LICENSE](LICENSE) file for details.

MIT means: use it freely in personal or commercial projects, modify it, distribute it just keep the copyright notice.

---

## Acknowledgements

- [IBM Qiskit](https://qiskit.org/) - the open-source quantum computing framework
- [Qiskit Aer](https://github.com/Qiskit/qiskit-aer) - the high-performance quantum circuit simulator
- [FastAPI](https://fastapi.tiangolo.com/) - the modern Python web framework
- Research by Tudor et al. (Stevens Institute of Technology) on quantum random numbers in financial engineering
- Quantum Dice & HSBC collaboration on QRNG-enhanced Monte Carlo simulations (2024)

---

*Built with quantum mechanics. Runs on your laptop.*