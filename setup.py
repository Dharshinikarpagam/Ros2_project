from setuptools import setup

package_name = 'ros2_project'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Dharshini',
    maintainer_email='you@example.com',
    description='Simple ROS2 talker node',
    license='MIT',
    entry_points={
        'console_scripts': [
            'talker = ros2_project.publisher:main',
        ],
    },
)
