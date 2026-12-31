#!/usr/bin/env python

"""The setup script for mazer."""

from setuptools import setup, find_packages
import os
from glob import glob

# os.system('bash install.sh')


requirements = ['flask==3.1.3',
                'flask_cors==6.1.0',
                'graphene==2.1.9',
                'flask_graphql==2.0.1',
                'turtleplus==0.1',
                'svgwrite==1.4',
                'pymongo==4.18.3',
                'bcrypt==4.3.0',
                'python-dotenv==1.2.2'
                ]

test_requirements = ['pytest==9.0.3',
                     'pytest-cov==7.1.0',
                     'flake8==7.3.0']

setup(
    author="Rajat Shestha",
    author_email='shrestharajat@hotmail.com',
    python_requires='>=3.10',
    classifiers=[
        'Development Status :: 2 - Alpha',
        'Intended Audience :: Editors',
        """License :: OSI Approved ::
        Mozilla Public License Version 2.0 (GPLv3)""",
        'Natural Language :: English',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Programming Language :: Python :: 3.13',
    ],
    description="Hosting API",
    install_requires=requirements,
    include_package_data=True,
    keywords='fleet_management',
    name='mazer',
    packages=find_packages('src'),
    package_dir={'': 'src'},
    py_modules=[os.path.splitext(os.path.basename(path))[0]
                for path in glob('src/*.py')],
    test_suite='tests',
    tests_require=test_requirements,
    url="https://github.com/ShresthaRajat/mazer",
    version='0.1.0',
    zip_safe=True,
)
