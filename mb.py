def mb(iS):
    S = list(iS) 
    a = []
    
    while not S[3]:
        if S[0] != S[1]:
            a.append(f"Walk to {S[1]}")
            S[0] = S[1]
            
        elif S[1] != "center":
            a.append(f"Push box from {S[1]} to center")
            S[0] = "center"
            S[1] = "center"
            
        elif not S[2]:
            a.append("Climb onto the box")
            S[2] = True
            
        else:
            a.append("Grab banana")
            S[3] = True

    for step, act in enumerate(a, 1):
        print(f"Step {step}: {act}")

print("Scenario:")
mb(["door", "window", False, False])
