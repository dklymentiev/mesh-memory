#!/bin/bash
# Create the database for the api-demo service.
# Runs once, when PostgreSQL creates its data volume (docker-entrypoint-initdb.d).
# On a volume created before 1.4.1, create it by hand:
#   docker compose exec postgres createdb -U postgres mesh_demo
set -e
createdb --username "$POSTGRES_USER" mesh_demo
echo "mesh_demo database created"
