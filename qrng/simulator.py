"this is the quantum engine. it builds the circuit and puts the qubits into superposition, measures them, and returns the raw binary string."
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator

def run_quantum_circuit(num_qubits: int) -> str:
    """creates a superposition circuit, measures it, and returns a binary string.
    """
    circuit = QuantumCircuit(num_qubits, num_qubits)

    #apply Hadamard (H) gate to all qubits for perfect superposition
    for i in range(num_qubits):
        circuit.h(i)
    
    circuit.measure(range(num_qubits), range(num_qubits))

    #run the circuit on the local sim
    simulator = AerSimulator()
    job = simulator.run(circuit, shots=1)
    result = job.result()

    #extract and retrn the binary string (eg.,"101")
    return list(result.get_counts().keys())[0]