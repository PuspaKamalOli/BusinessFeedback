#!/bin/bash
set -e

# Check if DATABASE_URL is set
if [ -z "$DATABASE_URL" ]; then
  echo "ERROR: DATABASE_URL environment variable is not set!"
  exit 1
fi

echo "Waiting for database connection..."
echo "Database host: $(python -c "from urllib.parse import urlparse; import os; print(urlparse(os.getenv('DATABASE_URL', '')).hostname or 'Not set')" 2>/dev/null || echo 'Unknown')"

# Wait for database to be ready (with timeout)
timeout=30
counter=0
last_error=""

while [ $counter -lt $timeout ]; do
  # Try to connect and capture both stdout and stderr
  if python manage.py shell -c "
from django.db import connection
try:
    connection.ensure_connection()
    cursor = connection.cursor()
    cursor.execute('SELECT 1')
    print('SUCCESS')
except Exception as e:
    print(f'ERROR: {str(e)}')
    exit(1)
" 2>&1 | grep -q "SUCCESS"; then
    echo "Database connection successful!"
    break
  else
    # Capture the actual error message
    error_msg=$(python manage.py shell -c "
from django.db import connection
try:
    connection.ensure_connection()
    cursor = connection.cursor()
    cursor.execute('SELECT 1')
except Exception as e:
    print(str(e))
" 2>&1 | tail -1)
    
    if [ "$error_msg" != "$last_error" ]; then
      echo "Database connection attempt $((counter + 1)): $error_msg"
      last_error="$error_msg"
    else
      echo "Database is unavailable - sleeping (attempt $((counter + 1))/$timeout)"
    fi
    sleep 1
    counter=$((counter + 1))
  fi
done

if [ $counter -eq $timeout ]; then
  echo ""
  echo "ERROR: Database connection timeout after $timeout seconds."
  echo "Please check:"
  echo "  1. DATABASE_URL is correctly set in your .env file"
  echo "  2. Your Neon database is accessible from the internet"
  echo "  3. Network connectivity from Docker container"
  echo ""
  echo "Last error: $last_error"
  exit 1
fi

echo "Database is up - continuing..."

# Run migrations
echo "Running migrations..."
python manage.py migrate --noinput

# Collect static files
echo "Collecting static files..."
python manage.py collectstatic --noinput || true

# Execute CMD
exec "$@"

