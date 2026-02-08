from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="json-diff-cli",
    version="1.0.0",
    author="Ross Slaubaugh",
    author_email="ross@example.com",
    description="A fast, flexible CLI tool for comparing JSON files and data structures",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/username/json-diff-cli",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "json-diff=json_diff_cli:main",
        ],
    },
    include_package_data=True,
    keywords="json diff compare cli tool",
    project_urls={
        "Bug Reports": "https://github.com/username/json-diff-cli/issues",
        "Source": "https://github.com/username/json-diff-cli",
    },
)