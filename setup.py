from setuptools import find_packages, setup

package_name = 'arduino_bridge'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Keerthana',
    maintainer_email='keerthana@example.com',
    description='Arduino to ROS2 bridge for hazard detection.',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'reader_node = arduino_bridge.reader_node:main',
            'hazard_detector = arduino_bridge.hazard_detector_node:main',
        ],
    },
)
