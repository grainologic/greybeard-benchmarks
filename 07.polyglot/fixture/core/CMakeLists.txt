cmake_minimum_required(VERSION 3.20)
project(colstat CXX)

add_executable(colstat src/colstat.cpp)
set_property(TARGET colstat PROPERTY CXX_STANDARD 17)
set_property(TARGET colstat PROPERTY CXX_STANDARD_REQUIRED ON)
