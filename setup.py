from setuptools import setup, find_packages

setup(
    name="qrng",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "qiskit>=2.0.0",
        "qiskit-aer>=0.17.0"
    ],
    entry_points={
        'console_scripts': [
            'qrng=qrng.cli:main',
        ],
    },
    
) 