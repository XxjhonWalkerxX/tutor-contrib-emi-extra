from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="tutor-contrib-emi-extra",
    version="0.1.0",
    author="[Tu Nombre]",
    author_email="[tu-email@example.com]",
    description="Tutor plugin + Django app to store extra registration fields (EMI)",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://gitlab.com/[tu-usuario]/tutor-contrib-emi-extra",
    packages=find_packages(),
    include_package_data=True,
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Framework :: Django",
        "Topic :: Education",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "tutor.plugin.v1": [
            "emi-extra = tutor_emi_extra.plugin",
        ]
    },
    keywords="tutor openedx django plugin education mexico",
)
