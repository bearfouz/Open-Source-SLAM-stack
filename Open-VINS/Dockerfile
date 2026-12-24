# OpenVINS (ROS 2 branch, master) on Ubuntu 22.04 + ROS 2 Humble, with RealSense ROS wrapper
FROM osrf/ros:humble-desktop

SHELL ["/bin/bash", "-c"]
ENV DEBIAN_FRONTEND=noninteractive

# Build tools, OpenVINS dependencies, plotting tools for ov_eval, RealSense wrapper
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential cmake git nano \
    python3-colcon-common-extensions \
    libeigen3-dev libboost-all-dev \
    libopencv-dev libopencv-contrib-dev \
    libgoogle-glog-dev libgflags-dev libatlas-base-dev libsuitesparse-dev libceres-dev \
    python3-dev python3-matplotlib python3-numpy python3-psutil python3-tk \
    ros-humble-realsense2-camera \
    ros-humble-realsense2-description \
    && rm -rf /var/lib/apt/lists/*

# OpenVINS source
WORKDIR /root/ov_ws/src
RUN git clone --depth 1 https://github.com/rpng/open_vins.git

# Build all OpenVINS packages (ov_core, ov_data, ov_eval, ov_init, ov_msckf)
WORKDIR /root/ov_ws
RUN source /opt/ros/humble/setup.bash \
    && colcon build --event-handlers console_cohesion+ \
       --cmake-args -DCMAKE_BUILD_TYPE=Release \
       --parallel-workers 2

# Source the workspace in every interactive shell
RUN echo "source /root/ov_ws/install/setup.bash" >> /root/.bashrc

CMD ["bash"]
