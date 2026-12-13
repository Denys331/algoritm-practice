def max_log_length(lengths, k):
    if not lengths or k <= 0:
        return 0

    low = 1
    high = max(lengths)
    best = 0

    while low <= high:
        mid = low + (high - low) // 2
        pieces = 0
        for length in lengths:
            pieces += length // mid

        if pieces >= k:
            best = mid
            low = mid + 1
        else:
            high = mid - 1

    return best


if __name__ == "__main__":
    lengths = [10, 15, 20]
    k = 5
    print(max_log_length(lengths, k))
