try:
    from setuptools import setup, find_packages
except ImportError:
    from distutils.core import setup

    def find_packages():
        return []

with open("README.md", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="cross-runtime-event-fabric",
    version="1.0.0",
    author="K E Sri Jhansi",
    description="An ultra-low latency kernel-level IPC event fabric for Node.js and Python microservices.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/cross-runtime-event-fabric",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.13",
        "Operating System :: Microsoft :: Windows",
        "Operating System :: POSIX :: Linux",
    ],
    license="MIT",
    python_requires=">=3.8",
)
