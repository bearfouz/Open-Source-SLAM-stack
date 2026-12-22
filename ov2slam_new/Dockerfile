# OV2SLAM (original ROS1 branch) on Ubuntu 18.04 + ROS Melodic
FROM ros:melodic-ros-base-bionic

SHELL ["/bin/bash", "-c"]

# Build tools, ROS packages, Ceres dependencies, OpenCV 3.2 + contrib
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential cmake git ca-certificates \
    ros-melodic-cv-bridge \
    ros-melodic-image-transport \
    ros-melodic-tf \
    ros-melodic-pcl-ros \
    ros-melodic-rviz \
    ros-melodic-realsense2-camera \
    ros-melodic-realsense2-description \
    libeigen3-dev \
    libopencv-dev libopencv-contrib-dev \
    libgoogle-glog-dev libgflags-dev libatlas-base-dev libsuitesparse-dev \
    && rm -rf /var/lib/apt/lists/*

# OpenGV (optional for OV2SLAM, used for the paper's results)
RUN git clone --depth 1 https://github.com/laurentkneip/opengv.git /opt/opengv \
    && mkdir /opt/opengv/build && cd /opt/opengv/build \
    && cmake .. -DCMAKE_BUILD_TYPE=Release \
    && make -j2 install

# OV2SLAM source
WORKDIR /catkin_ws/src
RUN git clone --depth 1 https://github.com/ov2slam/ov2slam.git

# Thirdparty: obindex2, iBoW-LCD, Sophus, Ceres
# The script doesn't stop on errors, so check the outputs afterwards
WORKDIR /catkin_ws/src/ov2slam
RUN bash build_thirdparty.sh \
    && test -f Thirdparty/ibow_lcd/build/liblcdetector.so \
    && test -d Thirdparty/ceres-solver/install/lib

# Build the package
WORKDIR /catkin_ws
RUN source /opt/ros/melodic/setup.bash && catkin_make -j2 -DCMAKE_BUILD_TYPE=Release

RUN echo "source /catkin_ws/devel/setup.bash" >> /root/.bashrc

CMD ["bash"]
