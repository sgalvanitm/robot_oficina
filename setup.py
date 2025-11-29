from setuptools import find_packages, setup

package_name = 'robot_oficina'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/launch', ['launch/robot_launch.py']),
        ('share/' + package_name + '/worlds', ['worlds/break_room.wbt']),
        ('share/' + package_name + '/resource', ['resource/my_robot.urdf']),
        ('share/' + package_name + '/resource', ['resource/ros2_control.yml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='hector-vargas',
    maintainer_email='hectorsimon.vargas@upaep.mx',
    description='TODO: Package description',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'obstacle_avoider = robot_oficina.obstacle_avoider:main',
        ],
    },
)
