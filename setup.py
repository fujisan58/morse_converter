# SPDX-FileCopyrightText: 2026 Shota Fujii
# SPDX-License-Identifier: BSD-3-Clause
from setuptools import find_packages, setup

package_name = 'morse_converter'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Shota Fujii',
    maintainer_email='hsnjz05607@yahoo.co.jp',
    description='Convert input text to Morse code',
    license='BSD-3-Clause',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'converter = morse_converter.converter:main',
            'blinker = morse_converter.blinker:main',
            'viewer = morse_converter.viewer:main',
        ],
    },
)
