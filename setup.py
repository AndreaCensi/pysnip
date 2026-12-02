import json

from setuptools import setup # type: ignore

with open("setup.json") as f:
    data = json.load(f)

# setup package
params = dict(
    name=data["package_name"],
    author=data["author"],
    author_email=data["author_email"],
    url=data["url"],
    tests_require=data["tests_require"],
    # PY-PACKAGE-OPTIONAL-001 / ZT-PY-FILE-001: retain declared and test extras.
    extras_require={**data.get("extras_require", {}), "test": data["tests_require"]},
    install_requires=data["install_requires"],
    python_requires=data.get("python_requires"),
    package_dir={"": data["srcdir"]},
    packages=data["packages"],
    # py_modules=data["py_modules"],
    long_description="",
    version=data["version"],
    entry_points=data["entry_points"],
    zip_safe=data["zip_safe"],
    include_package_data=data["include_package_data"],
)

setup(**params)

# sigil e39deb145e3b76b63f9b824cf79c1de1
# template-meta template-version=2.8
# template-meta zuper-templating-version=17.6.2612021238
