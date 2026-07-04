#!/usr/bin/env python3
# Software License Agreement (BSD License)
#
# Copyright (c) 2021, UFACTORY, Inc.
# All rights reserved.
#
# Author: Vinman <vinman.wen@ufactory.cc> <vinman.cub@gmail.com>

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch_ros.substitutions import FindPackageShare


def generate_launch_description():
    robot_ip = LaunchConfiguration('robot_ip')
    hw_ns = LaunchConfiguration('hw_ns', default='ufactory')
    # Was accepted by callers (e.g. run.launch.py passes add_gripper:='true')
    # but never forwarded here, so _robot_moveit_realmove.launch.py always
    # saw its own default=False and the driver never registered the
    # open/close/stop_lite6_gripper ROS services (see xarm_driver.cpp,
    # add_gripper gates that). That's why those services were never
    # reachable regardless of anything on the robodice side.
    add_gripper = LaunchConfiguration('add_gripper', default=False)

    # robot moveit realmove launch
    # xarm_moveit_config/launch/_robot_moveit_realmove.launch.py
    robot_moveit_realmove_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(PathJoinSubstitution([FindPackageShare('xarm_moveit_config'), 'launch', '_robot_moveit_realmove.launch.py'])),
        launch_arguments={
            'robot_ip': robot_ip,
            'dof': '6',
            'robot_type': 'lite',
            'hw_ns': hw_ns,
            'no_gui_ctrl': 'false',
            'add_gripper': add_gripper,
        }.items(),
    )
    
    return LaunchDescription([
        robot_moveit_realmove_launch
    ])
