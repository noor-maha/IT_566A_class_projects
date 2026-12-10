#!/bin/bash

# Global Constants
declare -r SRC_DIR="src"
declare -r TOOLS="git python3 pipenv"

check_tools() {
    echo "Checking for required tools..."
    for tool in $TOOLS
    do
        command -v $tool &> /dev/null && \
        echo "$tool: OK" || \
        (echo "$tool: MISSING"; exit 1) || return 1
    done
}

display_usage() {
    echo
    echo "Usage:"
    echo "    ./build.sh --checktools"
    echo "    ./build.sh --help"
    echo "    ./build.sh --install"
    echo "    ./build.sh --runmain"
    echo
}

default_action() {
    check_tools
    display_usage
}

runmain() {
    pipenv run python3 $SRC_DIR/main.py -c config/app_config.yaml
}

install() {
    pipenv install
}

case "$1" in
    --checktools)
        check_tools
        ;;
    --help)
        display_usage
        ;;
    --install)
        install
        ;;
    --runmain)
        runmain
        ;;
    *)
        default_action
        ;;
esac