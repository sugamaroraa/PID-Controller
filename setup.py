from setuptools import setup

package_name = 'auv_pid_controller'

setup(
    name=package_name,
    version='0.1.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='your_email@example.com',
    description='Minimal AUV heave PID node',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'pid_controller = auv_pid_controller.pid_controller:main',
        ],
    },
)

