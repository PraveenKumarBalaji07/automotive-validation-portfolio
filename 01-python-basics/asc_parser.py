import sys
import re
from models import *
import argparse
import logging
log = logging.getLogger("asc_parser")

FRAME_RE = re.compile(
    r"^\s*(\d+\.\d+)"        # 1 timestamp
    r"\s+(\d+)"              # 2 channel
    r"\s+([0-9A-Fa-f]+)(x?)" # 3 ID, 4 'x' if extended
    r"\s+(Rx|Tx)"            # 5 direction
    r"\s+d\s+(\d+)"          # 6 DLC
    r"((?:\s+[0-9A-Fa-f]{2})*)\s*$"   # 7 data bytes
)

def parse_line(line):
    match = FRAME_RE.match(line)
    if match is None:
        return None

    ts, ch, can_id, ext, direction, dlc, data = match.groups()


    return CanFrame(
        timestamp=float(ts),
        channel=int(ch),
        arbitration_id = int(can_id,16),
        dlc = int(dlc),
        data = bytes(int(b,16) for b in data.split()),
        is_extended = (True if ext == "x" else False),
        direction = direction,
    )

def parse_file(file):
    skipped = []
    frames = []
    with open(file,'r') as f:
        for line_no, line in enumerate(f, start=1):
            try:
                frame= parse_line(line)
            except ValueError as e:
                log.warning("line %d: invalid frame: %s", line_no, e)
                skipped.append((line_no, str(e)))
                continue
            if frame is None:
                log.debug("line %d: not a frame line", line_no)
                skipped.append((line_no,"not a frame line"))
            else:
                frames.append(frame)
        return frames, skipped


def build_arg_parser():
    parser = argparse.ArgumentParser(description="Parse a Vector .asc CAN log into frames.")
    parser.add_argument("--file", required= True, help="path to the .asc log")
    parser.add_argument("--verbose",action="store_true", help="also log non-frame lines")
    return parser

def main():
    args = build_arg_parser().parse_args()

    logging.basicConfig(
        level= logging.DEBUG if args.verbose else logging.INFO,
        format="%(levelname)s: %(message)s",
    )

    try:
        frames, skipped = parse_file(args.file)
    except FileNotFoundError:
        log.error("file not found: %s",args.file)
        sys.exit(1)
    log.info("parsed %d frames, skipped %d lines",len(frames), len(skipped))
    for frame in frames:
        print(" ", frame)

    dict1 = count_frames_per_id(frames)
    print(dict1)

    dict2 = average_period_per_id(frames)
    for key,val in dict2.items():
        if val == "One_frame_only":
            print(f"{key}: only 1 Frame")
        else:
            print(f"{key}: average period is {val:.1f} ms")

if __name__ == "__main__":
    main()