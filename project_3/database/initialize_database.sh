#!/bin/bash

set -e
set -o pipefail

# Create logs directory if not there
echo 'Creating logs directory if it does not already exist...'
mkdir -p logs
echo 'Deleting old log files if they exist...'
rm -f logs/*

d=$(date)
echo $d

# Create Database Version 1
echo "Running DB Version 1 Scripts..."

echo $d': Dropping database...' | tee -a logs/drop_database.log
mysql -h 127.0.0.1 -P 8889 -u root -p < db_version_1/drop_database.sql 2>&1 | tee -a logs/drop_database.log

echo $d': Creating database...' | tee -a logs/create_database.log
mysql -h 127.0.0.1 -P 8889 -u root -p < db_version_1/create_database.sql 2>&1 | tee -a logs/create_database.log

echo $d': Creating tables...' | tee -a logs/create_tables.log
mysql -h 127.0.0.1 -P 8889 -u root -p < db_version_1/create_tables.sql 2>&1 | tee -a logs/create_tables.log