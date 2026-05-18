from qrng.simulator import run_quantum_circuit
def test_run_quantum_circuit():
    '''test that the simulator returns a valid binary string.
    '''
    num_qubits = 4
    result = run_quantum_circuit(num_qubits)


    #1. it should return a string
    assert isinstance(result, str)

    #2. the string should be exactly 4 characters long (since we asked for 4 qubits)
    assert len(result) == num_qubits
   
    #3. it should only contain '0's and '1's
    assert all(bit in '01' for bit in result)