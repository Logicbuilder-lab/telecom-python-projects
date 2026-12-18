
# Telecommunications Signal Power

print("TELECOMMUNICATIONS SIGNAL POWER")

# Enter received signal power
power_dbm = float(input("Enter power in dBm: "))

# Convert dBm to milliwatts
power_mw = 10 ** (power_dbm / 10)

# Display results
print("Power in dBm:", power_dbm)
print("Power in mW:", power_mw)
