#!/usr/bin/env python

from pathlib import Path

from setuptools import setup

this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="gitaura",
    version="0.1.3",
    description="A Python CLI for git repository analytics: commits, file churn, branches, hotspots",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Harsh Nagarkar",
    author_email="harshvn871@gmail.com",
    url="https://github.com/HarshNagarkar17/gitaura",
    packages=["gitaura"],
    python_requires=">=3.6",
    license="MIT",
    keywords=[
        "git",
        "repository",
        "analytics",
        "cli",
        "commits",
        "churn",
        "branches",
        "version-control",
    ],
    project_urls={
        "Homepage": "https://github.com/HarshNagarkar17/gitaura",
        "Repository": "https://github.com/HarshNagarkar17/gitaura",
        "Issues": "https://github.com/HarshNagarkar17/gitaura/issues",
    },
    entry_points={
        "console_scripts": [
            "gitaura = gitaura.gitaura:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Environment :: Console",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Natural Language :: English",
        "Topic :: Software Development :: Version Control :: Git",
    ],
)
