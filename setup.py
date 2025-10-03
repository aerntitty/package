from setuptools import setup, find_packages

setup(
    name='mypackage',
    version='0.1.0',
    packages=find_packages(exclude=['tests*']),
    license='MIT',
    description='A sample Python package',
    long_description=open('README.md').read(),
    install_requires=['numpy', 'pandas'],
    url='',
    author='<Nora Iyeh>',
    author_email='<niyeh24@gmail.com>'
    
    
)