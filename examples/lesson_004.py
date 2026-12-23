# Convert storage capacity from bytes into MiB and GiB.

size_bytes = 10737418240

size_mib = size_bytes / 1024**2
size_gib = size_bytes / 1024**3

print("Storage Capacity Calculator")
print("---------------------------")

print(f"Bytes: {size_bytes}")
print(f"MiB:   {size_mib:.2f}")
print(f"GiB:   {size_gib:.2f}")
