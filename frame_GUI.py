import cv2
import numpy as np

# Grid size
ROWS = 4
COLS = 12
CELL_SIZE = 80

def initialise_frame():
    # Create blank white image
    img = np.ones((ROWS * CELL_SIZE, COLS * CELL_SIZE, 3), dtype=np.uint8) * 255
    
    # Draw grid
    for r in range(ROWS):
        for c in range(COLS):
            top_left = (c * CELL_SIZE, r * CELL_SIZE)
            bottom_right = ((c+1)*CELL_SIZE, (r+1)*CELL_SIZE)
            
            # Draw cell border
            cv2.rectangle(img, top_left, bottom_right, (0,0,0), 1)
            
            # Mark special cells
            if (r == 3 and c == 0):  # Start
                cv2.putText(img, "S", (top_left[0]+25, top_left[1]+50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
            
            elif (r == 3 and c == 11):  # Goal
                cv2.putText(img, "G", (top_left[0]+25, top_left[1]+50),
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (255,0,0), 2)
            
            elif (r == 3 and 1 <= c <= 10):  # Cliff
                cv2.rectangle(img, top_left, bottom_right, (0,255,255), -1)
    
    return img


def put_agent(img, state):
    # Convert state → row, col
    row = state // COLS
    col = state % COLS
    
    # Center of cell
    center_x = col * CELL_SIZE + CELL_SIZE // 2
    center_y = row * CELL_SIZE + CELL_SIZE // 2
    
    # Draw agent as circle
    cv2.circle(img, (center_x, center_y), 15, (255,0,255), -1)
    
    return img


# Test
frame = initialise_frame()
frame = put_agent(frame, 11)

cv2.imshow("CLIFF WORLD", frame)
cv2.waitKey(0)
cv2.destroyAllWindows()