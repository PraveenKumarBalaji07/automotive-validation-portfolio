from dataclasses import dataclass

@dataclass
class CanFrame:
    timestamp: float
    channel: int
    arbitration_id : int
    dlc :int
    data : bytes
    is_extended: bool = False
    direction: str = "Rx"



    def __post_init__(self):
        if not (0 <= self.dlc <= 8):
            raise ValueError(f"{self.dlc} is out of range")
        if self.dlc != len(self.data):
            raise ValueError(f"DLC {self.dlc} doesn't match with data received, number of bytes received are: {len(self.data)} ")
        max_id = 0x1FFFFFFF if self.is_extended else 0x7FF
        if not 0<= self.arbitration_id <= max_id:
            raise ValueError(f"0x{self.arbitration_id:02X} is out of Range, Max Id should be within 0x{max_id:02X}")



    @property
    def id_hex(self):
        return f"0x{self.arbitration_id:02X}"

    def __str__(self):
        data = " ".join(f"{b:02X}" for b in self.data)
        return f"{self.timestamp:.6f} {self.channel} {self.arbitration_id:X} {self.direction} d {self.dlc} {data}"

def sort_can_frames(frames):
    return sorted(frames, key=lambda frame:frame.timestamp)


def count_frames_per_id(frames):
    dict_count_per_frame={}
    for each_frame in frames:
        dict_count_per_frame[each_frame.id_hex] = dict_count_per_frame.get(each_frame.id_hex, 0) + 1
    return dict_count_per_frame

def average_period_per_id(frames):
    dict1={}
    dict2={}
    for frame in frames:
        dict1[frame.id_hex] = dict1.get(frame.id_hex, [])
        dict1[frame.id_hex].append(frame.timestamp)
    for key,val in dict1.items():
        time_gap = 0
        if len(val) == 1:
            time_gap = "One_frame_only"
        else:
            for i in range(len(val)-1):
                time_gap += val[i+1] - val[i]
            time_gap/=len(val)-1
            time_gap *= 1000
        dict2[key] = time_gap
    return dict2

def main():
    frames = [
        CanFrame(0.200, 1, 0x100, 8, bytes([0x00, 0x64, 0, 0, 0, 0, 0, 0])),
        CanFrame(0.050, 1, 0x200, 2, bytes([0x01, 0x00])),
        CanFrame(0.000, 1, 0x100, 8, bytes([0x00, 0x5A, 0, 0, 0, 0, 0, 0])),
        CanFrame(0.300, 1, 0x300, 1, bytes([0xFF])),
        CanFrame(0.550, 1, 0x200, 2, bytes([0x02, 0x00])),
        CanFrame(0.100, 1, 0x100, 8, bytes([0x00, 0x5F, 0, 0, 0, 0, 0, 0])),
    ]

    #1.Sorting the frames
    sorted_frames = sort_can_frames(frames)
    for frame in sorted_frames:
        print(frame)
    #2.Counting frames per ID
    dict_for_frame_count = count_frames_per_id(frames)
    print(f"Count per ID:{dict_for_frame_count}")
    #3. Average period per ID
    dict_for_avg_period = average_period_per_id(sorted_frames)
    for key,val in dict_for_avg_period.items():
        print(f"{key}: Only 1 frame" if val == "One_frame_only" else f"{key}: average period {val}ms")
    bad_frames = [
        (0.0, 1, 0x100, 9, bytes(9)),
        (0.0, 1, 0x100, 8, bytes(2)),
        (0.0, 1, 0x800, 0, b""),
        (0.0, 1, 0x2FFFFFFF, 0, b"",True),
    ]
    for frame in bad_frames:
        try:
            CanFrame(*frame)
        except ValueError as e:
            print("Rejected: ", e)

    uneven = [CanFrame(0.0, 1, 0x400, 0, b""), CanFrame(0.1, 1, 0x400, 0, b""), CanFrame(0.3, 1, 0x400, 0, b"")]
    print(average_period_per_id(uneven))    # expect {'0x400': 150.0} (or 150.00000000000003)



if __name__ == "__main__":
    main()