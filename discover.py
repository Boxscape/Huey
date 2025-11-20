import asyncio

from HueBLE import discover_lights

async def main():
    print("Searching for devices ... ")
    devices = await discover_lights()
    light_addresses = []

    for device in devices:
        if device.address in light_addresses:
            continue

        light_addresses.append(device.address)
        print(f"{device.address}")

    with open("address-list.txt", "w") as file:
        for address in light_addresses:
            file.write(address + "\n")

if __name__ == "__main__":
    asyncio.run(main())