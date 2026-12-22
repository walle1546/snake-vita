cmake_minimum_required(VERSION 3.16)
option(BUILD_VITA "Build for PS Vita" OFF)

if(BUILD_VITA)
    set(CMAKE_TOOLCHAIN_FILE "$ENV{VITASDK}/share/vita.toolchain.cmake" CACHE FILEPATH "Vita toolchain")
endif()

project(Snake C)

add_executable(Snake src/main.c src/game.c src/draw.c)
target_include_directories(Snake PRIVATE inc)

if(BUILD_VITA)
    target_compile_definitions(Snake PRIVATE SNAKE_VITA)
    include("$ENV{VITASDK}/share/vita.cmake" REQUIRED)
    find_package(SDL2 CONFIG REQUIRED)
    find_package(SDL2_image CONFIG REQUIRED)
    target_link_libraries(SDL2_image::SDL2_image-static INTERFACE pthread)
    if(TARGET SDL2::SDL2main)
        target_link_libraries(Snake PRIVATE SDL2::SDL2main)
    endif()
    target_link_libraries(Snake PRIVATE SDL2_image::SDL2_image-static SDL2::SDL2-static m)
    vita_create_self(Snake.self Snake)
    vita_create_vpk(Snake.vpk GSHA00001 Snake.self
        VERSION 01.00
        NAME "Snake Vita"
        FILE build/img/grass.png img/grass.png
        FILE build/img/apple.png img/apple.png
        FILE build/img/snake.png img/snake.png
    )
else()
    find_package(PkgConfig REQUIRED)
    pkg_check_modules(SDL2 REQUIRED IMPORTED_TARGET sdl2)
    pkg_check_modules(SDL2IMAGE REQUIRED IMPORTED_TARGET SDL2_image)
    target_link_libraries(Snake PRIVATE PkgConfig::SDL2IMAGE PkgConfig::SDL2 m)
endif()
