def sort(width, height, length, mass):
    """
    Sorts the package into STANDARD, SPECIAL, or REJECTED stack based on
    bulkiness and heaviness criteria.
    
    Args:
        width (float): Width in cm
        height (float): Height in cm
        length (float): Length in cm
        mass (float): Mass in kg
    
    Returns:
        str: The stack where the package should go
    """
    
    # Check if bulky
    volume = width * height * length
    
    is_bulky=False
    is_heavy=False
    if (volume >= 1_000_000 or max(width, height, length) >= 150):
        is_bulky=True
    
    # Check if heavy
 
    if mass>=20:
        is_heavy=True
    
        
    
    #print (is_bulky)
    #print (is_heavy)
    
    # Decision logic
    if is_bulky and is_heavy:
        return "REJECTED"
    elif is_bulky or is_heavy:
        return "SPECIAL"
    else:
        return "STANDARD"
    


assert sort(100, 100, 100, 10) == "SPECIAL"   # bulky by volume == 1,000,000
assert sort(99, 100, 100, 10) == "STANDARD"   # 990,000 volume -> not bulky, not heavy
assert sort(150, 10, 10, 10) == "SPECIAL"     # bulky by dimension == 150
assert sort(10, 10, 10, 20) == "SPECIAL"      # heavy by mass == 20
assert sort(150, 10, 10, 20) == "REJECTED"    # both bulky and heavy
assert sort(50, 50, 50, 25) == "SPECIAL"      # heavy only
