import sys, os

# translation table: '#' and '\n' -> 1 (wall/newline), everything else -> 0
TABLE = bytes((1 if b in (35, 10) else 0 for b in range(256)))
# bitset table: '#'/'\n' -> '0', else '1'
BIT_TABLE = bytes((48 if b in (35, 10) else 49) for b in range(256))
EXP = [bytes((b >> i) & 1 for i in range(8)) for b in range(256)]


def solve_one(data: bytes) -> int:
    w = data.find(b'\n')
    width = w if w != -1 else len(data)
    stride = width + 1
    start = data.find(b'S')
    end = data.find(b'E')
    if start < 0 or end < 0:
        return -1
    n = len(data)

    # degree-0 endpoint => unreachable
    d = 0
    if start > 0 and data[start-1] not in (35, 10): d += 1
    if start + 1 < n and data[start+1] not in (35, 10): d += 1
    if start >= stride and data[start-stride] not in (35, 10): d += 1
    if start + stride < n and data[start+stride] not in (35, 10): d += 1
    if d == 0:
        return -1
    d = 0
    if end > 0 and data[end-1] not in (35, 10): d += 1
    if end + 1 < n and data[end+1] not in (35, 10): d += 1
    if end >= stride and data[end-stride] not in (35, 10): d += 1
    if end + stride < n and data[end+stride] not in (35, 10): d += 1
    if d == 0:
        return -1

    rows = data.count(b'\n') + 1
    open_cells = n - data.count(b'#') - (rows - 1)
    manhattan = abs(start % stride - end % stride) + abs(start // stride - end // stride)

    use_bitset = (n >= 20000 and open_cells * 100 >= 62 * width * rows
                  and manhattan <= 1500)
    if not use_bitset:
        # bidirectional probe with 12000 expanded-cell budget
        visited = bytearray(data.translate(TABLE))
        visited += b'\x01' * stride
        visited[start] = 2
        visited[end] = 3
        frontier_start = [start]
        frontier_end = [end]
        dist_start = 0
        dist_end = 0
        expanded = 0
        met = False
        result = -1
        while frontier_start and frontier_end:
            if len(frontier_start) <= len(frontier_end):
                self_mark = 2
                other_mark = 3
                dist_start += 1
                dist = dist_start + dist_end
                frontier = frontier_start
            else:
                self_mark = 3
                other_mark = 2
                dist_end += 1
                dist = dist_start + dist_end
                frontier = frontier_end
            expanded += len(frontier)
            if expanded > 12000:
                break
            nxt = []
            ap = nxt.append
            for pos in frontier:
                p = pos + 1
                b = visited[p]
                if b == 0:
                    visited[p] = self_mark
                    ap(p)
                elif b == other_mark:
                    result = dist
                    met = True
                    break
                p = pos - 1
                b = visited[p]
                if b == 0:
                    visited[p] = self_mark
                    ap(p)
                elif b == other_mark:
                    result = dist
                    met = True
                    break
                p = pos + stride
                b = visited[p]
                if b == 0:
                    visited[p] = self_mark
                    ap(p)
                elif b == other_mark:
                    result = dist
                    met = True
                    break
                p = pos - stride
                b = visited[p]
                if b == 0:
                    visited[p] = self_mark
                    ap(p)
                elif b == other_mark:
                    result = dist
                    met = True
                    break
            if met:
                return result
            if len(frontier_start) <= len(frontier_end):
                frontier_start = nxt
            else:
                frontier_end = nxt
        if not met and expanded <= 12000:
            return -1
        # budget exceeded: restart single-direction BFS from start
        visited2 = bytearray(data.translate(TABLE))
        visited2 += b'\x01' * stride
        visited2[start] = 1
        frontier = [start]
        dist = 0
        while frontier:
            nxt = []
            ap = nxt.append
            dist += 1
            for pos in frontier:
                p = pos + 1
                if not visited2[p]:
                    if p == end:
                        return dist
                    visited2[p] = 1
                    ap(p)
                p = pos - 1
                if not visited2[p]:
                    if p == end:
                        return dist
                    visited2[p] = 1
                    ap(p)
                p = pos + stride
                if not visited2[p]:
                    if p == end:
                        return dist
                    visited2[p] = 1
                    ap(p)
                p = pos - stride
                if not visited2[p]:
                    if p == end:
                        return dist
                    visited2[p] = 1
                    ap(p)
            frontier = nxt
        return -1

    # bitset path (large open grids)
    t = data.translate(BIT_TABLE)
    open_mask = int(t[::-1], 2)
    remaining = open_mask ^ (1 << start)
    frontier = 1 << start
    endbit = 1 << end
    dist = 0
    while True:
        dist += 1
        frontier = (((frontier << 1) | (frontier >> 1) |
                    (frontier << stride) | (frontier >> stride)) & remaining)
        if frontier & endbit:
            return dist
        if not frontier:
            return -1
        remaining ^= frontier
        if dist >= 4096 or (dist >= 512 and dist % 64 == 0 and frontier.bit_count() < 128):
            break
    # switch to cell BFS from narrow frontier at distance dist
    combined = ((1 << n) - 1) ^ remaining
    vb = combined.to_bytes((n + 7) // 8, 'little')
    vis = bytearray(b''.join(EXP[b] for b in vb)[:n])
    vis += b'\x01' * stride
    cells = []
    f = frontier
    while f:
        lsb = f & -f
        cells.append(lsb.bit_length() - 1)
        f ^= lsb
    while cells:
        nxt = []
        dist += 1
        ap = nxt.append
        for pos in cells:
            p = pos + 1
            if not vis[p]:
                if p == end:
                    return dist
                vis[p] = 1
                ap(p)
            p = pos - 1
            if not vis[p]:
                if p == end:
                    return dist
                vis[p] = 1
                ap(p)
            p = pos + stride
            if not vis[p]:
                if p == end:
                    return dist
                vis[p] = 1
                ap(p)
            p = pos - stride
            if not vis[p]:
                if p == end:
                    return dist
                vis[p] = 1
                ap(p)
        cells = nxt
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