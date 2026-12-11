cmake_minimum_required(VERSION 3.22.1)
project(gta_vulkan_probe LANGUAGES CXX)

if(NOT ANDROID)
    message(FATAL_ERROR "This native probe is intended to be built with the Android NDK.")
endif()

add_library(gta_vulkan_probe SHARED src/vulkan_probe.cpp)
target_compile_features(gta_vulkan_probe PRIVATE cxx_std_17)
target_compile_options(gta_vulkan_probe PRIVATE -Wall -Wextra -Wpedantic)

find_library(VULKAN_LIBRARY vulkan REQUIRED)
find_library(ANDROID_LOG_LIBRARY log REQUIRED)
target_link_libraries(gta_vulkan_probe PRIVATE ${VULKAN_LIBRARY} ${ANDROID_LOG_LIBRARY})
