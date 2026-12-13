"""Experimental webcam shirt-size suggestion using visible pose proportions.

This is a learning demo. A front-facing RGB camera cannot measure body depth
or true chest circumference, so the displayed size is a rough visual estimate.
"""

import argparse

import cv2
import mediapipe as mp


# Demo thresholds based on estimated shoulder breadth (cm), not a universal
# clothing standard. Replace these with values from the size chart you target.
SIZE_THRESHOLDS_CM = [
    (38.0, "XS"),
    (41.0, "S"),
    (44.0, "M"),
    (47.0, "L"),
    (50.0, "XL"),
]


def recommend_size(shoulder_width_cm: float) -> str:
    """Map estimated shoulder breadth to a configurable demo size label."""
    for maximum, size in SIZE_THRESHOLDS_CM:
        if shoulder_width_cm < maximum:
            return size
    return "XXL+"


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Estimate a demo shirt size from webcam pose proportions."
    )
    parser.add_argument(
        "--height-cm", type=float, required=True,
        help="your height in centimeters; stand fully visible in the camera",
    )
    parser.add_argument("--camera", type=int, default=0, help="webcam index (default: 0)")
    args = parser.parse_args()

    if args.height_cm < 100 or args.height_cm > 230:
        parser.error("--height-cm should be between 100 and 230 cm")

    mp_pose = mp.solutions.pose
    cap = cv2.VideoCapture(args.camera)
    if not cap.isOpened():
        raise SystemExit("Could not open webcam. Check the camera index/permissions.")

    print("Stand facing the camera, arms slightly away from your sides.")
    print("Keep your head, shoulders, hips, and ankles in frame. Press Q to quit.")

    with mp_pose.Pose(
        static_image_mode=False,
        model_complexity=1,
        min_detection_confidence=0.6,
        min_tracking_confidence=0.6,
    ) as pose:
        while True:
            ok, frame = cap.read()
            if not ok:
                print("Could not read a frame from the webcam.")
                break

            # Mirror the preview so it behaves like a mirror.
            frame = cv2.flip(frame, 1)
            height_px, width_px = frame.shape[:2]
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = pose.process(rgb)
            message = "Move back until your full body is visible"
            color = (0, 165, 255)

            if results.pose_landmarks:
                landmarks = results.pose_landmarks.landmark
                ids = mp_pose.PoseLandmark
                left_shoulder = landmarks[ids.LEFT_SHOULDER.value]
                right_shoulder = landmarks[ids.RIGHT_SHOULDER.value]
                nose = landmarks[ids.NOSE.value]
                left_ankle = landmarks[ids.LEFT_ANKLE.value]
                right_ankle = landmarks[ids.RIGHT_ANKLE.value]
                key_points = [left_shoulder, right_shoulder, nose, left_ankle, right_ankle]

                if min(point.visibility for point in key_points) > 0.55:
                    shoulder_px = abs(left_shoulder.x - right_shoulder.x) * width_px
                    ankle_y = (left_ankle.y + right_ankle.y) / 2 * height_px
                    body_px = ankle_y - nose.y * height_px

                    if body_px > 0 and shoulder_px > 0:
                        # Scale the visible shoulder span by the supplied height.
                        shoulder_cm = shoulder_px / body_px * args.height_cm
                        size = recommend_size(shoulder_cm)
                        message = f"Estimated shoulder width: {shoulder_cm:.1f} cm | Demo size: {size}"
                        color = (60, 220, 60)
                        mp.solutions.drawing_utils.draw_landmarks(
                            frame, results.pose_landmarks, mp_pose.POSE_CONNECTIONS
                        )
                    else:
                        message = "Adjust your position so head and ankles are visible"

            cv2.rectangle(frame, (10, 10), (width_px - 10, 70), (20, 20, 20), -1)
            cv2.putText(
                frame, message, (20, 48), cv2.FONT_HERSHEY_SIMPLEX,
                0.65, color, 2, cv2.LINE_AA,
            )
            cv2.imshow("Experimental Shirt Size Estimator", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
