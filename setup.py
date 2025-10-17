from setuptools import setup, find_packages

setup(
    name='divine_racksson_empire',
    version='0.1.0',
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        'fastapi','uvicorn','pydantic','numpy','torch','sqlalchemy','pymongo','cryptography','requests'
    ],
    entry_points={
        'console_scripts': [
            'divine-launch = main_launcher:main'
        ]
    }
)
