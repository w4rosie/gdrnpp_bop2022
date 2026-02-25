cmake_minimum_required(VERSION 3.1)
# 3.8 gives us built-in CUDA support; 3.10 gives us OpenGL::EGL
project(CppEGLRenderer)

set(CMAKE_CXX_STANDARD 11)
# Force include path for EGL headers (conda compiler workaround)
set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} -I/usr/include")

find_package(CUDA REQUIRED)
set(CUDA_LIBRARIES PUBLIC ${CUDA_LIBRARIES})
# Add EGL/OpenGL includes to CUDA compilation
set(CUDA_NVCC_FLAGS ${CUDA_NVCC_FLAGS} -I/usr/include)
# Ensure CUDA knows about include directories
list(APPEND CUDA_INCLUDE_DIRS /usr/include)


#find_package(pybind11 REQUIRED)
add_subdirectory(pybind11)


# Manual OpenGL/EGL setup (bypass find_package issues)
# Search for EGL headers
find_path(EGL_INCLUDE_DIR NAMES EGL/egl.h PATHS /usr/include ${CMAKE_CURRENT_SOURCE_DIR}/egl_include REQUIRED)
message(STATUS "EGL_INCLUDE_DIR: ${EGL_INCLUDE_DIR}")

# Manually set library paths
set(EGL_LIBRARIES /usr/lib/x86_64-linux-gnu/libEGL.so)
set(GL_LIBRARIES /usr/lib/x86_64-linux-gnu/libGL.so)
set(OPENGL_INCLUDE_DIR /usr/include)

message(STATUS "EGL_LIBRARIES: ${EGL_LIBRARIES}")
message(STATUS "GL_LIBRARIES: ${GL_LIBRARIES}")


# Set include directories BEFORE cuda_add_library
include_directories(${EGL_INCLUDE_DIR})
include_directories(${OPENGL_INCLUDE_DIR})

cuda_add_library(CppEGLRenderer MODULE  cpp/egl_renderer.cpp)
# Add include directories explicitly for CUDA target
target_include_directories(CppEGLRenderer PRIVATE ${EGL_INCLUDE_DIR} ${OPENGL_INCLUDE_DIR})
# Equivalent to pass flags -lGL, -lGLU and -lglut
target_link_libraries(CppEGLRenderer PRIVATE pybind11::module dl pthread GL EGL)
set_target_properties(CppEGLRenderer PROPERTIES PREFIX "${PYTHON_MODULE_PREFIX}"
                                         SUFFIX "${PYTHON_MODULE_EXTENSION}")


set(EGL_HEADER_FILES ${EGL_INCLUDE_DIR}/EGL/egl.h ${EGL_INCLUDE_DIR}/EGL/eglext.h)  # TODO: remove for ubuntu >= 18.04


add_executable(query_devices cpp/query_devices.cpp ${EGL_HEADER_FILES})
target_include_directories(query_devices PRIVATE ${EGL_INCLUDE_DIR})  # TODO: remove for ubuntu >= 18.04

add_executable(test_device cpp/test_device.cpp ${EGL_HEADER_FILES})
target_include_directories(test_device PRIVATE ${EGL_INCLUDE_DIR})  # TODO: remove for ubuntu >= 18.04

target_link_libraries(query_devices GL EGL dl pthread)
target_link_libraries(test_device GL EGL dl pthread)
