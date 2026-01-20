def parse_follower_count(follower_count):
    """Converts follower count string (e.g. '7M+' or '473K+') into an integer."""
    if 'M' in follower_count:
        return int(float(follower_count.replace('M', '').replace('+', '')) * 1_000_000)
    elif 'K' in follower_count:
        return int(float(follower_count.replace('K', '').replace('+', '')) * 1_000)
    elif follower_count.isdigit():
        return int(follower_count)
    return 0  # For cases where there's no follower count or invalid format
    