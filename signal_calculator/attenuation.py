
# Signal Attenuation Calculator

print("SIGNAL ATTENUATION CALCULATOR")

transmitted_power = float(input("Enter transmitted power (dBm): "))
received_power = float(input("Enter received power (dBm): "))

attenuation = transmitted_power - received_power

print("Signal attenuation:", attenuation, "dB")
print("Attenuation calculation completed.")
