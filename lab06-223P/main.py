import weather

def main():
    data = weather.read_data("w.dat")
    output = weather.report_historical(data=data)

    with open("output.txt", "w") as file:
        file.write(output)

if __name__ == "__main__":
    main()