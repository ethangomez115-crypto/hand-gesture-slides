"""Webcam hand-gesture controller for presentation navigation."""
import time
import cv2
import mediapipe as mp
import pyautogui

COOLDOWN=1.2
CAMERA_INDEX=0
mp_hands=mp.solutions.hands
mp_draw=mp.solutions.drawing_utils

def fingers_up(hand):
 points=hand.landmark
 tips=[8,12,16,20]; pips=[6,10,14,18]
 return [points[t].y<points[p].y for t,p in zip(tips,pips)]

def classify(hand):
 count=sum(fingers_up(hand))
 if count>=4:return "NEXT"
 if count==0:return "PREVIOUS"
 return "HOLD"

def main():
 camera=cv2.VideoCapture(CAMERA_INDEX)
 if not camera.isOpened():raise RuntimeError("Could not open webcam. Check camera permissions.")
 last=0.0; label="Show open palm or fist"
 print("Focus your presentation. Open palm = next, fist = previous. Press Q to quit.")
 try:
  with mp_hands.Hands(static_image_mode=False,max_num_hands=1,min_detection_confidence=.65,min_tracking_confidence=.6) as hands:
   while True:
    ok,frame=camera.read()
    if not ok:print("Camera frame unavailable.");break
    frame=cv2.flip(frame,1); rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB); result=hands.process(rgb)
    if result.multi_hand_landmarks:
     hand=result.multi_hand_landmarks[0];mp_draw.draw_landmarks(frame,hand,mp_hands.HAND_CONNECTIONS)
     gesture=classify(hand);now=time.monotonic()
     if gesture in ("NEXT","PREVIOUS") and now-last>=COOLDOWN:
      pyautogui.press("right" if gesture=="NEXT" else "left");last=now
      label="Next slide" if gesture=="NEXT" else "Previous slide"
     elif gesture=="HOLD":label="Neutral"
    cv2.putText(frame,label,(18,36),cv2.FONT_HERSHEY_SIMPLEX,.8,(40,220,120),2,cv2.LINE_AA)
    cv2.putText(frame,"Open palm: next | Fist: previous | Q: quit",(18,frame.shape[0]-18),cv2.FONT_HERSHEY_SIMPLEX,.5,(255,255,255),1,cv2.LINE_AA)
    cv2.imshow("Hand Gesture Slides",frame)
    if cv2.waitKey(1)&0xFF==ord("q"):break
 finally:camera.release();cv2.destroyAllWindows()
if __name__=="__main__":main()
