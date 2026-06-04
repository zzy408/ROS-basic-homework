from setuptools import find_packages, setup

package_name = 'basic'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        ('share/' + package_name + '/config',
            ['src/figure8_config.yaml']),
        ('share/' + package_name + '/launch',
            ['launch/figure8.launch.py']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='zhuziyuan',
    maintainer_email='3540708100@qq.com',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            'figure8_node = src.basic_homework:main',
        ],
    },
)
