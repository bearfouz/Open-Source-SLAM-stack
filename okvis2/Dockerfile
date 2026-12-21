ARG ARCHITECTURE=amd64
ARG ROS_DISTRO=humble
ARG BASE_IMAGE=${ARCHITECTURE}/ros:${ROS_DISTRO}-ros-core
FROM $BASE_IMAGE

ARG ROS_DISTRO=humble

RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        python3-colcon-common-extensions build-essential cmake pkg-config git \
        liblapack-dev libblas-dev libatlas-base-dev \
        libeigen3-dev libopencv-dev libpcl-dev \
        libboost-dev libboost-filesystem-dev \
        libgoogle-glog-dev libgflags-dev libsuitesparse-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /Open-Source-SLAM-stack/src/OKVIS/src
RUN git clone --recurse-submodules https://github.com/smartroboticslab/okvis2.git

WORKDIR /Open-Source-SLAM-stack
RUN apt-get update \
    && DEBIAN_FRONTEND=noninteractive apt-get install -y --no-install-recommends \
        ros-${ROS_DISTRO}-ament-cmake-python \
        ros-${ROS_DISTRO}-eigen3-cmake-module \
        ros-${ROS_DISTRO}-cv-bridge \
        ros-${ROS_DISTRO}-sensor-msgs \
        ros-${ROS_DISTRO}-visualization-msgs \
        ros-${ROS_DISTRO}-nav-msgs \
        ros-${ROS_DISTRO}-pcl-msgs \
        ros-${ROS_DISTRO}-pcl-conversions \
        ros-${ROS_DISTRO}-rclpy \
        ros-${ROS_DISTRO}-rclcpp \
        ros-${ROS_DISTRO}-rclcpp-components \
        ros-${ROS_DISTRO}-rosbag2-cpp \
        ros-${ROS_DISTRO}-rosbag2-storage \
        ros-${ROS_DISTRO}-rosbag2-storage-default-plugins \
        ros-${ROS_DISTRO}-tf2 \
        ros-${ROS_DISTRO}-tf2-ros \
        ros-${ROS_DISTRO}-image-transport \
        ros-${ROS_DISTRO}-message-filters \
        ros-${ROS_DISTRO}-librealsense2 \
        ros-${ROS_DISTRO}-rviz2 \
    && rm -rf /var/lib/apt/lists/*

RUN . /opt/ros/${ROS_DISTRO}/setup.sh \
    && colcon build --cmake-args \
        -DBUILD_ROS2=ON \
        -DCMAKE_BUILD_TYPE=Release \
        -DUSE_NN=OFF \
        -DHAVE_LIBREALSENSE=ON
        
RUN echo 'source /opt/ros/${ROS_DISTRO}/setup.bash' >> /root/.bashrc \
 && echo 'source /Open-Source-SLAM-stack/install/setup.bash' >> /root/.bashrc
