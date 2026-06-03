cmake_minimum_required(VERSION 3.8)
project(aloam_velodyne)

set(CMAKE_BUILD_TYPE "Release")
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_FLAGS_RELEASE "-O3 -Wall -g")

find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(nav_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(std_msgs REQUIRED)
find_package(tf2 REQUIRED)
find_package(tf2_ros REQUIRED)
find_package(pcl_conversions REQUIRED)
find_package(cv_bridge REQUIRED)
find_package(image_transport REQUIRED)
find_package(rosbag2_cpp REQUIRED)

find_package(PCL REQUIRED)
find_package(OpenCV REQUIRED)
find_package(Ceres REQUIRED)
find_package(Eigen3 REQUIRED)

include_directories(
  include
  ${PCL_INCLUDE_DIRS}
  ${CERES_INCLUDE_DIRS}
  ${OpenCV_INCLUDE_DIRS}
  ${EIGEN3_INCLUDE_DIRS}
)

set(COMMON_DEPS
  rclcpp
  geometry_msgs
  nav_msgs
  sensor_msgs
  std_msgs
  tf2
  tf2_ros
  pcl_conversions
)

# ascanRegistration
add_executable(ascanRegistration src/scanRegistration.cpp)
ament_target_dependencies(ascanRegistration ${COMMON_DEPS})
target_link_libraries(ascanRegistration ${PCL_LIBRARIES})

# alaserOdometry
add_executable(alaserOdometry src/laserOdometry.cpp)
ament_target_dependencies(alaserOdometry ${COMMON_DEPS})
target_link_libraries(alaserOdometry ${PCL_LIBRARIES} ${CERES_LIBRARIES})

# alaserMapping
add_executable(alaserMapping src/laserMapping.cpp)
ament_target_dependencies(alaserMapping ${COMMON_DEPS})
target_link_libraries(alaserMapping ${PCL_LIBRARIES} ${CERES_LIBRARIES})

# kittiHelper
add_executable(kittiHelper src/kittiHelper.cpp)
ament_target_dependencies(kittiHelper
  ${COMMON_DEPS}
  cv_bridge
  image_transport
  rosbag2_cpp
)
target_link_libraries(kittiHelper ${PCL_LIBRARIES} ${OpenCV_LIBS})

install(TARGETS
  ascanRegistration
  alaserOdometry
  alaserMapping
  kittiHelper
  DESTINATION lib/${PROJECT_NAME}
)

install(DIRECTORY launch/
  DESTINATION share/${PROJECT_NAME}/launch
)

install(DIRECTORY rviz_cfg/
  DESTINATION share/${PROJECT_NAME}/rviz_cfg
)

install(DIRECTORY include/
  DESTINATION include
)

ament_package()
