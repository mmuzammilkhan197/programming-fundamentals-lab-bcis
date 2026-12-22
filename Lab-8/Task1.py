def convertToFahrenheit(celsius):
    return (celsius * 9 / 5) + 32
celsius = float(input("Enter temperature in Celsius: "))
fahrenheit = convertToFahrenheit(celsius)
print(f"{celsius}°C = {fahrenheit:.2f}°F")