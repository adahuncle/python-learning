def remove_spikes(data:list[float], threshold:float) -> list[float]:
    normal_data = []
    for n in data:
        if n <= threshold:
            normal_data.append(n)

    return normal_data

def average(data:list[float]) -> float:
    i = 0
    total = 0
    if data:
        for n in data:
            i += 1 
            total += n 
        avg = round(total / i, 2)
    else:
        avg = None
    return avg 

def main():
    threshold = 30.0
    temps = [20.0, 21.2, 21.1, 35.8, 21.3, 21.4, 40.0, 21.5]
    clean_temps = remove_spikes(temps, threshold)
    average_temp = average(clean_temps)
    orig_points = len(temps)
    new_points = len(clean_temps)
    print(f"Original Number of Points: {orig_points} New Number of Points: {new_points} Average Temperature: {average_temp}")
    return orig_points, new_points, average_temp

if __name__ == "__main__":
    main()
