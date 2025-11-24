import setuptools

with open("ptntlmauth/_version.py") as f:
    __version__ = f.readline().split('"')[1]

with open("README.md", "r") as fh:
    long_description = fh.read()

setuptools.setup(
    name="ptntlmauth",
    description="NTLM authentication encoder/decoder (Penterep tool)",
    version=__version__,
    author="Penterep",
    author_email="xvasic34@vutbr.cz",
    url="https://www.penterep.com/",
    license="GPLv3+",
    packages=setuptools.find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: Implementation :: CPython",
        "Environment :: Console",
        "Topic :: Security",
        "License :: OSI Approved :: GNU General Public License v3 or later (GPLv3+)",
    ],
    python_requires=">=3.12",
    install_requires=["ptlibs>=1.0.6", "ntlm-auth>=1.5.0"],
    entry_points={"console_scripts": ["ptntlmauth = ptntlmauth.ptntlmauth:main"]},
    include_package_data=True,
    long_description=long_description,
    long_description_content_type="text/markdown",
)
