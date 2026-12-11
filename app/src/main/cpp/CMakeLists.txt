cmake_minimum_required(VERSION 3.22.1)
project(gtav_lite_android LANGUAGES CXX)

# Reuse the single native Vulkan inventory implementation from the repository.
add_subdirectory(
    "${CMAKE_CURRENT_LIST_DIR}/../../../../native/vulkan-probe"
    "${CMAKE_CURRENT_BINARY_DIR}/vulkan-probe"
)
