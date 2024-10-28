from setuptools import find_packages, setup

setup(
    name="leet-code",
    version="0.0.1",
    packages=find_packages(),
    install_requires=[
        # list of required packages
        "numpy",
        "pandas",
        "ipykernel"
    ],
)
