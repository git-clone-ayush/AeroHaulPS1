#!/bin/bash

PX4_DIR=~/PX4-Autopilot

echo "======================================"
echo " PX4 Drone PID Challenge Setup"
echo "======================================"

# Check PX4 exists
if [ ! -d "$PX4_DIR" ]; then
    echo "ERROR: PX4-Autopilot not found at:"
    echo "$PX4_DIR"
    exit 1
fi

echo ""
echo "Copying custom airframe..."

cp airframes/10015_gazebo-classic_iris \
$PX4_DIR/ROMFS/px4fmu_common/init.d-posix/airframses/

echo "Airframe copied."

echo ""
echo "Copying custom world..."

cp worlds/safe_landing.world \
$PX4_DIR/Tools/simulation/gazebo-classic/sitl_gazebo-classic/worlds/

echo "World copied."

echo ""
echo "Clearing old PX4 parameters..."

rm -rf $PX4_DIR/build/px4_sitl_default/rootfs/eeprom

echo "Parameters reset."

echo ""
echo "======================================"
echo " Setup Complete!"
echo "======================================"

echo ""
echo "To start simulation:"
echo ""

echo "cd ~/PX4-Autopilot"
echo "PX4_SITL_WORLD=safe_landing make px4_sitl gazebo-classic"

echo ""
echo "Run tuner GUI separately:"
echo ""

echo "python3 tools/tuner_gui.py"