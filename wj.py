def wj(start1, start2, cap1, cap2, target1, target2):
    x, y = start1, start2
    v = set()
    s = []
    
    print(f"Start State: {x,y}")
    print(f"Target State: {target1,target2}\n")
    

    while (x, y) not in v:
        v.add((x, y))

        if x == target1: 
            break
            
        if x == 0: 
            x, a = cap1, "fill 4l"
        elif y == target2: 
            y, a = 0, "empty 3l"

        elif x > 0 and y < target2:
            pour = min(x, target2 - y)
            x, y = x - pour, y + pour
            a = f"shift {pour}l from 4l to 3l"

        else:
            break    

        s.append((a, (x, y)))
    
    for i, (A, S) in enumerate(s, 1):
        print(f"Op. {i}: {A} -> State {S}")

####
wj(0, 0, 4, 3, 2, 3)
