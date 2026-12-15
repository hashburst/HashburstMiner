find_path(
    HWLOC_INCLUDE_DIR
    NAMES hwloc.h
    PATHS "${HashburstMiner_DEPS}" ENV "HashburstMiner_DEPS"
    PATH_SUFFIXES "include"
    NO_DEFAULT_PATH
)

find_path(HWLOC_INCLUDE_DIR NAMES hwloc.h)

find_library(
    HWLOC_LIBRARY
    NAMES hwloc.a hwloc libhwloc
    PATHS "${HashburstMiner_DEPS}" ENV "HashburstMiner_DEPS"
    PATH_SUFFIXES "lib"
    NO_DEFAULT_PATH
)

find_library(HWLOC_LIBRARY NAMES hwloc.a hwloc libhwloc)

set(HWLOC_LIBRARIES ${HWLOC_LIBRARY})

# Homebrew's static hwloc includes XML and OpenCL discovery components.
# Resolve their link dependencies from the Apple SDK, not Homebrew dylibs.
if (APPLE AND HWLOC_LIBRARY MATCHES "\\.a$")
    execute_process(COMMAND xcrun --show-sdk-path
        OUTPUT_VARIABLE HWLOC_APPLE_SDK OUTPUT_STRIP_TRAILING_WHITESPACE
        RESULT_VARIABLE HWLOC_SDK_RESULT)
    if (NOT HWLOC_SDK_RESULT EQUAL 0)
        message(FATAL_ERROR "Cannot resolve Apple SDK for static hwloc")
    endif()
    find_library(HWLOC_XML2_LIBRARY NAMES xml2
        PATHS "${HWLOC_APPLE_SDK}/usr/lib" NO_DEFAULT_PATH REQUIRED)
    find_library(HWLOC_OPENCL_FRAMEWORK NAMES OpenCL
        PATHS "${HWLOC_APPLE_SDK}/System/Library/Frameworks" NO_DEFAULT_PATH REQUIRED)
    list(APPEND HWLOC_LIBRARIES "${HWLOC_XML2_LIBRARY}" "${HWLOC_OPENCL_FRAMEWORK}")
endif()
set(HWLOC_INCLUDE_DIRS ${HWLOC_INCLUDE_DIR})

include(FindPackageHandleStandardArgs)
find_package_handle_standard_args(HWLOC DEFAULT_MSG HWLOC_LIBRARY HWLOC_INCLUDE_DIR)
