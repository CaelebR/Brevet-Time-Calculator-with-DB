"""
Open and close time calculations
for ACP-sanctioned brevets
following rules described at https://rusa.org/octime_alg.html
"""
import arrow

ACP_SPEEDS_OPEN = [(200, 34), (400, 32), (600, 30), (1000, 28), (1300, 26)]
ACP_SPEEDS_CLOSE = [(200, 15), (400, 15), (600, 15), (1000, 11.428), (1300, 13.333)]

def open_time(control_dist_km, brevet_dist_km, brevet_start_time):
    """
    Args:
       control_dist_km:  number, the control distance in kilometers
       brevet_dist_km: number, the nominal distance of the brevet
           in kilometers, which must be one of 200, 300, 400, 600, or 1000
       brevet_start_time:  An ISO 8601 format date-time string indicating
           the official start time of the brevet
    Returns:
       An ISO 8601 format date string indicating the control open time.
    """
    valid_brevets = [200, 300, 400, 600, 1000]
    if brevet_dist_km not in valid_brevets:
        raise ValueError(f"Brevet distance must be one of {valid_brevets}")
    
    if control_dist_km < 0:
        raise ValueError("Control distance cannot be negative")
    
    
    if control_dist_km == 0:
        return arrow.get(brevet_start_time).isoformat()

    total_hours = 0.0
    current_distance = 0.0
    
    for cumulative_dist, speed in ACP_SPEEDS_OPEN:
        if control_dist_km <= current_distance:
            break
        
        segment_end = min(control_dist_km, cumulative_dist)
        segment_dist = segment_end - current_distance
        total_hours += segment_dist / speed
        current_distance = segment_end
    
    # Round to nearest minute
    total_minutes = round(total_hours * 60)
    total_hours = total_minutes / 60.0
    
    start = arrow.get(brevet_start_time)
    return start.shift(hours=total_hours).isoformat()


def close_time(control_dist_km, brevet_dist_km, brevet_start_time):
    """
    Args:
       control_dist_km:  number, the control distance in kilometers
       brevet_dist_km: number, the nominal distance of the brevet
           in kilometers, which must be one of 200, 300, 400, 600, or 1000
       brevet_start_time:  An ISO 8601 format date-time string indicating
           the official start time of the brevet
    Returns:
       An ISO 8601 format date string indicating the control close time.
    """
    valid_brevets = [200, 300, 400, 600, 1000]
    if brevet_dist_km not in valid_brevets:
        raise ValueError(f"Brevet distance must be one of {valid_brevets}")
    
    if control_dist_km < 0:
        raise ValueError("Control distance cannot be negative")
    
    if control_dist_km > brevet_dist_km:
       control_dist_km = brevet_dist_km

    start = arrow.get(brevet_start_time)

    if control_dist_km == 0:
        return start.shift(hours=1).isoformat()

    # French rule: controls up to 60km use 20km/hr plus 1 hour
    if control_dist_km <= 60:
        hours = (control_dist_km / 20.0) + 1
        total_minutes = round(hours * 60)
        hours = total_minutes / 60.0
        return start.shift(hours=hours).isoformat()

    total_hours = 0.0
    current_distance = 0.0
    
    for cumulative_dist, speed in ACP_SPEEDS_CLOSE:
        if control_dist_km <= current_distance:
            break
        
        segment_end = min(control_dist_km, cumulative_dist)
        segment_dist = segment_end - current_distance
        total_hours += segment_dist / speed
        current_distance = segment_end
    
    # Round to nearest minute
    total_minutes = round(total_hours * 60)
    total_hours = total_minutes / 60.0
    
    return start.shift(hours=total_hours).isoformat()