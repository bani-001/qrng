import math 
from .simulator import run_quantum_circuit
def generate_random_int(min_val: int, max_val: int) -> int:
    """generates a true random int between min_val and max_val (inclusive)using quantum rejection sampling."""
    if min_val >= max_val:
        raise ValueError('min_val must be strictly less than max_val')
    range_size = max_val - min_val

    #calculating the qubits needed
    num_qubits = math.ceil(math.log2(range_size + 1))

    while True:
        #get raw binarry string from the quantum sim
        binary_str = run_quantum_circuit(num_qubits)

        #convert binary to a decimal number
        measured_value = int(binary_str, 2)


        #if it's within our valid range, return it. otherwise, loop and roll again.
        if measured_value <= range_size:
            return min_val + measured_value
