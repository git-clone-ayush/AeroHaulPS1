#!/bin/bash

PX4_DIR=~/PX4-Autopilot

echo "Resetting PX4 SITL parameters..."

rm -rf $PX4_DIR/build/px4_sitl_default/rootfs/eeprom

echo "Done."