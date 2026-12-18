from setuptools import setup, find_packages

setup(
    name='pediatric-icu-drug-titration-calculator',
    version='0.1.0',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    entry_points={"console_scripts": ['run-calculator = src.run_calculator:main']},
    install_requires=open('requirements.txt').read().splitlines(),
    python_requires='>=3.8',
    author='Your Name',
    author_email='your.email@example.com',
    description='A system for calculating drug dosages in a pediatric ICU setting.',
    license='MIT',
    url='https://github.com/alibaba-cloud-platform/pediatric-icu-drug-titration-calculator',
    classifiers=[
        'Programming Language :: Python :: 3',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
    ],
    long_description=open('README.md').read(),
    long_description_content_type='text/markdown',
    include_package_data=True,
    zip_safe=False
)