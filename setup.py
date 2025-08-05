from setuptools import setup
import sys
import os

# Get the long description from the README file
with open('README.md', 'r', encoding='utf-8') as f:
    long_description = f.read()

setup(
    name="csv-to-iif-converter",
    version="1.0.0",
    description="A GUI application to convert CSV files to QuickBooks IIF format",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Lusayo Ambonishe",
    author_email="lusayoambonisheaim@.com",
    url="https://github.com/lusayo-ui/Csv_to_Iif_Converter",
    packages=[],
    install_requires=[
        'customtkinter>=5.2.1',
        'pillow>=10.0.0',
    ],
    python_requires='>=3.7',
    entry_points={
        'console_scripts': [
            'csv-to-iif=csv_to_iif_gui:main',
        ],
    },
    classifiers=[
        'Development Status :: 4 - Beta',
        'Intended Audience :: End Users/Desktop',
        'License :: OSI Approved :: MIT License',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.7',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Operating System :: Microsoft :: Windows',
    ],
    keywords='quickbooks iif csv converter accounting',
    project_urls={
        'Bug Reports': 'https://github.com/lusayo-ui/Csv_to_Iif_Converter/issues',
        'Source': 'https://github.com/lusayo-ui/Csv_to_Iif_Converter',
    },
)
