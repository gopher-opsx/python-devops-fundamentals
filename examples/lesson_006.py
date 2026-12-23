# Lesson 006: Core data types, operators and conversions

# Core data types
hostname = "api-server"
cpu_cores = 8
cpu_usage = 72.5
is_running = True
last_error = None

print("Core Data Types")
print("---------------")

print(f"Hostname: {hostname} ({type(hostname).__name__})")
print(f"CPU cores: {cpu_cores} ({type(cpu_cores).__name__})")
print(f"CPU usage: {cpu_usage} ({type(cpu_usage).__name__})")
print(f"Running: {is_running} ({type(is_running).__name__})")
print(f"Last error: {last_error} ({type(last_error).__name__})")

# Arithmetic operators
total_memory = 32
used_memory = 24

free_memory = total_memory - used_memory
memory_usage = (used_memory / total_memory) * 100

print("\nMemory Calculation")
print(f"Total memory: {total_memory} GiB")
print(f"Used memory: {used_memory} GiB")
print(f"Free memory: {free_memory} GiB")
print(f"Memory usage: {memory_usage:.2f}%")

# Division, floor division and remainder
total_requests = 105
workers = 4

print("\nRequest Distribution")
print(f"Normal division: {total_requests / workers}")
print(f"Floor division: {total_requests // workers}")
print(f"Remaining requests: {total_requests % workers}")

# Exponentiation
print("\nStorage Units")
print(f"Bytes in 1 MiB: {1024**2}")
print(f"Bytes in 1 GiB: {1024**3}")

# Comparison operators
cpu_threshold = 80.0

print("\nComparison Operators")
print(f"CPU above threshold: {cpu_usage > cpu_threshold}")
print(f"CPU below threshold: {cpu_usage < cpu_threshold}")
print(f"CPU equals threshold: {cpu_usage == cpu_threshold}")
print(f"CPU differs from threshold: {cpu_usage != cpu_threshold}")
print(f"CPU at least 70%: {cpu_usage >= 70}")
print(f"CPU at most 80%: {cpu_usage <= 80}")

# Logical operators
disk_usage = 85.0

cpu_healthy = cpu_usage < 80
disk_healthy = disk_usage < 90

print("\nLogical Operators")
print(f"Both resources healthy: {cpu_healthy and disk_healthy}")
print(f"At least one healthy: {cpu_healthy or disk_healthy}")
print(f"CPU unhealthy: {not cpu_healthy}")

# Explicit type conversion
raw_port = "8080"
raw_timeout = "30.5"

port = int(raw_port)
timeout = float(raw_timeout)

print("\nType Conversions")
print(f"Port: {port} ({type(port).__name__})")
print(f"Timeout: {timeout} ({type(timeout).__name__})")
print(f"Port as string: {str(port)}")

# Boolean conversion
print("\nBoolean Conversion")
print(f"bool(0): {bool(0)}")
print(f"bool(1): {bool(1)}")
print(f"bool(''): {bool('')}")
print(f"bool('False'): {bool('False')}")
print(f"bool(None): {bool(None)}")

# Floating-point conversion
print("\nInteger Conversion")
print(f"int(72.9): {int(72.9)}")
print(f"int(-72.9): {int(-72.9)}")

# Explicit conversion of configuration values
raw_enabled = "false"
enabled = raw_enabled.strip().lower() == "true"

print("\nConfiguration Conversion")
print(f"Raw value: {raw_enabled}")
print(f"Converted value: {enabled}")
