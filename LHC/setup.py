from setuptools import setup, find_packages

setup(
    name="signal_ICT_Isha_12",   # ⚠️ use your actual folder name here
    version="0.1",
    author="Isha Dave",
    author_email="isha.dave138383@marwadiuniversity.ac.in",  # optional
    description="Python package for signal generation and operations in ICT",
    long_description=open("README.md", "r", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    packages=find_packages(),
    install_requires=[
        "numpy",
        "matplotlib"
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
)
