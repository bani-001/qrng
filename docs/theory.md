# The Theory Behind QRNG

This Quantum Random Number Generator (QRNG) uses true quantum mechanics to generate randomness, rather than the pseudo-random algorithms used by standard computers.

## How It Works: Superposition

In classical computing, a bit is strictly a `0` or a `1`. 

In quantum computing, a qubit can exist as both a `0` and a `1` at the exact same time. This state is called **Superposition**. 

### The Hadamard Gate (H-Gate)
In our code (`simulator.py`), we apply a Hadamard gate to our qubits. The H-Gate takes a qubit that is resting at `0` and perfectly balances it into a state of superposition.

At this exact moment, the qubit is hovering in a state of probability. It is neither 0 nor 1. 

### The Measurement
When we finally measure the qubit, quantum mechanics forces it to "collapse" into a definitive state. Because it was perfectly balanced by the H-Gate, there is a mathematically perfect 50% chance it becomes a `0` and a 50% chance it becomes a `1`.

This collapse is a fundamental law of physics, making the resulting binary string entirely unpredictable and truly random.

## Rejection Sampling
Because qubits generate numbers in powers of 2 (e.g., 3 qubits can make 0-7), we use a technique called Rejection Sampling in `core.py`. If a user asks for a number between 1 and 5, and the quantum circuit generates a 7, we simply discard the result and run the circuit again until a valid number is found.