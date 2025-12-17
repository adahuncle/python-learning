import time

def detect_events(data:tuple[int,float], threshold:float) -> list[tuple[int, float]]:
    spikes = []
    events = []

    for i in range(len(data) - 1):
        second, signal = data[i]
        _, next_signal = data[i+1]

        if signal >= threshold:
            spikes.append((second, signal))

            if next_signal < threshold:
                events.append((second, signal))

    return spikes, events

def summarize_stream(data_iter, threshold:float) -> dict:
    total_points = 0 
    num_spikes = 0 
    num_events = 0 

    prev = None
    for curr in data_iter:
        total_points += 1 
        if prev is not None:
            prev_t, prev_signal = prev
            _, curr_signal = curr

            if prev_signal >= threshold:
                num_spikes += 1 
                if curr_signal < threshold:
                    num_events += 1 
        prev = curr

    return {
        "total_points": total_points,
        "num_spikes": num_spikes,
        "num_events": num_events
        }

def stream_time_series(length:int, baseline: float, noise:float, spike_value: float, spike_every: int):
    for t in range(length):
        value = baseline + (noise if t % 3 == 0 else -noise)
        if t % spike_every == 0 and t != 0:
            value = spike_value
        yield (t, value)

def main():
    data_iter = stream_time_series(
        length=500000000,
        baseline=12.3,
        noise=0.15,
        spike_value=65,
        spike_every=37
    )

    threshold = 30.0
    print(summarize_stream(data_iter, threshold))

if __name__ == "__main__":
    start = time.perf_counter()
    main()
    end = time.perf_counter()

    print(f"Total time: {(end - start)*1000:.2f} ms")
