"""
Basic Usage Example
This script demonstrates how to import and use the QRNG package 
directly in your own Python code.
"""

# Import the core function from our package
from qrng import generate_random_int

def main():
    print("Welcome to the Quantum Casino!")
    
    # We want a random number between 1 and 6 (like a dice roll)
    min_roll = 1
    max_roll = 6
    
    print(f"Rolling a quantum dice (1-6)...")
    
    try:
        # Call our quantum function
        result = generate_random_int(min_roll, max_roll)
        print(f"Result: {result}")
        
        if result == 6:
            print("🎉 Jackpot! You rolled a 6!")
            
    except Exception as e:
        print(f"Quantum interference detected (Error): {e}")

if __name__ == "__main__":
    main()