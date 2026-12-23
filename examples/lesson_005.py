# Lesson 005: Variables, assignment and object identity

# Infrastructure variables
hostname = "api-server"
port = 8080
cpu_usage = 72.5
is_healthy = True

print("Infrastructure Information")
print("--------------------------")

print(f"Hostname: {hostname}")
print(f"Port: {port}")
print(f"CPU usage: {cpu_usage}%")
print(f"Healthy: {is_healthy}")

# Inspect object types
print("\nObject Types")
print(type(hostname).__name__)
print(type(port).__name__)
print(type(cpu_usage).__name__)
print(type(is_healthy).__name__)

# Reassign a variable
port = 9090

print("\nUpdated Port")
print(port)

# Dynamic typing
status = 200
print(f"\nStatus: {status}, Type: {type(status).__name__}")

status = "healthy"
print(f"Status: {status}, Type: {type(status).__name__}")

# Object references
server_a = ["api", "db"]
server_b = server_a

server_b.append("worker")

print("\nShared Object References")
print(f"Server A: {server_a}")
print(f"Server B: {server_b}")

print(f"Equal values: {server_a == server_b}")
print(f"Same object: {server_a is server_b}")

# Independent object
server_c = server_a.copy()

print("\nIndependent Object")
print(f"Equal values: {server_a == server_c}")
print(f"Same object: {server_a is server_c}")

# Modify the independent list
server_c.append("cache")

print(f"Server A: {server_a}")
print(f"Server C: {server_c}")
