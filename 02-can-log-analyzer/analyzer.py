def parse_line(line):
    parts = line.split()
    if 'Rx' not in parts:
        return None
    dlc = int(parts[5])
    frame = {
        "timestamp":float(parts[0]),
        "id":parts[2],
        "dlc":dlc,
        "data":parts[6:6+dlc]
        }
    return frame

def count_by_id(frames):
    count_msg = {}
    for frame in frames:
    #     if frame['id'] in count_msg:
    #         count_msg[frame['id']]+=1
    #     else:
    #         count_msg[frame['id']] = 1
        count_msg[frame['id']] = count_msg.get(frame['id'],0) + 1
    return count_msg


def group_timestamps(frames):
    timestamp_dict={}
    for frame in frames:
        if frame['id'] not in timestamp_dict:
            timestamp_dict[frame['id']] = []

        timestamp_dict[frame['id']].append(frame['timestamp'])

    return timestamp_dict

def calc_gaps(timestamps):
    timegap = []
    for i in range(1,len(timestamps)):
        diff = timestamps[i] - timestamps[i-1]
        timegap.append(round(diff * 1000,3))
    return timegap
def main():
    frames=[]
    parsed_msg_counter = 0

    with open("sample.asc","r") as file:
        for line in file:
            line = line.rstrip()
            frame = parse_line(line)
            if frame:
                frames.append(frame)
    for frame in frames:
        print(f"t={frame['timestamp']} | id={frame['id']} | dlc={frame['dlc']} | data={' '.join(frame['data'])}")
        parsed_msg_counter += 1
    print("Messages parsed:", parsed_msg_counter)

    count_msg = count_by_id(frames)

    print("--- Messages per ID ---")
    for key,value in count_msg.items():
        print(f"{key}: {value}")
    print("Total:",len(frames))

    assert sum(count_msg.values()) == len(frames)

    assert calc_gaps([0.02, 0.04, 0.065]) == [20.0, 25.0]  # unit test
    timestamps = group_timestamps(frames)
    for can_id, ts in timestamps.items():
        print(f"{can_id}: {calc_gaps(ts)}")
if __name__ == "__main__":
    main()