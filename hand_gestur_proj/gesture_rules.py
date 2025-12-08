def detect_gesture(landmarks):
    # Helper: detect which fingers are up
    def fingers_up(lm):
        tips = [4, 8, 12, 16, 20]  # thumb, index, middle, ring, pinky tips
        fingers = []

        # Thumb: x of tip > x of joint
        fingers.append(lm[4][0] > lm[3][0])

        # Other fingers: y of tip < y of pip joint
        fingers.append(lm[8][1] < lm[6][1])   # index
        fingers.append(lm[12][1] < lm[10][1]) # middle
        fingers.append(lm[16][1] < lm[14][1]) # ring
        fingers.append(lm[20][1] < lm[18][1]) # pinky

        return fingers

    f = fingers_up(landmarks)

    # ---------------------------------------
    # RULE 1: LIKE 👍 (thumb only)
    # ---------------------------------------
    if f[0] == True and f[1] == False and f[2] == False and f[3] == False and f[4] == False:
        return "LIKE"

    # ---------------------------------------
    # RULE 2: PEACE ✌️ (index + middle raised)
    # ---------------------------------------
    if f[0] == False and f[1] == True and f[2] == True and f[3] == False and f[4] == False:
        return "PEACE"
    
    if f[0] == False and f[1] == False and f[2] == False and f[3] == False and f[4] == False:
        return "FIST"
    if f[0] == True and f[1] == True and f[2] == True and f[3] == True and f[4] == True:
        return "OPEN HAND"
    if f[1] == True and f[2] == False and f[3] == False and f[4] == False:
        return "POINTING"
    if f[0] == False and f[1] == True and f[2] == True and f[3] == True and f[4] == True:
        return "FOUR"
    if f[0] == False and f[1] == True and f[2] == True and f[3] == True and f[4] == False:
        return "THREE_High"
    if f[0] == True and f[1] == True and f[2] == False and f[3] == False and f[4] == True:
        return "THREE_Low"
    if f[0] == True and f[1] == True and f[2] == False and f[3] == True and f[4] == True:
        return "3eeb_keda"
    # If no rule matched
    return None