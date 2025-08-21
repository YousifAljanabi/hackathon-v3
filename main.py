def fine_missing_ranges(frames: list[int]) -> dict:
    missing_count = 0
    longest_gap = None
    gaps = []
    n = len(frames)
    max_gap_size = 0

    for i in range(n):
        for j in range(i, n):
            if frames[i] > frames[j]:
                frames[i], frames[j] = frames[j], frames[i]


    for i in range(n - 1):
        if frames[i] + 1 <= frames[i + 1] - 1:
            start = frames[i] + 1
            end = frames[i + 1] - 1
            gaps.append([start, end])

            gap_size = end - start + 1
            missing_count += gap_size

            if gap_size > max_gap_size:
                max_gap_size = gap_size
                longest_gap = [start, end]


    return {
        'gaps': gaps,
        'longest_gap': longest_gap,
        'missing_count': missing_count,
    }