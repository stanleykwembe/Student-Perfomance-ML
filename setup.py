#from setuptpools import find_packages, setup

def get_requirements(file_path: str) -> list:
    with open(file_path) as f:
        requirements = f.read().splitlines()
    return requirements


print(get_requirements("requirements.txt"))

'''
setup(
    name="ml-project",
    version="0.0.1",
    description="Full featured Redis cache backend for Django",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="Stanley Kwembe",
    author_email="skwembeproff@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt"),
    )
'''