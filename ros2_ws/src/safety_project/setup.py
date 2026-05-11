from setuptools import find_packages, setup

package_name = 'safety_project'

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
    maintainer='yilma',
    maintainer_email='yilma@todo.todo',
    description='ISO 15066 DFA Controller',
    license='TODO: License declaration',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'dfa_node = safety_project.dfa_node:main'
        ],
    },
)
