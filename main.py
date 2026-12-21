import sys
import os


def solve_one(data: bytes) -> int:
    idx = data.find(b'\n')
    if idx == -1:
        width = len(data)
    else:
        width = idx
    stride = width + 1
    start = data.find(b'S')
    end = data.find(b'E')
    if start < 0 or end < 0:
        return -1
    n = len(data)
    visited = bytearray(n)
    visited[start] = 1
    frontier = [start]
    dist = 0
    wall = 35
    nl = 10
    while frontier:
        nxt = []
        for pos in frontier:
            if pos == end:
                return dist
            # right
            p = pos + 1
            if p < n:
                b = data[p]
                if b != wall and b != nl and not visited[p]:
                    visited[p] = 1
                    nxt.append(p)
            # left
            p = pos - 1
            if p >= 0:
                b = data[p]
                if b != wall and b != nl and not visited[p]:
                    visited[p] = 1
                    nxt.append(p)
            # down
            p = pos + stride
            if p < n:
                b = data[p]
                if b != wall and not visited[p]:
                    visited[p] = 1
                    nxt.append(p)
            # up
            p = pos - stride
            if p >= 0:
                b = data[p]
                if b != wall and not visited[p]:
                    visited[p] = 1
                    nxt.append(p)
        frontier = nxt
        dist += 1
    return -1


def main():
    in_dir = '/input'
    if os.path.isdir(in_dir):
        try:
            names = os.listdir(in_dir)
        except OSError:
            names = []
        in_files = sorted(x for x in names if x.endswith('.in'))
        if in_files:
            out_dir = '/output'
            os.makedirs(out_dir, exist_ok=True)
            for name in in_files:
                with open(os.path.join(in_dir, name), 'rb') as f:
                    buf = f.read()
                parts = buf.split(b'\n\n')
                out_lines = []
                for part in parts:
                    part = part.strip(b'\r\n')
                    if part:
                        out_lines.append(str(solve_one(part)))
                base = name[:-3]
                with open(os.path.join(out_dir, base + '.out'), 'wb') as f:
                    f.write(('\n'.join(out_lines)).encode())
                    if out_lines:
                        f.write(b'\n')
            return
    buf = sys.stdin.buffer.read()
    parts = buf.split(b'\n\n')
    out_lines = []
    for part in parts:
        part = part.strip(b'\r\n')
        if part:
            out_lines.append(str(solve_one(part)))
    sys.stdout.write('\n'.join(out_lines))
    if out_lines:
        sys.stdout.write('\n')


if __name__ == '__main__':
    main()