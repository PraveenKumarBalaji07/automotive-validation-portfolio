def parse_line(line):
    parts = line.split()
    if 'Rx' not in parts:
        return None
    dlc = int(parts[5])
    frame = {
        "timestamp": float(parts[0]),
        "id": parts[2],
        "dlc": dlc,
        "data": parts[6:6 + dlc]
    }
    return frame


def count_by_id(frames):
    count_msg = {}
    for frame in frames:
        count_msg[frame['id']] = count_msg.get(frame['id'], 0) + 1
    return count_msg


def group_timestamps(frames):
    timestamp_dict = {}
    for frame in frames:
        if frame['id'] not in timestamp_dict:
            timestamp_dict[frame['id']] = []

        timestamp_dict[frame['id']].append(frame['timestamp'])

    return timestamp_dict


def calc_gaps(timestamps):
    timegap = []
    for i in range(1, len(timestamps)):
        diff = timestamps[i] - timestamps[i - 1]
        timegap.append(round(diff * 1000, 3))
    return timegap


def cycle_stats(gaps):
    if not gaps:
        return None
    min_time = min(gaps)
    avg_time = sum(gaps) / len(gaps)
    max_time = max(gaps)
    return {"min": min_time, "avg": round(avg_time, 1), "max": max_time}


def main():
    frames = []

    with open("sample.asc", "r") as file:
        for line in file:
            line = line.rstrip()
            frame = parse_line(line)
            if frame:
                frames.append(frame)
    for frame in frames:
        print(f"t={frame['timestamp']} | id={frame['id']} | dlc={frame['dlc']} | data={' '.join(frame['data'])}")
    print("Messages parsed:", len(frames))

    count_msg = count_by_id(frames)

    print("--- Messages per ID ---")
    for key, value in count_msg.items():
        print(f"{key}: {value}")
    print("Total:", len(frames))

    assert sum(count_msg.values()) == len(frames)

    assert calc_gaps([0.02, 0.04, 0.065]) == [20.0, 25.0]  # unit test
    timestamps = group_timestamps(frames)
    print("--- Cycle time per ID (ms) ---")
    for can_id, ts in timestamps.items():
        stats = cycle_stats(calc_gaps(ts))
        if stats is None:
            print(f"{can_id}: only 1 Frame, no cycle time")
        else:
            print(f"{can_id}: min={stats['min']} avg={stats['avg']} max={stats['max']}")
    assert cycle_stats([20.0, 25.0, 15.0, 20.0]) == {"min": 15.0, "avg": 20.0, "max": 25.0}
    assert cycle_stats([]) is None

if __name__ == "__main__":
    main()
