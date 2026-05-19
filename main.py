import cv2
from utils.detector import ObjectDetector
from utils.pose_estimator import MoveNetPoseEstimator
from utils.action_classifier import ActionClassifier
from utils.mtm_mapper import MTMMapper
from utils.excel_exporter import ExcelExporter


VIDEO_PATH = 'input/h1.mp4'


def main():

    detector = ObjectDetector()
    pose_estimator = MoveNetPoseEstimator()
    action_classifier = ActionClassifier()
    mtm_mapper = MTMMapper()
    exporter = ExcelExporter()

    cap = cv2.VideoCapture(VIDEO_PATH)

    fps = cap.get(cv2.CAP_PROP_FPS)

    action_logs = []

    frame_index = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        timestamp = frame_index / fps

        detections = detector.detect(frame)

        keypoints = pose_estimator.estimate_pose(frame)

        action = action_classifier.classify(keypoints)

        mtm_action = mtm_mapper.map_action(action)

        action_logs.append({
            'timestamp_sec': round(timestamp, 2),
            'action': action,
            'mtm_action': mtm_action
        })

        cv2.putText(
            frame,
            f'Action: {action}',
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

        cv2.imshow('Industrial MTM AI', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

        frame_index += 1

    cap.release()
    cv2.destroyAllWindows()

    exporter.export(action_logs, 'output/mtm_report.xlsx')


if __name__ == '__main__':
    main()