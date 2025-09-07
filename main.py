import argparse
import os
from video_analyzer import VideoAnalyzer
from report_generator import ReportGenerator

def main():
    """
    Main function to run the video analysis pipeline.
    It parses command-line arguments, analyzes the video, and generates reports.
    """
    parser = argparse.ArgumentParser(description="Intelligent Video Environment Analysis & Item Detection")
    parser.add_argument("video_path", type=str, help="Path to the video file to be analyzed.")
    parser.add_argument("--output_dir", type=str, default="reports", help="Directory to save the analysis reports.")
    args = parser.parse_args()

    video_path = args.video_path
    output_dir = args.output_dir

    if not os.path.exists(video_path):
        print(f"Error: Video file not found at '{video_path}'")
        return

    # Create output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)
    
    print(f"Starting analysis for: {video_path}")

    # 1. Analyze the video
    analyzer = VideoAnalyzer()
    analysis_result = analyzer.analyze(video_path)

    if not analysis_result:
        print("Could not analyze the video. No objects were detected or an error occurred.")
        return

    # 2. Generate reports
    report_generator = ReportGenerator(analysis_result, video_path, output_dir)
    
    try:
        json_path = report_generator.generate_json_report()
        csv_path = report_generator.generate_csv_report()
        print(f"Analysis complete.")
        print(f"JSON report saved to: {json_path}")
        print(f"CSV report saved to: {csv_path}")
    except Exception as e:
        print(f"Error generating reports: {e}")

if __name__ == "__main__":
    main()